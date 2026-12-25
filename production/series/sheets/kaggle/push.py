"""推一支腳本到 Kaggle 跑（T4、可連網、私人）。用法：push.py <slug> <file.py>；金鑰由代理帶，不寫在這裡。"""
import json, subprocess, sys
API = "https://api.kaggle.com/v1/kernels.KernelsApiService/"
def call(m, d):
    r = subprocess.run(["curl", "-s", "-m", "60", "-X", "POST", API + m, "-H", "Content-Type: application/json", "-d", "@-"], input=json.dumps(d), capture_output=True, text=True)
    return r.stdout
if __name__ == "__main__":
    slug, f = sys.argv[1:3]
    print(call("SaveKernel", {"slug": f"sky03104/{slug}", "newTitle": slug, "text": open(f, encoding="utf-8").read(), "language": "python", "kernelType": "script",
          "isPrivate": True, "enableGpu": True, "enableInternet": True, "machineShape": "NvidiaTeslaT4", "kernelExecutionType": "SAVE_AND_RUN_ALL"})[:1200])
