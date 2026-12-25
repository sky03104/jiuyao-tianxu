"""EP01 還缺的設定圖：資料＋產生 docs/HANDOFF-014（給咖哩照順序貼的出圖提示詞）。

用法：python3 production/series/sheets/ep01_sheets.py
畫風規則沿用 production/EP01/shuohao/imagegen/gen_images.py，不在這裡重寫。改提示詞改這支再重跑，不要手改 HANDOFF。
驗圖通過後：存到 out、把 registry 的 sheet（或 variants 的 sheet）填上路徑，再跑 series.py build EP01／assets。
"""
import os
import sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, os.path.join(REPO, "production", "EP01", "shuohao", "imagegen"))
import gen_images as g  # noqa: E402

RAW = "https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/"
OUT = "production/series/sheets"
HANDOFF = os.path.join(REPO, "docs", "HANDOFF-014_EP01_SHEETS.md")

LU = "production/LF01/characters/陸鳴鸞-sheet.png"
PEI = "production/LF01/characters/裴含章-sheet.png"
XIAO = "production/EP01/shuohao/characters/images/蕭曜霖-sheet.png"
WEN = "production/LF01/characters/聞人澈-sheet.png"
COURT = "production/LF01/art/陣眼遺跡-sheet.png"
OUTER = "production/EP01/shuohao/art/images/天玄院外景-sheet.png"
CORR = "production/EP01/shuohao/art/images/天玄院東廊-sheet.png"
ROOM = "production/LF01/art/第七室修習室-sheet.png"

STYLE_CHAR = ("approved character sheet of a DIFFERENT character — use it ONLY as the rendering-style and sheet-layout "
              "reference; do not copy the face, hair, costume, colours or weapon")
STYLE_LOC = ("approved environment sheet of a DIFFERENT location in the same world — use it ONLY as the rendering-style, "
             "material and sheet-layout reference; do not copy its architecture or composition")
NO_LETTER = ("Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks "
             "like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.")


def char(key, name, ref, bust, figure, details, palette, avoid, extra=""):
    text = ("Single character model sheet on ONE 3:2 landscape canvas. The canvas is divided into three zones by thin hairline "
            "rules. LEFT ZONE — a vertical column about 34% of the canvas width: one bust portrait, head and shoulders, "
            "front-facing, centred; both shoulders fully visible; the portrait ends in a clean straight horizontal cut just "
            f"below the chest. The bust shows {bust}. RIGHT-TOP ZONE: three FULL-BODY views of the SAME character side by side — "
            "front view, left side profile, back view — on one shared ground line, identical height and proportions, head to toe "
            f"with clear margins. The figure is {figure}. The faces on all full-body views match the bust exactly. "
            f"RIGHT-BOTTOM ZONE: a row of {len(details)} small isolated close-up studies: {'; '.join(details)}. Plain pure white "
            f"background (#FFFFFF) and flat even lighting, no cast shadows. {palette}, readable silhouette from every angle.")
    return dict(key=key, name=name, kind="characters", refs=[(ref, STYLE_CHAR)],
                body=f"{g.STYLE_RENDER}\n\n{text}\n\n{g.SHEET_RULE}{extra}\n\nAvoid: {avoid}. {g.NO_TEXT}")


def beast(key, name, ref, figure, views, details, palette, avoid):
    text = ("Creature / construct model sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. TOP ZONE, about "
            f"68% of the canvas height: exactly THREE full-body views of the SAME subject side by side — {views} — on one shared "
            f"ground line, identical size and proportions, complete with clear margins. The subject is {figure}. BOTTOM ZONE: a row "
            f"of {len(details)} small isolated close-up studies: {'; '.join(details)}. Plain pure white background (#FFFFFF) and "
            f"flat even lighting. {palette}. No human figures anywhere on the sheet.")
    return dict(key=key, name=name, kind="creatures", refs=[(ref, STYLE_CHAR)],
                body=f"{g.STYLE_RENDER}\n\n{text}\n\n{NO_LETTER}\n\nAvoid: {avoid}. {g.NO_TEXT}")


def place(key, name, ref, master, details, light, avoid, refdesc=STYLE_LOC):
    text = ("Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, "
            f"about 72% of the canvas width and 70% of its height: the master establishing view: {master} RIGHT COLUMN and BOTTOM "
            f"ROW: small close-up detail studies of: {'; '.join(details)}. Every detail panel is a close-up crop of the SAME place "
            "shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: "
            f"{light}.")
    return dict(key=key, name=name, kind="locations", refs=[(ref, refdesc)],
                body=f"{g.STYLE_RENDER} {g.STYLE_WORLD}\n\n{text}\n\n{NO_LETTER}\n\nAvoid: {avoid}. {g.NO_TEXT}")


def edit(key, name, kind, base, change, avoid):
    """改圖：只附已通過的那張，其餘一律不動。base 可以是路徑，或本檔另一張的 key。"""
    return dict(key=key, name=name, kind=kind, base=base, refs=[], avoid=avoid,
                body="Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials "
                     f"and the rendering style EXACTLY as they are. Change ONLY this:\n{change}\n\nApply the change consistently in "
                     f"every panel. Do not redesign, add or move anything else.\n\nAvoid: {avoid}. {g.NO_TEXT}")


