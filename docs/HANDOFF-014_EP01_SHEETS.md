# 《九曜：天墟》HANDOFF-014　EP01 缺的設定圖

> 由 `production/series/sheets/ep01_sheets.py` 產生，**不要手改**。共 25 張：18 張新圖、7 張改圖。
> 執行者：咖哩出圖，出完傳回 Claude 驗圖。通過才拿來當後面的參考。

# 給 GPT 的指示（先讀這節）

你正在協助《九曜：天墟》動畫出設定圖。請照下面做：

1. 使用者說編號（例如「做 C12」「做 C13」），你就找到那一節，**一次只做那一張**。
2. 該節灰底區塊是完整的生圖提示詞，**原文照用，不要翻譯、縮寫或自行增減**。
3. 「上傳」欄的圖是參考圖，生圖前一定要先看到它。打不開連結就請使用者把那張圖貼進對話，不要憑空畫。
4. 同一編號如果出現在「待修圖」，先做「待修圖」的改圖，不要重做新圖。
5. 出圖後對照「檢查」欄自己看一遍，不符合就直說哪裡不符。
6. 圖上不要有任何文字、編號、浮水印。

# 待修圖（優先做）

## 修 C12 沈昭寧

- **原因：** 人物通過；劍（握把和劍格間多一截白鞘、圓盤劍格像日本刀）和袖子（正面收口、側面敞口）前後不一致
- **上傳：** [C12_沈昭寧-sheet_try1.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/claude/blissful-cori-jllluh/production/series/sheets/_rejected/C12_%E6%B2%88%E6%98%AD%E5%AF%A7-sheet_try1.png)（在原本的對話裡改就不用再附）
- **存成：** `production/series/sheets/characters/C12_沈昭寧-sheet.png`
- **檢查：** 白底銀紋，不是全素白也不是藍；劍細長、筆直、只有一把；墨黑長髮半束（不是馬尾）；神情驕傲，不笑；三個全身圖的劍和袖子完全一樣

```text
Reference images:
Image 1: the sheet to edit.

Edit Image 1. Keep it exactly as it is — same face, hair, earrings, robe colour, embroidery, sash, poses, panel layout, canvas ratio and rendering style. Fix ONLY these two things:

1. THE SWORD. In the front, side and back full-body views and in the close-up, it must be the SAME Chinese straight sword (jian): a dark-blue wrapped one-hand grip with a silver pommel, the grip DIRECTLY touching a small, flat, wing-shaped silver guard, and right below the guard the mouth of a perfectly straight white-lacquered scabbard with silver fittings. Remove the extra white section between the grip and the guard. No round disc guard, no katana look, no curve in the scabbard, no extra-long two-hand grip. The close-up shows the same sword half drawn, with a straight, narrow, double-edged blade.

2. THE SLEEVES. In all three full-body views, BOTH arms have the same sleeves: long, slim sleeves gathered into a fitted white cuff at the wrist, with the silver cloud embroidery on the cuff. No wide open bell sleeves. The sleeve close-up shows this same fitted cuff.

Change nothing else. No text, no letters, no labels, no watermark.
```

# 怎麼做（咖哩看）

1. **一張開一個新對話**，只附「上傳」那一欄的圖，貼上整段提示詞。多附參考圖會照抄別的角色（聞人澈第 1 次就是這樣失敗）。
2. **角色用 ChatGPT**；場景用 ChatGPT 或 Gemini Pro 都可以。
3. **改圖**要等原圖驗過再做，附的是通過的那一張。
4. 對照「檢查」那一行，有錯就在同一對話只講那一點；改兩次還不對就開新對話重出。
5. 出一張傳一張也可以，不用等整批。橫式 3:2 或 16:9 都收。

**先出這 5 張最划算**（EP01 用得最多，也最早看得出畫風對不對）：C12 沈昭寧、C13 阿黎、EP01X2 異化青牙狼、EP01L1 青嵐河谷、EP01L4 古林峽谷①。

# 總表

| # | 編號 | 名稱 | 類型 | 用在 |
|---|---|---|---|---|
| 1 | C12 | 沈昭寧 | 新圖 | 第 3、4、9 場，全系列 154 支 |
| 2 | C13 | 阿黎 | 新圖 | 第 4、6、9 場、片尾曲，全系列 56 支 |
| 3 | C14 | 紀蘊之 | 新圖 | 第 10 場（空手版 EP02C3 之後各集沿用這張臉） |
| 4 | EP01X2 | 異化青牙狼 | 新圖 | 第 4、6 場關鍵幀，全系列 48 支 |
| 5 | EP01X1 | 演武傀儡 | 新圖 | 第 3 場 5 支關鍵幀 |
| 6 | C07B | 聞人澈（無藥袋） | 改圖 | 第 8 場後半～第 12 場 5 支 |
| 7 | L05 | 青嵐古林（日） | 新圖 | 第 6 場、片頭 |
| 8 | L05-night | 青嵐古林（夜） | 改圖 | 第 1 場 3 支 |
| 9 | EP01L3 | 青嵐古林入口（靈壓障壁） | 新圖 | 第 6 場 4 支 |
| 10 | EP01L3-open | 青嵐古林入口（障壁讓開） | 改圖 | 第 6 場 1 支關鍵幀（可最後再出） |
| 11 | EP01L4 | 古林峽谷三陣點 ①藤蔓封死 | 新圖 | 第 7 場 5 支（S07-01～05） |
| 12 | EP01L4-battle | 古林峽谷三陣點 ②戰鬥版 | 改圖 | 第 8 場大部分（ref 片段一律上傳這張，不要傳①） |
| 13 | EP01L4-pillars | 古林峽谷三陣點 ③紅光柱 | 改圖 | 第 8 場光柱沖天的 5 支 |
| 14 | EP01L1 | 青嵐河谷（谷口） | 新圖 | 第 4 場前半（S04-01～07） |
| 15 | EP01L1-deep | 青嵐河谷（深處） | 新圖 | 第 4 場後半（S04-08～18） |
| 16 | L10 | 古林林外（黃昏） | 新圖 | 第 9 場、片尾曲，全系列 41 支 |
| 17 | L10-night | 古林林外（夜） | 改圖 | 片尾曲 1 支（可最後再出） |
| 18 | L06 | 新生演武場 | 新圖 | 第 3 場 9 支，全系列 35 支 |
| 19 | EP01L2 | 院內測定室（陣紋未亮） | 新圖 | 第 5 場，全系列 16 支 |
| 20 | EP01L2-lit | 院內測定室（陣紋亮起） | 改圖 | 第 5 場 1 支關鍵幀（S05-03） |
| 21 | L09 | 天玄院議事廳 | 新圖 | 第 10 場、片尾曲，全系列 26 支 |
| 22 | EP01L6 | 後院廢棄訓練場（夜） | 新圖 | 第 11 場，全系列 25 支 |
| 23 | L08 | 藏書閣外廊（夜） | 新圖 | 第 12 場、片頭片尾 |
| 24 | EP01L7 | 男舍後門（夜） | 新圖 | 第 12 場 1 支 |
| 25 | L07 | 青嵐城主街（清晨） | 新圖 | 第 13 場、片頭片尾，全系列 18 支 |

