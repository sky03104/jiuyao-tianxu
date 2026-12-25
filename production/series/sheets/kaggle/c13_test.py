# 《九曜》設定圖開源模型試出：C13 阿黎。Kaggle T4。FLUX.2 klein 4B 與 Qwen-Image-Edit-2511 各 3 張。
import glob, json, os, subprocess, sys, time, traceback, urllib.request
OUT, TMP = "/kaggle/working", "/tmp/w"
os.makedirs(TMP, exist_ok=True)
REF = f"{TMP}/ref.png"
urllib.request.urlretrieve("https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/characters/%E8%A3%B4%E5%90%AB%E7%AB%A0-sheet.png", REF)
PROMPT = """Create a new character model sheet of a DIFFERENT person, in exactly the same rendering style and the same panel layout as the reference image (polished Chinese donghua 3D animation, semi-realistic stylized CG, clean soft light, pure white background, thin hairline panel borders). Do not copy the reference person's face, hair, clothes or accessories.
Layout: left column, one large front-facing bust portrait. Upper right, exactly three full-body standing views of the same person side by side: front view, left side profile, back view, head to toe, same height. Bottom right, four small close-up panels.
The person: a wiry, agile adult East Asian village woman hunter. Sun-tanned skin, faint freckles, bright alert dark brown eyes, thick natural brows, confident half-grin. Short choppy messy black hair ending above the jaw, one brown-and-white hawk feather tucked above her left ear.
Clothes: plain rough earth-brown hemp jacket with a dull moss-green under-layer, loose trousers with cloth leg wraps, woven straw sandals over cloth socks, animal-hide wrist guards on both forearms, plain leather belt with one short hunting knife in a hide sheath at her right hip and one coil of rope at her left hip. Empty hands.
The four close-ups: the hawk feather in her hair; the hide wrist guard; the hunting knife in its sheath; the coil of rope.
She is an ordinary villager: no gold, no jade, no embroidery, no uniform, no sword, no bow, no cape. No text, no letters, no labels, no watermark."""
json.dump({"prompt": PROMPT}, open(f"{TMP}/p.json", "w"))
SEEDS = [11, 22, 33]


def sh(cmd):
    print("$", cmd, flush=True)
    subprocess.run(cmd, shell=True, check=True)


KLEIN = r'''
import json, time, torch
from diffusers import Flux2KleinPipeline
from PIL import Image
p = json.load(open("/tmp/w/p.json"))["prompt"]
pipe = Flux2KleinPipeline.from_pretrained("black-forest-labs/FLUX.2-klein-4B", torch_dtype=torch.bfloat16, cache_dir="/tmp/w/hf")
pipe.enable_model_cpu_offload()
print("tokens", len(pipe.tokenizer(p)["input_ids"]), flush=True)
ref = Image.open("/tmp/w/ref.png").convert("RGB")
for s in %s:
    t = time.time()
    im = pipe(prompt=p, image=[ref], width=1536, height=1024, num_inference_steps=4, guidance_scale=1.0,
              generator=torch.Generator("cpu").manual_seed(s)).images[0]
    im.save(f"/kaggle/working/klein4b_s{s}.png"); print("klein", s, round(time.time()-t), "s", flush=True)
''' % SEEDS


def klein():
    sh("pip install -q -U git+https://github.com/huggingface/diffusers.git accelerate")
    open(f"{TMP}/klein.py", "w").write(KLEIN)
    sh(f"{sys.executable} {TMP}/klein.py")
    sh("rm -rf /tmp/w/hf")