JOBS = [
    # ---------- 第一批：角色與怪物 ----------
    dict(char("C12", "沈昭寧", LU,
              "a proud, elegant young East Asian woman of twenty with a refined oval face, clear cool dark eyes, straight fine brows, "
              "chin slightly raised, lips closed in a composed line; long ink-black hair, the upper half gathered at the crown with a "
              "slim plain silver hairpin, the rest falling straight down her back; the collar of a white cross-collar sword robe with "
              "fine silver cloud-line embroidery",
              "a slender, perfectly upright young East Asian woman of twenty, a sword cultivator from an old noble family, wearing a "
              "white cross-collar sword robe with fine silver cloud-line embroidery along the collar, cuffs and hem, long narrow "
              "sleeves gathered at the wrist, a pale silver-grey sash with a small antique bronze and jade academy badge, white "
              "trousers and soft white-grey boots; ONE long, slender, straight double-edged sword (jian) in a plain white-lacquered "
              "scabbard with silver fittings — dark one-hand grip directly touching a small, flat, wing-shaped silver guard (never a round disc), scabbard perfectly straight — held upright in the crook of her LEFT arm; right hand relaxed and empty",
              ["the slender straight sword half drawn from its white-lacquered scabbard", "the silver cloud-line embroidery on the cuff",
               "the half-up hair with the plain silver hairpin seen from behind", "the pale sash with the small bronze and jade badge"],
              "white, silver and ink-black palette, cool clear light",
              "red or dark costume, ponytail, smile, curved sabre, broad blade, two swords, katana, round disc guard, curved scabbard, extra-long two-hand grip, bridal or palace dress, bare shoulders, "
              "long trailing sleeves, crown, veil, armour"),
         batch=1, use="第 3、4、9 場，全系列 154 支", check=["白底銀紋，不是全素白也不是藍", "劍細長、筆直、只有一把", "墨黑長髮半束（不是馬尾）",
                                                "神情驕傲，不笑"]),
    dict(char("C13", "阿黎", PEI,
              "a lively, sharp-eyed young woman hunter with sun-tanned skin, a few faint freckles, bright alert dark-brown eyes, thick "
              "natural brows and a confident half-grin; short, choppy, slightly messy black hair ending above the jaw, ONE brown-and-white "
              "hawk feather tucked into the hair above her left ear; the collar of a coarse earth-brown hemp jacket",
              "a wiry, agile young woman hunter from a river valley, an ordinary villager and NOT a cultivator, standing light on her "
              "feet, wearing a practical, modest coarse-hemp jacket in earth brown with a dull moss-green under-layer, loose trousers "
              "bound with cloth leg wraps, woven straw sandals over cloth socks, animal-hide wrist guards on BOTH forearms, a plain "
              "leather belt with ONE short hunting knife in a worn hide sheath at the right hip and ONE coil of rope at the left hip; "
              "empty hands",
              ["the hawk feather in the short choppy hair", "the animal-hide wrist guard", "the short hunting knife in its hide sheath",
               "the coil of rope at the left hip"],
              "earth brown, moss green and warm tan palette, natural daylight",
              "long hair, bun, academy uniform, jade badge, gold filigree, embroidery, sword, bow, quiver, bare midriff, bare legs, "
              "tribal face paint, western ranger, hood, cape, pale skin",
              "\n\nOVERRIDE THE STYLE TEXT FOR HER: her clothes are plain, patched village clothes — no antique-gold filigree, no jade, "
              "no silk. She is an adult and fully clothed."),
         batch=1, use="第 4、6、9 場、片尾曲，全系列 56 支", check=["衣服要粗、沒有金紋玉飾（她不是修行者）", "曬黑、短髮、只有一根羽毛",
                                                        "短刀和繩索都在腰間", "沒有弓"]),
    dict(char("C14", "紀蘊之", LU,
              "a stern, dignified East Asian woman elder in her sixties with a lean face, visible age lines around the eyes and mouth, high "
              "cheekbones and piercing, sharp dark eyes; silver-white hair combed back tightly into a neat high bun fixed with one plain "
              "dark-wood hairpin; the collar of a black formal robe with very dark bronze trim",
              "a tall, straight-backed East Asian woman elder in her sixties, the disciplinary elder of a mountain academy, standing "
              "still with quiet authority, wearing a long, heavy, black (xuan-black) formal robe with wide sleeves, very dark bronze trim "
              "with restrained cloud scrolls, a wide dark sash with an antique bronze and jade academy badge, dark cloth shoes; in her "
              "RIGHT hand ONE rolled bundle of plain bamboo slips tied with a dark cord, the slips blank; left hand resting in front of "
              "her sash; no weapon",
              ["the neat silver bun with the plain wooden hairpin seen from behind", "the rolled bundle of blank bamboo slips in her hand",
               "her sharp eyes with fine age lines", "the dark bronze cloud-scroll trim on the wide sleeve"],
              "xuan black, dark bronze and silver-grey palette, dim cool light",
              "young face, black hair, smile, red costume, weapon, walking stick, crown, phoenix headdress, imperial dress, written "
              "characters on the bamboo slips",
              "\n\nOVERRIDE THE STYLE TEXT FOR HER: she must clearly look over sixty — keep the age lines; do not smooth her into a "
              "young woman with white hair."),
         batch=1, use="第 10 場（空手版 EP02C3 之後各集沿用這張臉）", check=["看得出六十多歲，不是白髮少女", "竹簡上沒有字", "玄黑袍、銀髮挽髻"]),
    dict(beast("EP01X2", "異化青牙狼", XIAO,
               "a mutated Qingya wolf of an Eastern fantasy forest: a real, natural four-legged wolf anatomy but about one and a half "
               "times normal size, lean and long-legged, thick blue-grey fur slightly ragged along the spine, blood-red eyes, long pale "
               "fangs just showing; under the fur, dull dark-red vein-like lines glow faintly in FIXED positions: exactly THREE lines "
               "running from the LEFT shoulder up to the spine, and ONE line on the RIGHT hind leg; it looks uneasy and in pain, head low, "
               "not a snarling monster",
               "left side view, front view, back view, all four paws on the ground",
               ["the three dull-red lines on the left shoulder under the fur", "the single dull-red line on the right hind leg",
                "the head with blood-red eyes and slightly bared fangs", "a front paw with dark claws"],
               "blue-grey fur with small accents of dull dark red",
               "standing on two legs, werewolf, armour, horns, wings, flames, lava cracks, blood, open wounds, drool, saddle, collar, "
               "cute dog face, glowing lines anywhere else on the body, clothing"),
         batch=1, use="第 4、6 場關鍵幀，全系列 48 支", check=["紅紋位置：左肩到背脊三道、右後腿一道，其他地方沒有", "是真狼的身體，不是狼人",
                                                     "沒有血、沒有傷口"]),
    dict(beast("EP01X1", "演武傀儡", XIAO,
               "a training puppet of a mountain cultivation academy, half a head taller than an adult man: a human-proportioned construct "
               "with a solid pale-grey carved stone torso, sturdy dark hardwood arms and legs, round stone-and-bronze ball joints at "
               "shoulders, elbows, hips and knees engraved with thin pale-gold lines, plain wooden mitten-like fists without fingers, and "
               "a smooth egg-shaped stone head with NO face at all — no eyes, no mouth, no nose; old scuffs and shallow practice cuts on "
               "the wood; it carries no weapon",
               "front view, left side view, back view, standing neutrally with arms at its sides",
               ["the smooth faceless stone head", "a shoulder joint with thin pale-gold engraved lines", "the wooden mitten fist",
                "practice cuts on the hardwood forearm"],
               "pale grey stone, dark hardwood and thin pale-gold lines",
               "face, eyes, helmet, armour plates, clothing, hair, robot, mechanical gears, sci-fi panels, glowing core, weapon, "
               "terracotta soldier"),
         batch=1, use="第 3 場 5 支關鍵幀", check=["頭完全沒有五官", "關節是淡金紋，不是發光機械", "沒有武器"]),
    dict(edit("C07B", "聞人澈（無藥袋）", "characters", WEN,
              "- Remove the brown leather herb pouch from his belt in the front, side and back full-body views, and leave only ONE short, "
              "snapped end of thin leather cord hanging where it was attached.\n"
              "- In the bottom row, replace the close-up of the leather pouch with a close-up of that snapped leather cord end on the belt, "
              "with no pouch.\nHis face, hair, robe, belt, hood, rings, hairpin and short staff stay identical.",
              "any bag, pouch or satchel anywhere on the sheet, sword, new ornaments"),
         batch=1, use="第 8 場後半～第 12 場 5 支", check=["四個地方的藥袋都拿掉（正、側、背、下排特寫）", "臉和衣服跟原圖一樣"]),
    # ---------- 第二批：古林與河谷 ----------
    dict(place("L05", "青嵐古林（日）", COURT,
               "deep inside the ancient Qinglan forest — a narrow mossy footpath enters from the left foreground and winds toward the RIGHT, "
               "deeper into the forest; colossal ancient trees with huge tangled roots, thick moss over everything, dense fog slicing the "
               "light into separate slanting shafts; right of centre, ONE old stone stele, chest-high, tilted and half buried in moss, only a "
               "short stretch of its worn, broken carving showing.",
               ["the half-buried mossy stele with its broken carving", "huge interlocking tree roots covered in moss",
                "a dark wolf-den opening under roots with grass flattened toward the right", "a half-buried fragment of an old carved stone "
                "slab with a snapped edge", "a tall moss-covered rock wall"],
               "cool, dim daylight filtered through fog, muted deep green and teal",
               "round stone courtyard, three pillars, crystal, altar, stairs, buildings, wolves, glowing runes, red light, readable writing",
               "approved environment sheet of ANOTHER spot in the SAME forest — match its trees, moss, fog and stone material, but this is a "
               "wild forest path: do NOT include its round stone courtyard, its pillars or its crystal"),
         batch=2, use="第 6 場、片頭", check=["只有一塊石碑，沒有石庭、石柱、晶石", "小路往畫面右邊深入", "碑上沒有像字的刻痕"]),
    dict(edit("L05-night", "青嵐古林（夜）", "locations", "L05",
              "- Turn day into deep night: cold blue moonlight cut into slanting shafts by the dense fog, dark blue-teal shadows, the stele "
              "faintly edged by moonlight.",
              "daylight, warm light, lanterns, red light, eyes in the fog, visible moon disc"),
         batch=2, use="第 1 場 3 支", check=["構圖和日間版一致，只有光線變", "霧裡沒有紅光（紅光是片段裡才加）"]),
    dict(place("EP01L3", "青嵐古林入口（靈壓障壁）", COURT,
               "the edge of the ancient Qinglan forest in daytime — a gentle grassy slope with a small dirt path in the foreground leading "
               "straight to the tree line; between the grass and the trees stands an invisible, transparent barrier across the whole forest edge, "
               "visible ONLY as slight water-like ripples and refraction that gently bend the trees and fog behind it; behind it, dense white "
               "fog and colossal ancient trees.",
               ["the ripple distortion of the air where a branch is bent by refraction", "the point where the dirt path meets the barrier",
                "the misty giant trunks behind the barrier", "the grass of the slope at the forest edge"],
               "soft overcast daylight outside, darker foggy green inside the forest",
               "glowing wall, energy shield, blue or gold force field, hexagons, glass pane, portal, gate, stone pillars, courtyard, crystal",
               "approved environment sheet of a place deep inside the SAME forest — match its trees, moss and fog, but this is the outer edge of "
               "the forest: do NOT include its stone courtyard, pillars or crystal"),
         batch=2, use="第 6 場 4 支", check=["障壁是水波狀的折射，不是發光的牆", "林外草坡和林內濃霧分得清楚"]),
    dict(edit("EP01L3-open", "青嵐古林入口（障壁讓開）", "locations", "EP01L3",
              "- Directly over the dirt path, the ripples of the transparent barrier part to both sides like a curtain of water, leaving ONE clear, "
              "undistorted opening about as wide as two people; through it the path continues into the foggy forest. The rest of the barrier "
              "still ripples.",
              "glow, light beams, door frame, archway, portal ring"),
         batch=2, use="第 6 場 1 支關鍵幀（可最後再出）", check=["開口在小路正上方", "沒有發光"]),
    dict(place("EP01L4", "古林峽谷三陣點 ①藤蔓封死", COURT,
               "a canyon deep in the ancient Qinglan forest, seen along its floor — tall moss-covered rock walls on both sides; the far end of "
               "the canyon is COMPLETELY sealed by a wall of gigantic, thick, living green vines, nothing visible behind it; on the canyon floor "
               "in the middle distance stand exactly THREE waist-high carved stone array posts, far apart from each other in a wide triangle: "
               "one near at the left, one far at the right, one far at the centre; a thick tangle of old tree roots spills down the RIGHT wall.",
               ["one waist-high array post with worn, broken carving", "the wall of gigantic living vines sealing the canyon end",
                "the tangle of thick tree roots at the right wall", "the mossy canyon floor of broken stone slabs"],
               "cold afternoon light from above, thin mist, posts dark and NOT glowing",
               "round courtyard, central altar, crystal, a fourth post, posts close together, red light, open gap behind the vines, stairs",
               "approved environment sheet of the stone courtyard that lies BEHIND this canyon — match its stone posts' material and carving "
               "style, trees, moss and fog; but this is the canyon in front of it: do NOT show the round courtyard, the altar or the crystal"),
         batch=2, use="第 7 場 5 支（S07-01～05）", check=["剛好三個陣點：左前、右後、中後", "盡頭被藤蔓完全封住", "樹根在右側", "沒有紅光"]),
    dict(edit("EP01L4-battle", "古林峽谷三陣點 ②戰鬥版", "locations", "EP01L4",
              "- The gigantic vines at the far end are now dead: brown, dry, cracked and pulled aside to both walls, opening a wide gap; through the "
              "gap, in mist, a few steps lead down toward a dim round stone courtyard.\n"
              "- Light: a dark, cold, overcast afternoon, as if the sun were veiled; a very thin, dull-red haze only high above the treetops and low "
              "at the far end of the canyon.\nThe three array posts stay dark, in the same positions; the roots at the right wall stay.",
              "green vines at the canyon end, light beams, fire, red floodlight over the whole scene, creatures"),
         batch=2, use="第 8 場大部分（ref 片段一律上傳這張，不要傳①）", check=["三個陣點位置沒跑掉", "藤蔓枯黃、已退開", "紅霧很淡，沒有光柱"]),
    dict(edit("EP01L4-pillars", "古林峽谷三陣點 ③紅光柱", "locations", "EP01L4-battle",
              "- From the top of EACH of the three array posts, one vertical dark-crimson beam of light shoots straight up into the sky: exactly THREE "
              "beams. Dull-red mist rolls low along the canyon floor, and the rock walls catch faint red reflections.",
              "a fourth beam, beams from the ground or from the courtyard, orange fire, explosion, purple light"),
         batch=2, use="第 8 場光柱沖天的 5 支", check=["剛好三根光柱，都從陣點頂端出來", "暗紅，不是橘色火焰"]),
    dict(place("EP01L1", "青嵐河谷（谷口）", OUTER,
               "the mouth of the Qinglan river valley — a clear, shallow river flows from the misty ancient forest in the RIGHT background toward the "
               "LEFT foreground; a bank of silt and round pebbles; gentle shrub-covered slopes and big rocks on both sides; on the RIGHT, close to "
               "the bank, one large flat-topped boulder a person could sit on; an open stretch of pebble bank in the centre.",
               ["the large flat-topped boulder by the bank", "the silt bank where the ripple marks run upstream, against the flow",
                "a patch of withered, blackened plants beside the water", "a line of deep beast footprints in the mud",
                "the misty ancient forest at the upstream end"],
               "cool, overcast morning light, soft mist upstream",
               "buildings, bridge, boats, waterfalls, floating mountains, bones, animals, snow, tropical plants"),
         batch=2, use="第 4 場前半（S04-01～07）", check=["上游的霧林在畫面右後方", "右側有可以坐人的大岩石", "沒有建築"]),
    dict(place("EP01L1-deep", "青嵐河谷（深處）", OUTER,
               "the upper, deeper part of the same river valley — narrower and gloomier; the shallow river at the back, thicker fog and the ancient "
               "forest upstream in the far background; at the RIGHT a rock wall with a low heap of old, dry animal bones leaning against it; at the "
               "LEFT a tall climbable rock outcrop high enough to stand and shoot from; an open, flat, pebble-and-dirt clearing in the centre; "
               "a few scattered broken bones and a patch of blackened, withered plants on the ground.",
               ["the heap of dry animal bones against the rock wall", "a broken bone whose snapped end is blackened, dry and clean",
                "the blackened, withered plants", "the tall rock outcrop on the left"],
               "cold, flat, overcast morning light, denser fog",
               "blood, flesh, carcass, human skulls, animals, buildings, warm sunlight",
               "approved environment sheet used ONLY as the rendering-style and sheet-layout reference; also attach the approved 'valley mouth' "
               "sheet as Image 2 and match its river, pebbles, rocks and plants — it is the same valley further upstream"),
         batch=2, also="EP01L1", use="第 4 場後半（S04-08～18）", check=["骨堆在右側岩壁邊", "左側有高岩", "沒有血肉、沒有人骨"]),
    dict(place("L10", "古林林外（黃昏）", COURT,
               "outside the edge of the ancient Qinglan forest — a gentle open grassy slope; at the RIGHT foreground, ONE old fallen tree trunk "
               "lying across the grass, thick enough to sit on; the foggy ancient forest rises at the LEFT and behind; in the far distance a small "
               "path winds away; a wide open sky above.",
               ["the weathered fallen trunk with peeling bark", "the dark, foggy tree line", "the small path through the grass",
                "evening light on the grass"],
               "low golden-orange sunset light raking across the grass, long shadows, cool fog inside the forest",
               "crack in the sky, stone ruins, buildings, campfire, pillars, crystal, visible sun disc in every panel",
               "approved environment sheet of a place deep inside the SAME forest — match its trees and fog only; this is the open slope outside "
               "the forest: do NOT include its stone courtyard, pillars or crystal"),
         batch=2, use="第 9 場、片尾曲，全系列 41 支", check=["倒木在右前、古林在左後", "天空乾淨，沒有裂痕（裂痕是片段裡才加）"]),
    dict(edit("L10-night", "古林林外（夜）", "locations", "L10",
              "- Turn sunset into a clear, quiet night: soft blue moonlight on the grass and the fallen trunk, a deep-blue sky with a few faint stars, "
              "dark forest edge with pale fog.",
              "sunset colours, campfire, lantern, crack in the sky, large moon disc"),
         batch=2, use="片尾曲 1 支（可最後再出）", check=["構圖和黃昏版一致"]),
    # ---------- 第三批：天玄院與青嵐城 ----------
    dict(place("L06", "新生演武場", OUTER,
               "the freshmen's training ground of the mountain academy — a large, flat, SQUARE field of pale raked sand enclosed by a low carved stone "
               "balustrade; along the LEFT side stand exactly SIX separate dark-wood weapon racks in one row, one weapon type per rack: broad sabres, "
               "straight swords, long spears, short bows, massive heavy blades, short dark staves; an open centre with plenty of empty sand; behind "
               "it, tiled academy halls climbing the mountainside.",
               ["the six weapon racks in a row", "a rack of plain, narrow, straight-bladed single-edged long sabres in plain black scabbards with "
                "grey-cloth grips", "the carved stone balustrade at the edge of the sand", "footprints and scuffs in the raked sand"],
               "bright, clear morning sunlight with crisp shadows",
               "wooden training dummies, puppets, grass field, arena seating, banners with writing, modern sports ground, stage",
               "approved environment sheet of the SAME academy seen from outside — match its roofs, dark timber, stone and bronze details; do not "
               "copy its composition"),
         batch=3, use="第 3 場 9 支，全系列 35 支", check=["六座兵器架分開、種類不同", "是方形沙地，不是石板", "場上沒有傀儡"]),
    dict(place("EP01L2", "院內測定室（陣紋未亮）", ROOM,
               "a small, windowless stone chamber inside the academy — in the centre, a low, round stone platform about four paces wide, its whole top "
               "carved with concentric array patterns; in the middle of the platform stands ONE waist-high antique measuring stand of dull dark "
               "bronze, whose flat round top is engraved with exactly THREE concentric rings; at the LEFT, an open dark-wood doorway wide enough for "
               "three people, with a corridor outside; bronze wall lamps on the stone walls; clear floor space at the right of the platform.",
               ["the bronze stand's round top with its three concentric rings", "the carved concentric patterns on the edge of the stone platform",
                "the wide doorway with the corridor beyond", "a bronze wall lamp on rough stone"],
               "dim, warm lamplight on cold stone; all carvings dark and NOT glowing",
               "windows, furniture, glowing runes, crystal ball, sci-fi console, sundial numerals, compass, throne",
               "approved environment sheet of another INTERIOR in the same academy — match its dark timber, bronze and rendering style only"),
         batch=3, use="第 5 場，全系列 16 支", check=["測定台面剛好三圈，沒有刻度、沒有字", "門在左邊，站得下三個人", "陣紋是暗的"]),
    dict(edit("EP01L2-lit", "院內測定室（陣紋亮起）", "locations", "EP01L2",
              "- All the carved concentric patterns on the stone platform and the three rings on the bronze stand now glow with a soft pale-gold light, "
              "which gently lights the walls from below; the lamps look dimmer by comparison.",
              "blue, red or purple light, light beams, floating symbols, sparks, smoke"),
         batch=3, use="第 5 場 1 支關鍵幀（S05-03）", check=["淡金色，不是藍也不是紅", "沒有光柱、沒有浮空符號"]),
    dict(place("L09", "天玄院議事廳", CORR,
               "the council hall of the academy at night — a large, dim hall; ONE long, heavy, dark-wood table runs from the centre to the right; on it "
               "an unrolled old terrain map of a forest, drawn only with ink mountains, trees and a river, with a few vermilion circles and no writing, "
               "and a bronze candlestick with lit candles; tall narrow lattice windows high in the back wall let in cold light; the big double door is "
               "at the LEFT; rows of dark pillars vanish into shadow.",
               ["the unrolled ink terrain map with vermilion circles", "the bronze candlestick with a burning candle", "the high windows with cold light",
                "the heavy double door at the left"],
               "very dim: cold blue light from the high windows, small warm pools of candlelight",
               "throne, chairs full of people, writing on the map, scroll calligraphy, plaques with characters, bright cheerful light",
               "approved environment sheet of a corridor in the SAME academy — match its dark timber, pillars and bronze lantern details; do not copy "
               "its composition"),
         batch=3, use="第 10 場、片尾曲，全系列 26 支", check=["地圖上沒有字", "門在左、長桌在中右", "夠昏暗"]),
    dict(place("EP01L6", "後院廢棄訓練場（夜）", OUTER,
               "an abandoned training yard behind the academy at night — knee-high wild grass has taken over; several big round stone columns lie "
               "toppled in the grass; in the RIGHT foreground one toppled column shows many old, weathered sabre cuts, crossing at different angles; an "
               "old courtyard wall and dark tiled roofs in the far background; some open space among the grass in the centre.",
               ["the old sabre cuts on the toppled column, edges worn smooth", "wild grass growing over a fallen column",
                "the broken top of another column", "the courtyard wall and roofs under moonlight"],
               "cold, clear moonlight, long soft shadows, faint mist in the grass",
               "standing intact temple, statues, graves, fresh cuts, glowing marks, lanterns, daylight, writing on the columns",
               "approved environment sheet of the SAME academy seen from outside — match its roofs and stone; do not copy its composition"),
         batch=3, use="第 11 場，全系列 25 支", check=["刀痕看得清楚，而且是舊的", "有刀痕的石柱在右前", "沒有燈火"]),
    dict(place("L08", "藏書閣外廊（夜）", OUTER,
               "the outer veranda of the academy library at night — a multi-storey timber pavilion on a high stone terrace; a WIDE flight of stone steps "
               "leads up to it, broad enough for people to crouch around a map; along the veranda a single row of thick vermilion-lacquered round "
               "columns; a few bronze lanterns hang under the eaves; deep shadow behind the leftmost column.",
               ["a vermilion-lacquered column with a dark hiding place behind it", "the wide stone steps with slanting moonlight",
                "a bronze lantern under the eaves", "the closed lattice doors of the library"],
               "clear moonlight falling diagonally across the steps, small warm lantern light under the eaves",
               "name plaque with characters, books outside, daylight, snow, red paper lanterns, modern library",
               "approved environment sheet of the SAME academy — match its roofs, timber and bronze details; do not copy its composition"),
         batch=3, use="第 12 場、片頭片尾", check=["石階夠寬", "柱子是朱漆圓柱", "匾額上沒有字"]),
    dict(place("EP01L7", "男舍後門（夜）", CORR,
               "the narrow back door of the men's dormitory at night, seen from OUTSIDE — a plain, slightly shabby one-storey timber building with ONE "
               "narrow single wooden door standing a hand's width ajar, dark inside; in front of it a stone-slab footpath and a low wall with a few "
               "potted herbs.",
               ["the narrow wooden door slightly ajar", "the stone-slab footpath", "the low wall in moonlight"],
               "only quiet blue moonlight, no lamps",
               "grand entrance, double doors, gold decoration, lit windows, lanterns, plaque with characters",
               "approved environment sheet of a corridor in the SAME academy — match its timber only; this place is much plainer and has no gold "
               "decoration"),
         batch=3, use="第 12 場 1 支", check=["窄小單扇門，樸素，沒有金飾", "只有月光"]),
    dict(place("L07", "青嵐城主街（清晨）", OUTER,
               "the main street of Qinglan, a lively town at the foot of the mountain — a long, straight street paved with blue-grey stone slabs; two-storey "
               "timber shopfronts on both sides with plain, single-colour cloth awnings and blank cloth shop banners; at the RIGHT foreground a "
               "steamed-bun stall with stacked bamboo steamers giving off white steam; the street runs to distant mountains, and a VERY LARGE open sky "
               "fills the upper half of the picture.",
               ["the bun stall with steaming bamboo steamers", "a blank cloth shop banner", "the timber shopfronts and tiled eaves",
                "the wide open sky between the roofs, seen from street level"],
               "fresh, clear early-morning sunlight, light mist at the far end",
               "crack in the sky, writing on banners or signs, red lanterns with characters, palace, modern objects, floating islands, flying ships",
               "approved environment sheet of the academy on the mountain above this town — match the rendering style and roof-tile craft; but this is an "
               "ordinary people's town, simpler and warmer, with little gold"),
         batch=3, use="第 13 場、片頭片尾，全系列 18 支", check=["招牌布幌全部空白", "天空佔上半部、乾淨沒有裂痕", "是平民街道，不是宮殿"]),
]