不用出設定圖：`EP01L5` 陣眼殘響（只有一支，直接出關鍵幀）。

# 第一批：角色與怪物（6 張）

## 1. C12 沈昭寧（新圖）

- **用在：** 第 3、4、9 場，全系列 154 支
- **上傳：** [陸鳴鸞-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/characters/%E9%99%B8%E9%B3%B4%E9%B8%9E-sheet.png)
- **存成：** `production/series/sheets/characters/C12_沈昭寧-sheet.png`
- **檢查：** 白底銀紋，不是全素白也不是藍；劍細長、筆直、只有一把；墨黑長髮半束（不是馬尾）；神情驕傲，不笑

```text
Reference images:
Image 1: approved character sheet of a DIFFERENT character — use it ONLY as the rendering-style and sheet-layout reference; do not copy the face, hair, costume, colours or weapon.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed.

Single character model sheet on ONE 3:2 landscape canvas. The canvas is divided into three zones by thin hairline rules. LEFT ZONE — a vertical column about 34% of the canvas width: one bust portrait, head and shoulders, front-facing, centred; both shoulders fully visible; the portrait ends in a clean straight horizontal cut just below the chest. The bust shows a proud, elegant young East Asian woman of twenty with a refined oval face, clear cool dark eyes, straight fine brows, chin slightly raised, lips closed in a composed line; long ink-black hair, the upper half gathered at the crown with a slim plain silver hairpin, the rest falling straight down her back; the collar of a white cross-collar sword robe with fine silver cloud-line embroidery. RIGHT-TOP ZONE: three FULL-BODY views of the SAME character side by side — front view, left side profile, back view — on one shared ground line, identical height and proportions, head to toe with clear margins. The figure is a slender, perfectly upright young East Asian woman of twenty, a sword cultivator from an old noble family, wearing a white cross-collar sword robe with fine silver cloud-line embroidery along the collar, cuffs and hem, long narrow sleeves gathered at the wrist, a pale silver-grey sash with a small antique bronze and jade academy badge, white trousers and soft white-grey boots; ONE long, slender, straight double-edged sword (jian) in a plain white-lacquered scabbard with silver fittings — dark one-hand grip directly touching a small, flat, wing-shaped silver guard (never a round disc), scabbard perfectly straight — held upright in the crook of her LEFT arm; right hand relaxed and empty. The faces on all full-body views match the bust exactly. RIGHT-BOTTOM ZONE: a row of 4 small isolated close-up studies: the slender straight sword half drawn from its white-lacquered scabbard; the silver cloud-line embroidery on the cuff; the half-up hair with the plain silver hairpin seen from behind; the pale sash with the small bronze and jade badge. Plain pure white background (#FFFFFF) and flat even lighting, no cast shadows. white, silver and ink-black palette, cool clear light, readable silhouette from every angle.

LAYOUT CHECK: exactly THREE full-body figures in the top-right zone — front, left profile, back. Not four, no three-quarter view.

Avoid: red or dark costume, ponytail, smile, curved sabre, broad blade, two swords, katana, round disc guard, curved scabbard, extra-long two-hand grip, bridal or palace dress, bare shoulders, long trailing sleeves, crown, veil, armour. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 2. C13 阿黎（新圖）

- **用在：** 第 4、6、9 場、片尾曲，全系列 56 支
- **上傳：** [裴含章-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/characters/%E8%A3%B4%E5%90%AB%E7%AB%A0-sheet.png)
- **存成：** `production/series/sheets/characters/C13_阿黎-sheet.png`
- **檢查：** 衣服要粗、沒有金紋玉飾（她不是修行者）；曬黑、短髮、只有一根羽毛；短刀和繩索都在腰間；沒有弓

```text
Reference images:
Image 1: approved character sheet of a DIFFERENT character — use it ONLY as the rendering-style and sheet-layout reference; do not copy the face, hair, costume, colours or weapon.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed.