def qwen():
    from huggingface_hub import hf_hub_download, list_repo_files
    C = f"{TMP}/ComfyUI"
    sh(f"git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI {C}")
    sh(f"git clone -q --depth 1 https://github.com/city96/ComfyUI-GGUF {C}/custom_nodes/ComfyUI-GGUF")
    sh(f"grep -v -E '^torch(vision|audio)?$' {C}/requirements.txt > {TMP}/r.txt && pip install -q -r {TMP}/r.txt gguf")

    def get(repo, sub, pick):
        fs = list_repo_files(repo); print(repo, [f for f in fs if f.endswith((".gguf", ".safetensors"))][:40], flush=True)
        f = next(f for w in pick for f in fs if w.lower() in f.lower())
        src = hf_hub_download(repo, f, local_dir=f"{TMP}/dl")
        os.makedirs(f"{C}/models/{sub}", exist_ok=True)
        dst = f"{C}/models/{sub}/{os.path.basename(f)}"; os.replace(src, dst); print("->", dst, flush=True)
        return os.path.basename(f)
    unet = get("unsloth/Qwen-Image-Edit-2511-GGUF", "unet", ["Q4_K_M.gguf", "Q4_K_S.gguf"])
    clip = get("Comfy-Org/Qwen-Image_ComfyUI", "text_encoders", ["qwen_2.5_vl_7b_fp8_scaled.safetensors"])
    vae = get("Comfy-Org/Qwen-Image_ComfyUI", "vae", ["qwen_image_vae.safetensors"])
    lora = get("lightx2v/Qwen-Image-Edit-2511-Lightning", "loras", ["8steps-V1.0-bf16.safetensors", "4steps-V1.0-bf16.safetensors", "bf16.safetensors"])
    os.makedirs(f"{C}/input", exist_ok=True); sh(f"cp {REF} {C}/input/ref.png")
    srv = subprocess.Popen([sys.executable, "main.py", "--port", "8188", "--disable-auto-launch"], cwd=C,
                           stdout=open(f"{OUT}/comfy.log", "w"), stderr=subprocess.STDOUT)
    U = "http://127.0.0.1:8188"

    def api(path, d=None):
        r = urllib.request.Request(U + path, data=json.dumps(d).encode() if d else None, headers={"Content-Type": "application/json"})
        try:
            return json.load(urllib.request.urlopen(r, timeout=60))
        except urllib.error.HTTPError as e:
            raise RuntimeError(e.read().decode()[:3000])
    for _ in range(90):
        try:
            api("/system_stats"); break
        except Exception:
            time.sleep(3)

    def enc(text):
        return {"class_type": "TextEncodeQwenImageEditPlus", "inputs": {"clip": ["2", 0], "vae": ["3", 0], "image1": ["4", 0], "prompt": text}}

    def multi(n):
        return {"class_type": "FluxKontextMultiReferenceLatentMethod", "inputs": {"conditioning": [n, 0], "reference_latents_method": "index_timestep_zero"}}
    for s in SEEDS:
        g = {"1": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": unet}},
             "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip, "type": "qwen_image", "device": "default"}},
             "3": {"class_type": "VAELoader", "inputs": {"vae_name": vae}},
             "4": {"class_type": "LoadImage", "inputs": {"image": "ref.png"}},
             "5": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": lora, "strength_model": 1.0}},
             "6": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["5", 0], "shift": 3.1}},
             "7": {"class_type": "CFGNorm", "inputs": {"model": ["6", 0], "strength": 1.0}},
             "8": enc(PROMPT), "9": enc(""), "10": multi("8"), "11": multi("9"),
             "12": {"class_type": "EmptySD3LatentImage", "inputs": {"width": 1536, "height": 1024, "batch_size": 1}},
             "13": {"class_type": "KSampler", "inputs": {"model": ["7", 0], "positive": ["10", 0], "negative": ["11", 0], "latent_image": ["12", 0],
                    "seed": s, "steps": 8, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
             "14": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["13", 0], "vae": ["3", 0], "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 8}},
             "15": {"class_type": "SaveImage", "inputs": {"images": ["14", 0], "filename_prefix": f"qwen_s{s}"}}}
        t = time.time(); pid = api("/prompt", {"prompt": g})["prompt_id"]
        while True:
            h = api("/history/" + pid)
            if pid in h: break
            if srv.poll() is not None: raise RuntimeError("ComfyUI 掛了")
            time.sleep(5)
        print("qwen", s, h[pid]["status"]["status_str"], round(time.time() - t), "s", flush=True)
        if h[pid]["status"]["status_str"] != "success": print(json.dumps(h[pid]["status"])[-3000:], flush=True)
        for f in glob.glob(f"{C}/output/qwen_s{s}_*.png"): sh(f"cp {f} {OUT}/qwen2511_s{s}.png")
    srv.terminate()


sh("nvidia-smi -L; df -h /tmp /kaggle/working; free -g; pip list 2>/dev/null | grep -i -E '^(torch|transformers|diffusers) '")
for fn in (klein, qwen):
    try:
        t0 = time.time(); fn(); print("OK", fn.__name__, round(time.time() - t0), "s", flush=True)
    except Exception:
        traceback.print_exc(); print("FAIL", fn.__name__, flush=True)
print(os.listdir(OUT))