# 驗圖後要小修的圖：修好、驗過就從這裡刪掉。src 是要改的那張（已存 _rejected/）。
BRANCH_RAW = "https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/claude/blissful-cori-jllluh/"
FIXES = [
    dict(key="C12", src=f"{OUT}/_rejected/C12_沈昭寧-sheet_try1.png",
         why="人物通過；劍（握把和劍格間多一截白鞘、圓盤劍格像日本刀）和袖子（正面收口、側面敞口）前後不一致",
         text="""Edit Image 1. Keep it exactly as it is — same face, hair, earrings, robe colour, embroidery, sash, poses, panel layout, canvas ratio and rendering style. Fix ONLY these two things:

1. THE SWORD. In the front, side and back full-body views and in the close-up, it must be the SAME Chinese straight sword (jian): a dark-blue wrapped one-hand grip with a silver pommel, the grip DIRECTLY touching a small, flat, wing-shaped silver guard, and right below the guard the mouth of a perfectly straight white-lacquered scabbard with silver fittings. Remove the extra white section between the grip and the guard. No round disc guard, no katana look, no curve in the scabbard, no extra-long two-hand grip. The close-up shows the same sword half drawn, with a straight, narrow, double-edged blade.

2. THE SLEEVES. In all three full-body views, BOTH arms have the same sleeves: long, slim sleeves gathered into a fitted white cuff at the wrist, with the silver cloud embroidery on the cuff. No wide open bell sleeves. The sleeve close-up shows this same fitted cuff.

Change nothing else. No text, no letters, no labels, no watermark."""),
]
GPT_RULES = [
    "# 給 GPT 的指示（先讀這節）", "",
    "你正在協助《九曜：天墟》動畫出設定圖。請照下面做：", "",
    "1. 使用者說編號（例如「做 C12」「做 C13」），你就找到那一節，**一次只做那一張**。",
    "2. 該節灰底區塊是完整的生圖提示詞，**原文照用，不要翻譯、縮寫或自行增減**。",
    "3. 「上傳」欄的圖是參考圖，生圖前一定要先看到它。打不開連結就請使用者把那張圖貼進對話，不要憑空畫。",
    "4. 同一編號如果出現在「待修圖」，先做「待修圖」的改圖，不要重做新圖。",
    "5. 出圖後對照「檢查」欄自己看一遍，不符合就直說哪裡不符。",
    "6. 圖上不要有任何文字、編號、浮水印。", ""]