Single character model sheet on ONE 3:2 landscape canvas. The canvas is divided into three zones by thin hairline rules. LEFT ZONE — a vertical column about 34% of the canvas width: one bust portrait, head and shoulders, front-facing, centred; both shoulders fully visible; the portrait ends in a clean straight horizontal cut just below the chest. The bust shows a lively, sharp-eyed young woman hunter with sun-tanned skin, a few faint freckles, bright alert dark-brown eyes, thick natural brows and a confident half-grin; short, choppy, slightly messy black hair ending above the jaw, ONE brown-and-white hawk feather tucked into the hair above her left ear; the collar of a coarse earth-brown hemp jacket. RIGHT-TOP ZONE: three FULL-BODY views of the SAME character side by side — front view, left side profile, back view — on one shared ground line, identical height and proportions, head to toe with clear margins. The figure is a wiry, agile young woman hunter from a river valley, an ordinary villager and NOT a cultivator, standing light on her feet, wearing a practical, modest coarse-hemp jacket in earth brown with a dull moss-green under-layer, loose trousers bound with cloth leg wraps, woven straw sandals over cloth socks, animal-hide wrist guards on BOTH forearms, a plain leather belt with ONE short hunting knife in a worn hide sheath at the right hip and ONE coil of rope at the left hip; empty hands. The faces on all full-body views match the bust exactly. RIGHT-BOTTOM ZONE: a row of 4 small isolated close-up studies: the hawk feather in the short choppy hair; the animal-hide wrist guard; the short hunting knife in its hide sheath; the coil of rope at the left hip. Plain pure white background (#FFFFFF) and flat even lighting, no cast shadows. earth brown, moss green and warm tan palette, natural daylight, readable silhouette from every angle.

LAYOUT CHECK: exactly THREE full-body figures in the top-right zone — front, left profile, back. Not four, no three-quarter view.

OVERRIDE THE STYLE TEXT FOR HER: her clothes are plain, patched village clothes — no antique-gold filigree, no jade, no silk. She is an adult and fully clothed.

Avoid: long hair, bun, academy uniform, jade badge, gold filigree, embroidery, sword, bow, quiver, bare midriff, bare legs, tribal face paint, western ranger, hood, cape, pale skin. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 3. C14 紀蘊之（新圖）

- **用在：** 第 10 場（空手版 EP02C3 之後各集沿用這張臉）
- **上傳：** [陸鳴鸞-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/characters/%E9%99%B8%E9%B3%B4%E9%B8%9E-sheet.png)
- **存成：** `production/series/sheets/characters/C14_紀蘊之-sheet.png`
- **檢查：** 看得出六十多歲，不是白髮少女；竹簡上沒有字；玄黑袍、銀髮挽髻

```text
Reference images:
Image 1: approved character sheet of a DIFFERENT character — use it ONLY as the rendering-style and sheet-layout reference; do not copy the face, hair, costume, colours or weapon.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed.

Single character model sheet on ONE 3:2 landscape canvas. The canvas is divided into three zones by thin hairline rules. LEFT ZONE — a vertical column about 34% of the canvas width: one bust portrait, head and shoulders, front-facing, centred; both shoulders fully visible; the portrait ends in a clean straight horizontal cut just below the chest. The bust shows a stern, dignified East Asian woman elder in her sixties with a lean face, visible age lines around the eyes and mouth, high cheekbones and piercing, sharp dark eyes; silver-white hair combed back tightly into a neat high bun fixed with one plain dark-wood hairpin; the collar of a black formal robe with very dark bronze trim. RIGHT-TOP ZONE: three FULL-BODY views of the SAME character side by side — front view, left side profile, back view — on one shared ground line, identical height and proportions, head to toe with clear margins. The figure is a tall, straight-backed East Asian woman elder in her sixties, the disciplinary elder of a mountain academy, standing still with quiet authority, wearing a long, heavy, black (xuan-black) formal robe with wide sleeves, very dark bronze trim with restrained cloud scrolls, a wide dark sash with an antique bronze and jade academy badge, dark cloth shoes; in her RIGHT hand ONE rolled bundle of plain bamboo slips tied with a dark cord, the slips blank; left hand resting in front of her sash; no weapon. The faces on all full-body views match the bust exactly. RIGHT-BOTTOM ZONE: a row of 4 small isolated close-up studies: the neat silver bun with the plain wooden hairpin seen from behind; the rolled bundle of blank bamboo slips in her hand; her sharp eyes with fine age lines; the dark bronze cloud-scroll trim on the wide sleeve. Plain pure white background (#FFFFFF) and flat even lighting, no cast shadows. xuan black, dark bronze and silver-grey palette, dim cool light, readable silhouette from every angle.

LAYOUT CHECK: exactly THREE full-body figures in the top-right zone — front, left profile, back. Not four, no three-quarter view.

OVERRIDE THE STYLE TEXT FOR HER: she must clearly look over sixty — keep the age lines; do not smooth her into a young woman with white hair.

Avoid: young face, black hair, smile, red costume, weapon, walking stick, crown, phoenix headdress, imperial dress, written characters on the bamboo slips. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 4. EP01X2 異化青牙狼（新圖）

- **用在：** 第 4、6 場關鍵幀，全系列 48 支
- **上傳：** [蕭曜霖-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/characters/images/%E8%95%AD%E6%9B%9C%E9%9C%96-sheet.png)
- **存成：** `production/series/sheets/creatures/EP01X2_異化青牙狼-sheet.png`
- **檢查：** 紅紋位置：左肩到背脊三道、右後腿一道，其他地方沒有；是真狼的身體，不是狼人；沒有血、沒有傷口

```text
Reference images:
Image 1: approved character sheet of a DIFFERENT character — use it ONLY as the rendering-style and sheet-layout reference; do not copy the face, hair, costume, colours or weapon.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed.

Creature / construct model sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. TOP ZONE, about 68% of the canvas height: exactly THREE full-body views of the SAME subject side by side — left side view, front view, back view, all four paws on the ground — on one shared ground line, identical size and proportions, complete with clear margins. The subject is a mutated Qingya wolf of an Eastern fantasy forest: a real, natural four-legged wolf anatomy but about one and a half times normal size, lean and long-legged, thick blue-grey fur slightly ragged along the spine, blood-red eyes, long pale fangs just showing; under the fur, dull dark-red vein-like lines glow faintly in FIXED positions: exactly THREE lines running from the LEFT shoulder up to the spine, and ONE line on the RIGHT hind leg; it looks uneasy and in pain, head low, not a snarling monster. BOTTOM ZONE: a row of 4 small isolated close-up studies: the three dull-red lines on the left shoulder under the fur; the single dull-red line on the right hind leg; the head with blood-red eyes and slightly bared fangs; a front paw with dark claws. Plain pure white background (#FFFFFF) and flat even lighting. blue-grey fur with small accents of dull dark red. No human figures anywhere on the sheet.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: standing on two legs, werewolf, armour, horns, wings, flames, lava cracks, blood, open wounds, drool, saddle, collar, cute dog face, glowing lines anywhere else on the body, clothing. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 5. EP01X1 演武傀儡（新圖）

- **用在：** 第 3 場 5 支關鍵幀
- **上傳：** [蕭曜霖-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/characters/images/%E8%95%AD%E6%9B%9C%E9%9C%96-sheet.png)
- **存成：** `production/series/sheets/creatures/EP01X1_演武傀儡-sheet.png`
- **檢查：** 頭完全沒有五官；關節是淡金紋，不是發光機械；沒有武器

```text
Reference images:
Image 1: approved character sheet of a DIFFERENT character — use it ONLY as the rendering-style and sheet-layout reference; do not copy the face, hair, costume, colours or weapon.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed.

Creature / construct model sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. TOP ZONE, about 68% of the canvas height: exactly THREE full-body views of the SAME subject side by side — front view, left side view, back view, standing neutrally with arms at its sides — on one shared ground line, identical size and proportions, complete with clear margins. The subject is a training puppet of a mountain cultivation academy, half a head taller than an adult man: a human-proportioned construct with a solid pale-grey carved stone torso, sturdy dark hardwood arms and legs, round stone-and-bronze ball joints at shoulders, elbows, hips and knees engraved with thin pale-gold lines, plain wooden mitten-like fists without fingers, and a smooth egg-shaped stone head with NO face at all — no eyes, no mouth, no nose; old scuffs and shallow practice cuts on the wood; it carries no weapon. BOTTOM ZONE: a row of 4 small isolated close-up studies: the smooth faceless stone head; a shoulder joint with thin pale-gold engraved lines; the wooden mitten fist; practice cuts on the hardwood forearm. Plain pure white background (#FFFFFF) and flat even lighting. pale grey stone, dark hardwood and thin pale-gold lines. No human figures anywhere on the sheet.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: face, eyes, helmet, armour plates, clothing, hair, robot, mechanical gears, sci-fi panels, glowing core, weapon, terracotta soldier. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 6. C07B 聞人澈（無藥袋）（改圖）

- **用在：** 第 8 場後半～第 12 場 5 支
- **上傳：** [聞人澈-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/characters/%E8%81%9E%E4%BA%BA%E6%BE%88-sheet.png)
- **存成：** `production/series/sheets/characters/C07B_聞人澈-sheet.png`
- **檢查：** 四個地方的藥袋都拿掉（正、側、背、下排特寫）；臉和衣服跟原圖一樣

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- Remove the brown leather herb pouch from his belt in the front, side and back full-body views, and leave only ONE short, snapped end of thin leather cord hanging where it was attached.
- In the bottom row, replace the close-up of the leather pouch with a close-up of that snapped leather cord end on the belt, with no pouch.
His face, hair, robe, belt, hood, rings, hairpin and short staff stay identical.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: any bag, pouch or satchel anywhere on the sheet, sword, new ornaments. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

# 第二批：古林與河谷

## 7. L05 青嵐古林（日）（新圖）

- **用在：** 第 6 場、片頭
- **上傳：** [陣眼遺跡-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/art/%E9%99%A3%E7%9C%BC%E9%81%BA%E8%B7%A1-sheet.png)
- **存成：** `production/series/sheets/locations/L05_青嵐古林-sheet.png`
- **檢查：** 只有一塊石碑，沒有石庭、石柱、晶石；小路往畫面右邊深入；碑上沒有像字的刻痕

```text
Reference images:
Image 1: approved environment sheet of ANOTHER spot in the SAME forest — match its trees, moss, fog and stone material, but this is a wild forest path: do NOT include its round stone courtyard, its pillars or its crystal.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: deep inside the ancient Qinglan forest — a narrow mossy footpath enters from the left foreground and winds toward the RIGHT, deeper into the forest; colossal ancient trees with huge tangled roots, thick moss over everything, dense fog slicing the light into separate slanting shafts; right of centre, ONE old stone stele, chest-high, tilted and half buried in moss, only a short stretch of its worn, broken carving showing. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the half-buried mossy stele with its broken carving; huge interlocking tree roots covered in moss; a dark wolf-den opening under roots with grass flattened toward the right; a half-buried fragment of an old carved stone slab with a snapped edge; a tall moss-covered rock wall. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: cool, dim daylight filtered through fog, muted deep green and teal.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: round stone courtyard, three pillars, crystal, altar, stairs, buildings, wolves, glowing runes, red light, readable writing. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 8. L05-night 青嵐古林（夜）（改圖）

- **用在：** 第 1 場 3 支
- **上傳：** 先出完並通過的 **L05 青嵐古林（日）**
- **存成：** `production/series/sheets/locations/L05-night_青嵐古林-sheet.png`
- **檢查：** 構圖和日間版一致，只有光線變；霧裡沒有紅光（紅光是片段裡才加）

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- Turn day into deep night: cold blue moonlight cut into slanting shafts by the dense fog, dark blue-teal shadows, the stele faintly edged by moonlight.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: daylight, warm light, lanterns, red light, eyes in the fog, visible moon disc. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 9. EP01L3 青嵐古林入口（靈壓障壁）（新圖）

- **用在：** 第 6 場 4 支
- **上傳：** [陣眼遺跡-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/art/%E9%99%A3%E7%9C%BC%E9%81%BA%E8%B7%A1-sheet.png)
- **存成：** `production/series/sheets/locations/EP01L3_青嵐古林入口-sheet.png`
- **檢查：** 障壁是水波狀的折射，不是發光的牆；林外草坡和林內濃霧分得清楚

```text
Reference images:
Image 1: approved environment sheet of a place deep inside the SAME forest — match its trees, moss and fog, but this is the outer edge of the forest: do NOT include its stone courtyard, pillars or crystal.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the edge of the ancient Qinglan forest in daytime — a gentle grassy slope with a small dirt path in the foreground leading straight to the tree line; between the grass and the trees stands an invisible, transparent barrier across the whole forest edge, visible ONLY as slight water-like ripples and refraction that gently bend the trees and fog behind it; behind it, dense white fog and colossal ancient trees. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the ripple distortion of the air where a branch is bent by refraction; the point where the dirt path meets the barrier; the misty giant trunks behind the barrier; the grass of the slope at the forest edge. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: soft overcast daylight outside, darker foggy green inside the forest.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: glowing wall, energy shield, blue or gold force field, hexagons, glass pane, portal, gate, stone pillars, courtyard, crystal. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 10. EP01L3-open 青嵐古林入口（障壁讓開）（改圖）

- **用在：** 第 6 場 1 支關鍵幀（可最後再出）
- **上傳：** 先出完並通過的 **EP01L3 青嵐古林入口（靈壓障壁）**
- **存成：** `production/series/sheets/locations/EP01L3-open_青嵐古林入口-sheet.png`
- **檢查：** 開口在小路正上方；沒有發光

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- Directly over the dirt path, the ripples of the transparent barrier part to both sides like a curtain of water, leaving ONE clear, undistorted opening about as wide as two people; through it the path continues into the foggy forest. The rest of the barrier still ripples.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: glow, light beams, door frame, archway, portal ring. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 11. EP01L4 古林峽谷三陣點 ①藤蔓封死（新圖）

- **用在：** 第 7 場 5 支（S07-01～05）
- **上傳：** [陣眼遺跡-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/art/%E9%99%A3%E7%9C%BC%E9%81%BA%E8%B7%A1-sheet.png)
- **存成：** `production/series/sheets/locations/EP01L4_古林峽谷三陣點-sheet.png`
- **檢查：** 剛好三個陣點：左前、右後、中後；盡頭被藤蔓完全封住；樹根在右側；沒有紅光

```text
Reference images:
Image 1: approved environment sheet of the stone courtyard that lies BEHIND this canyon — match its stone posts' material and carving style, trees, moss and fog; but this is the canyon in front of it: do NOT show the round courtyard, the altar or the crystal.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: a canyon deep in the ancient Qinglan forest, seen along its floor — tall moss-covered rock walls on both sides; the far end of the canyon is COMPLETELY sealed by a wall of gigantic, thick, living green vines, nothing visible behind it; on the canyon floor in the middle distance stand exactly THREE waist-high carved stone array posts, far apart from each other in a wide triangle: one near at the left, one far at the right, one far at the centre; a thick tangle of old tree roots spills down the RIGHT wall. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: one waist-high array post with worn, broken carving; the wall of gigantic living vines sealing the canyon end; the tangle of thick tree roots at the right wall; the mossy canyon floor of broken stone slabs. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: cold afternoon light from above, thin mist, posts dark and NOT glowing.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: round courtyard, central altar, crystal, a fourth post, posts close together, red light, open gap behind the vines, stairs. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 12. EP01L4-battle 古林峽谷三陣點 ②戰鬥版（改圖）

- **用在：** 第 8 場大部分（ref 片段一律上傳這張，不要傳①）
- **上傳：** 先出完並通過的 **EP01L4 古林峽谷三陣點 ①藤蔓封死**
- **存成：** `production/series/sheets/locations/EP01L4-battle_古林峽谷三陣點-sheet.png`
- **檢查：** 三個陣點位置沒跑掉；藤蔓枯黃、已退開；紅霧很淡，沒有光柱

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- The gigantic vines at the far end are now dead: brown, dry, cracked and pulled aside to both walls, opening a wide gap; through the gap, in mist, a few steps lead down toward a dim round stone courtyard.
- Light: a dark, cold, overcast afternoon, as if the sun were veiled; a very thin, dull-red haze only high above the treetops and low at the far end of the canyon.
The three array posts stay dark, in the same positions; the roots at the right wall stay.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: green vines at the canyon end, light beams, fire, red floodlight over the whole scene, creatures. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 13. EP01L4-pillars 古林峽谷三陣點 ③紅光柱（改圖）

- **用在：** 第 8 場光柱沖天的 5 支
- **上傳：** 先出完並通過的 **EP01L4-battle 古林峽谷三陣點 ②戰鬥版**
- **存成：** `production/series/sheets/locations/EP01L4-pillars_古林峽谷三陣點-sheet.png`
- **檢查：** 剛好三根光柱，都從陣點頂端出來；暗紅，不是橘色火焰

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- From the top of EACH of the three array posts, one vertical dark-crimson beam of light shoots straight up into the sky: exactly THREE beams. Dull-red mist rolls low along the canyon floor, and the rock walls catch faint red reflections.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: a fourth beam, beams from the ground or from the courtyard, orange fire, explosion, purple light. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 14. EP01L1 青嵐河谷（谷口）（新圖）

- **用在：** 第 4 場前半（S04-01～07）
- **上傳：** [天玄院外景-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E5%A4%96%E6%99%AF-sheet.png)
- **存成：** `production/series/sheets/locations/EP01L1_青嵐河谷-sheet.png`
- **檢查：** 上游的霧林在畫面右後方；右側有可以坐人的大岩石；沒有建築

```text
Reference images:
Image 1: approved environment sheet of a DIFFERENT location in the same world — use it ONLY as the rendering-style, material and sheet-layout reference; do not copy its architecture or composition.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the mouth of the Qinglan river valley — a clear, shallow river flows from the misty ancient forest in the RIGHT background toward the LEFT foreground; a bank of silt and round pebbles; gentle shrub-covered slopes and big rocks on both sides; on the RIGHT, close to the bank, one large flat-topped boulder a person could sit on; an open stretch of pebble bank in the centre. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the large flat-topped boulder by the bank; the silt bank where the ripple marks run upstream, against the flow; a patch of withered, blackened plants beside the water; a line of deep beast footprints in the mud; the misty ancient forest at the upstream end. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: cool, overcast morning light, soft mist upstream.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: buildings, bridge, boats, waterfalls, floating mountains, bones, animals, snow, tropical plants. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 15. EP01L1-deep 青嵐河谷（深處）（新圖）

- **用在：** 第 4 場後半（S04-08～18）
- **上傳：** [天玄院外景-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E5%A4%96%E6%99%AF-sheet.png)、先出完並通過的 **EP01L1 青嵐河谷（谷口）**
- **存成：** `production/series/sheets/locations/EP01L1-deep_青嵐河谷-sheet.png`
- **檢查：** 骨堆在右側岩壁邊；左側有高岩；沒有血肉、沒有人骨

```text
Reference images:
Image 1: approved environment sheet used ONLY as the rendering-style and sheet-layout reference; also attach the approved 'valley mouth' sheet as Image 2 and match its river, pebbles, rocks and plants — it is the same valley further upstream.
Image 2: the approved sheet of the same valley at its mouth.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the upper, deeper part of the same river valley — narrower and gloomier; the shallow river at the back, thicker fog and the ancient forest upstream in the far background; at the RIGHT a rock wall with a low heap of old, dry animal bones leaning against it; at the LEFT a tall climbable rock outcrop high enough to stand and shoot from; an open, flat, pebble-and-dirt clearing in the centre; a few scattered broken bones and a patch of blackened, withered plants on the ground. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the heap of dry animal bones against the rock wall; a broken bone whose snapped end is blackened, dry and clean; the blackened, withered plants; the tall rock outcrop on the left. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: cold, flat, overcast morning light, denser fog.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: blood, flesh, carcass, human skulls, animals, buildings, warm sunlight. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 16. L10 古林林外（黃昏）（新圖）

- **用在：** 第 9 場、片尾曲，全系列 41 支
- **上傳：** [陣眼遺跡-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/art/%E9%99%A3%E7%9C%BC%E9%81%BA%E8%B7%A1-sheet.png)
- **存成：** `production/series/sheets/locations/L10_古林林外-sheet.png`
- **檢查：** 倒木在右前、古林在左後；天空乾淨，沒有裂痕（裂痕是片段裡才加）

```text
Reference images:
Image 1: approved environment sheet of a place deep inside the SAME forest — match its trees and fog only; this is the open slope outside the forest: do NOT include its stone courtyard, pillars or crystal.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: outside the edge of the ancient Qinglan forest — a gentle open grassy slope; at the RIGHT foreground, ONE old fallen tree trunk lying across the grass, thick enough to sit on; the foggy ancient forest rises at the LEFT and behind; in the far distance a small path winds away; a wide open sky above. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the weathered fallen trunk with peeling bark; the dark, foggy tree line; the small path through the grass; evening light on the grass. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: low golden-orange sunset light raking across the grass, long shadows, cool fog inside the forest.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: crack in the sky, stone ruins, buildings, campfire, pillars, crystal, visible sun disc in every panel. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 17. L10-night 古林林外（夜）（改圖）

- **用在：** 片尾曲 1 支（可最後再出）
- **上傳：** 先出完並通過的 **L10 古林林外（黃昏）**
- **存成：** `production/series/sheets/locations/L10-night_古林林外-sheet.png`
- **檢查：** 構圖和黃昏版一致

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- Turn sunset into a clear, quiet night: soft blue moonlight on the grass and the fallen trunk, a deep-blue sky with a few faint stars, dark forest edge with pale fog.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: sunset colours, campfire, lantern, crack in the sky, large moon disc. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

# 第三批：天玄院與青嵐城

## 18. L06 新生演武場（新圖）

- **用在：** 第 3 場 9 支，全系列 35 支
- **上傳：** [天玄院外景-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E5%A4%96%E6%99%AF-sheet.png)
- **存成：** `production/series/sheets/locations/L06_新生演武場-sheet.png`
- **檢查：** 六座兵器架分開、種類不同；是方形沙地，不是石板；場上沒有傀儡

```text
Reference images:
Image 1: approved environment sheet of the SAME academy seen from outside — match its roofs, dark timber, stone and bronze details; do not copy its composition.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the freshmen's training ground of the mountain academy — a large, flat, SQUARE field of pale raked sand enclosed by a low carved stone balustrade; along the LEFT side stand exactly SIX separate dark-wood weapon racks in one row, one weapon type per rack: broad sabres, straight swords, long spears, short bows, massive heavy blades, short dark staves; an open centre with plenty of empty sand; behind it, tiled academy halls climbing the mountainside. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the six weapon racks in a row; a rack of plain, narrow, straight-bladed single-edged long sabres in plain black scabbards with grey-cloth grips; the carved stone balustrade at the edge of the sand; footprints and scuffs in the raked sand. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: bright, clear morning sunlight with crisp shadows.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: wooden training dummies, puppets, grass field, arena seating, banners with writing, modern sports ground, stage. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 19. EP01L2 院內測定室（陣紋未亮）（新圖）

- **用在：** 第 5 場，全系列 16 支
- **上傳：** [第七室修習室-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/LF01/art/%E7%AC%AC%E4%B8%83%E5%AE%A4%E4%BF%AE%E7%BF%92%E5%AE%A4-sheet.png)
- **存成：** `production/series/sheets/locations/EP01L2_院內測定室-sheet.png`
- **檢查：** 測定台面剛好三圈，沒有刻度、沒有字；門在左邊，站得下三個人；陣紋是暗的

```text
Reference images:
Image 1: approved environment sheet of another INTERIOR in the same academy — match its dark timber, bronze and rendering style only.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: a small, windowless stone chamber inside the academy — in the centre, a low, round stone platform about four paces wide, its whole top carved with concentric array patterns; in the middle of the platform stands ONE waist-high antique measuring stand of dull dark bronze, whose flat round top is engraved with exactly THREE concentric rings; at the LEFT, an open dark-wood doorway wide enough for three people, with a corridor outside; bronze wall lamps on the stone walls; clear floor space at the right of the platform. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the bronze stand's round top with its three concentric rings; the carved concentric patterns on the edge of the stone platform; the wide doorway with the corridor beyond; a bronze wall lamp on rough stone. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: dim, warm lamplight on cold stone; all carvings dark and NOT glowing.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: windows, furniture, glowing runes, crystal ball, sci-fi console, sundial numerals, compass, throne. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 20. EP01L2-lit 院內測定室（陣紋亮起）（改圖）

- **用在：** 第 5 場 1 支關鍵幀（S05-03）
- **上傳：** 先出完並通過的 **EP01L2 院內測定室（陣紋未亮）**
- **存成：** `production/series/sheets/locations/EP01L2-lit_院內測定室-sheet.png`
- **檢查：** 淡金色，不是藍也不是紅；沒有光柱、沒有浮空符號

```text
Reference images:
Image 1: the approved sheet to edit.

Edit Image 1. Keep the canvas ratio, the panel layout, the camera angle of every panel, all shapes, materials and the rendering style EXACTLY as they are. Change ONLY this:
- All the carved concentric patterns on the stone platform and the three rings on the bronze stand now glow with a soft pale-gold light, which gently lights the walls from below; the lamps look dimmer by comparison.

Apply the change consistently in every panel. Do not redesign, add or move anything else.

Avoid: blue, red or purple light, light beams, floating symbols, sparks, smoke. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 21. L09 天玄院議事廳（新圖）

- **用在：** 第 10 場、片尾曲，全系列 26 支
- **上傳：** [天玄院東廊-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E6%9D%B1%E5%BB%8A-sheet.png)
- **存成：** `production/series/sheets/locations/L09_天玄院議事廳-sheet.png`
- **檢查：** 地圖上沒有字；門在左、長桌在中右；夠昏暗

```text
Reference images:
Image 1: approved environment sheet of a corridor in the SAME academy — match its dark timber, pillars and bronze lantern details; do not copy its composition.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the council hall of the academy at night — a large, dim hall; ONE long, heavy, dark-wood table runs from the centre to the right; on it an unrolled old terrain map of a forest, drawn only with ink mountains, trees and a river, with a few vermilion circles and no writing, and a bronze candlestick with lit candles; tall narrow lattice windows high in the back wall let in cold light; the big double door is at the LEFT; rows of dark pillars vanish into shadow. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the unrolled ink terrain map with vermilion circles; the bronze candlestick with a burning candle; the high windows with cold light; the heavy double door at the left. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: very dim: cold blue light from the high windows, small warm pools of candlelight.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: throne, chairs full of people, writing on the map, scroll calligraphy, plaques with characters, bright cheerful light. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 22. EP01L6 後院廢棄訓練場（夜）（新圖）

- **用在：** 第 11 場，全系列 25 支
- **上傳：** [天玄院外景-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E5%A4%96%E6%99%AF-sheet.png)
- **存成：** `production/series/sheets/locations/EP01L6_後院廢棄訓練場-sheet.png`
- **檢查：** 刀痕看得清楚，而且是舊的；有刀痕的石柱在右前；沒有燈火

```text
Reference images:
Image 1: approved environment sheet of the SAME academy seen from outside — match its roofs and stone; do not copy its composition.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: an abandoned training yard behind the academy at night — knee-high wild grass has taken over; several big round stone columns lie toppled in the grass; in the RIGHT foreground one toppled column shows many old, weathered sabre cuts, crossing at different angles; an old courtyard wall and dark tiled roofs in the far background; some open space among the grass in the centre. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the old sabre cuts on the toppled column, edges worn smooth; wild grass growing over a fallen column; the broken top of another column; the courtyard wall and roofs under moonlight. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: cold, clear moonlight, long soft shadows, faint mist in the grass.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: standing intact temple, statues, graves, fresh cuts, glowing marks, lanterns, daylight, writing on the columns. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 23. L08 藏書閣外廊（夜）（新圖）

- **用在：** 第 12 場、片頭片尾
- **上傳：** [天玄院外景-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E5%A4%96%E6%99%AF-sheet.png)
- **存成：** `production/series/sheets/locations/L08_藏書閣外廊-sheet.png`
- **檢查：** 石階夠寬；柱子是朱漆圓柱；匾額上沒有字

```text
Reference images:
Image 1: approved environment sheet of the SAME academy — match its roofs, timber and bronze details; do not copy its composition.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the outer veranda of the academy library at night — a multi-storey timber pavilion on a high stone terrace; a WIDE flight of stone steps leads up to it, broad enough for people to crouch around a map; along the veranda a single row of thick vermilion-lacquered round columns; a few bronze lanterns hang under the eaves; deep shadow behind the leftmost column. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: a vermilion-lacquered column with a dark hiding place behind it; the wide stone steps with slanting moonlight; a bronze lantern under the eaves; the closed lattice doors of the library. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: clear moonlight falling diagonally across the steps, small warm lantern light under the eaves.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: name plaque with characters, books outside, daylight, snow, red paper lanterns, modern library. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 24. EP01L7 男舍後門（夜）（新圖）

- **用在：** 第 12 場 1 支
- **上傳：** [天玄院東廊-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E6%9D%B1%E5%BB%8A-sheet.png)
- **存成：** `production/series/sheets/locations/EP01L7_男舍後門-sheet.png`
- **檢查：** 窄小單扇門，樸素，沒有金飾；只有月光

```text
Reference images:
Image 1: approved environment sheet of a corridor in the SAME academy — match its timber only; this place is much plainer and has no gold decoration.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the narrow back door of the men's dormitory at night, seen from OUTSIDE — a plain, slightly shabby one-storey timber building with ONE narrow single wooden door standing a hand's width ajar, dark inside; in front of it a stone-slab footpath and a low wall with a few potted herbs. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the narrow wooden door slightly ajar; the stone-slab footpath; the low wall in moonlight. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: only quiet blue moonlight, no lamps.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: grand entrance, double doors, gold decoration, lit windows, lanterns, plaque with characters. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```

## 25. L07 青嵐城主街（清晨）（新圖）

- **用在：** 第 13 場、片頭片尾，全系列 18 支
- **上傳：** [天玄院外景-sheet.png](https://raw.githubusercontent.com/sky03104/jiuyao-tianxu/main/production/EP01/shuohao/art/images/%E5%A4%A9%E7%8E%84%E9%99%A2%E5%A4%96%E6%99%AF-sheet.png)
- **存成：** `production/series/sheets/locations/L07_青嵐城主街-sheet.png`
- **檢查：** 招牌布幌全部空白；天空佔上半部、乾淨沒有裂痕；是平民街道，不是宮殿

```text
Reference images:
Image 1: approved environment sheet of the academy on the mountain above this town — match the rendering style and roof-tile craft; but this is an ordinary people's town, simpler and warmer, with little gold.

Rendering style: match the attached reference images exactly — polished Chinese xianxia MMORPG key-art CG in the look of a premium donghua (Chinese 3D animation) feature: semi-realistic stylized 3D, beautiful idealised young faces with smooth luminous skin, clear bright detailed eyes with strong catchlights, crisp glossy highlights on hair, metal and leather, rich fine costume detailing with antique-gold filigree, soft bloom and clean airy colour. It must NOT look like a real photograph, a real person, a 3D scan or a costume-drama still. Art direction: premium 3D Eastern xuanhuan MMORPG cinematic art — a high-end 3D game character and environment render with the finish of an Eastern fantasy animated feature film. Stylized 3D, NOT a photograph, not live-action, not a period TV drama, not 2D anime, not chibi, not western fantasy. Natural adult proportions, slim and fit young characters, refined East Asian faces with personality in the eyes, no oversized anime eyes, no bodybuilder musculature. Materials: fine fabric, detailed leather, antique bronze, jade and wood with subtle mystical texture. Palette: deep teal, ink black, dark blue, dark brown, warm gold accents, small touches of vermilion. All characters are adults and fully clothed. Cinematic environmental light, depth of field, volumetric light, aerial perspective, a little morning mist, natural shadows; everything exists inside the world, never a studio backdrop.

Environment reference sheet on ONE 3:2 landscape canvas, panels separated by thin hairline rules. MAIN ZONE, top-left, about 72% of the canvas width and 70% of its height: the master establishing view: the main street of Qinglan, a lively town at the foot of the mountain — a long, straight street paved with blue-grey stone slabs; two-storey timber shopfronts on both sides with plain, single-colour cloth awnings and blank cloth shop banners; at the RIGHT foreground a steamed-bun stall with stacked bamboo steamers giving off white steam; the street runs to distant mountains, and a VERY LARGE open sky fills the upper half of the picture. RIGHT COLUMN and BOTTOM ROW: small close-up detail studies of: the bun stall with steaming bamboo steamers; a blank cloth shop banner; the timber shopfronts and tiled eaves; the wide open sky between the roofs, seen from street level. Every detail panel is a close-up crop of the SAME place shown in the master view. Absolutely no people and no animals anywhere on the sheet. Lighting in all panels: fresh, clear early-morning sunlight, light mist at the far end.

Any carving or pattern is made only of flowing cloud scrolls, broken arcs and small dots — nothing that looks like letters, numerals, Chinese characters, five-pointed stars, compasses or yin-yang symbols.

Avoid: crack in the sky, writing on banners or signs, red lanterns with characters, palace, modern objects, floating islands, flying ships. No text, no letters, no labels, no captions, no logos, no watermark, no UI.
```