BY = {j["key"]: j for j in JOBS}
FNAME = {j["key"]: f"{OUT}/{j['kind']}/{j['key']}_{j['name'].split('（')[0].split(' ')[0]}-sheet.png" for j in JOBS}
BATCH = {1: "第一批：角色與怪物（6 張）", 2: "第二批：古林與河谷", 3: "第三批：天玄院與青嵐城"}


def link(p):
    return f"[{os.path.basename(p)}]({RAW}{quote(p)})"


def section(n, j):
    ups, lines = [], []
    if "base" in j:
        if j["base"] in BY:
            ups.append(f"先出完並通過的 **{j['base']} {BY[j['base']]['name']}**")
        else:
            ups.append(link(j["base"]))
        lines.append("Image 1: the approved sheet to edit.")
    for i, (p, d) in enumerate(j["refs"], 1):
        ups.append(link(p))
        lines.append(f"Image {i}: {d}.")
    if j.get("also"):
        ups.append(f"先出完並通過的 **{j['also']} {BY[j['also']]['name']}**")
        lines.append("Image 2: the approved sheet of the same valley at its mouth.")
    kind = "改圖" if "base" in j else "新圖"
    return [f"## {n}. {j['key']} {j['name']}（{kind}）", "", f"- **用在：** {j['use']}", f"- **上傳：** {'、'.join(ups)}",
            f"- **存成：** `{FNAME[j['key']]}`", f"- **檢查：** {'；'.join(j['check'])}", "",
            "```text", "Reference images:\n" + "\n".join(lines) + "\n\n" + j["body"], "```", ""]


def fix_sections():
    L = ["# 待修圖（優先做）", ""]
    if not FIXES:
        return L + ["目前沒有。", ""]
    for f in FIXES:
        j = BY[f["key"]]
        assert os.path.exists(os.path.join(REPO, f["src"])), f["src"]
        L += [f"## 修 {j['key']} {j['name']}", "", f"- **原因：** {f['why']}",
              f"- **上傳：** [{os.path.basename(f['src'])}]({BRANCH_RAW}{quote(f['src'])})（在原本的對話裡改就不用再附）",
              f"- **存成：** `{FNAME[f['key']]}`", f"- **檢查：** {'；'.join(j['check'])}；三個全身圖的劍和袖子完全一樣" if f["key"] == "C12"
              else f"- **檢查：** {'；'.join(j['check'])}", "", "```text", "Reference images:\nImage 1: the sheet to edit.\n\n" + f["text"], "```", ""]
    return L


def main():
    keys = [j["key"] for j in JOBS]
    assert len(keys) == len(set(keys))
    for i, j in enumerate(JOBS):
        for need in [j.get("base"), j.get("also")]:
            if need in BY:
                assert keys.index(need) < i, f"{j['key']} 要排在 {need} 後面"
        for p in [p for p, _ in j["refs"]] + ([j["base"]] if j.get("base") and j["base"] not in BY else []):
            assert os.path.exists(os.path.join(REPO, p)), p
    n_edit = sum("base" in j for j in JOBS)
    L = ["# 《九曜：天墟》HANDOFF-014　EP01 缺的設定圖", "",
         f"> 由 `production/series/sheets/ep01_sheets.py` 產生，**不要手改**。共 {len(JOBS)} 張：{len(JOBS) - n_edit} 張新圖、{n_edit} 張改圖。",
         "> 執行者：咖哩出圖，出完傳回 Claude 驗圖。通過才拿來當後面的參考。", "",
         *GPT_RULES, *fix_sections(),
         "# 怎麼做（咖哩看）", "",
         "1. **一張開一個新對話**，只附「上傳」那一欄的圖，貼上整段提示詞。多附參考圖會照抄別的角色（聞人澈第 1 次就是這樣失敗）。",
         "2. **角色用 ChatGPT**；場景用 ChatGPT 或 Gemini Pro 都可以。",
         "3. **改圖**要等原圖驗過再做，附的是通過的那一張。",
         "4. 對照「檢查」那一行，有錯就在同一對話只講那一點；改兩次還不對就開新對話重出。",
         "5. 出一張傳一張也可以，不用等整批。橫式 3:2 或 16:9 都收。", "",
         "**先出這 5 張最划算**（EP01 用得最多，也最早看得出畫風對不對）：C12 沈昭寧、C13 阿黎、EP01X2 異化青牙狼、EP01L1 青嵐河谷、EP01L4 古林峽谷①。", "",
         "# 總表", "", "| # | 編號 | 名稱 | 類型 | 用在 |", "|---|---|---|---|---|"]
    for n, j in enumerate(JOBS, 1):
        L.append(f"| {n} | {j['key']} | {j['name']} | {'改圖' if 'base' in j else '新圖'} | {j['use']} |")
    L.append("")
    L += ["不用出設定圖：`EP01L5` 陣眼殘響（只有一支，直接出關鍵幀）。", ""]
    cur = None
    for n, j in enumerate(JOBS, 1):
        if j["batch"] != cur:
            cur = j["batch"]
            L += [f"# {BATCH[cur]}", ""]
        L += section(n, j)
    open(HANDOFF, "w", encoding="utf-8").write("\n".join(L))
    print(f"✓ {os.path.relpath(HANDOFF, REPO)}：{len(JOBS)} 張（新 {len(JOBS) - n_edit}、改 {n_edit}）")


if __name__ == "__main__":
    main()
