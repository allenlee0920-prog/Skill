---
name: mg-motion-film
description: 用程式碼製作 10 秒 MG 動態設計短片（SVG/Canvas/WebGL/Three.js + 合成配樂，逐格渲染成 MP4），含 15 種風格提示詞（扁平、線條、等軸、3D、逐帧手绘、拼貼、液態、形變、包豪斯、Synthwave、玻璃、綜藝花字、貼紙人、像素、HUD）、AI 評審流程。用於「做 MG 動畫、動態設計短片、某風格的 10 秒片、寫新風格提示詞、評審動畫」。
---

# MG 動態設計短片（10 秒，純程式碼）

授權：MIT，見 LICENSE。配樂工具與樂器取樣已收錄於 `lib/audio/`（取樣為 CC0 VCSL，用法見 `lib/audio/README.md`，依賴見 `requirements.txt`）。

## 流程
1. **選風格**：看下表，讀 `references/prompts/<檔名>.md`。若是新風格，依 `references/template.md` 寫 Style / Output / Technical route / Creative seed / Signature features。
2. **確認需求**：先讀 `references/shorts-growth.md`。若目標是發佈到短影音平台，預設直式 1080×1920、15–30 秒、第 0 秒就有鉤子文字、燒入字幕（`lib/web/captions.js`）。尺寸（橫 1920×1080 或直 1080×1920）、品牌名與文案（一律虛構）、配色。其餘用該提示詞預設值。
3. **製作**：把提示詞「```text」區塊整段當作任務指令執行（導演、動畫、工程、音效一人完成）。要點：
   - 每一格都是時間 `t` 的純函式：頁面提供 `window.renderAt(t)`，種子隨機，不用即時時鐘。
   - 渲染：`node harness/render.mjs <demo目錄>`（需 Node、`puppeteer-core`、Chrome（`MG_CHROME` 指定路徑）、ffmpeg）；`--stills 0.5,2,4.25` 先出關鍵靜幀檢查。
   - 配樂：`sys.path.insert(0,'lib/audio'); import mgaudio as mg`，挑 `recipes` 配方、傳入 `drop`/`outro`/`bpm`，用 `m.sfx(...)` 加音效，`m.export()` 輸出；與畫面共用同一份 cue sheet；母帶 −14 LUFS、true peak ≤ −1 dBTP。
   - 素材僅限 CC0 / OFL / 公有領域，來源記在 CREDITS.md。
4. **規格檢查**：發佈用片先跑 `node tools/shorts-check.mjs video.mp4`（9:16、長度、響度、開頭黑幀／靜止）。其餘：剛好 10.000 s（短影音版依所選長度）、解析度與 fps、有音訊、響度、無黑幀、無 fallback 字體/豆腐字、無邊緣裁切。
5. **AI 評審**（可選，建議）：另開子代理或新會話，用 `references/rubric.md` 第一步評審，再用第二步回頭修改一輪。
6. **交付**：`video.mp4` + 簡短報告（概念兩句、節拍表、各特徵如何實現、技術路線、檢查數字、最弱三點），發佈用片另附 3 組標題、5 個標籤、封面幀時間點。

## 15 種風格
| 檔名 | 風格 | 原片 | fps |
|---|---|---|---|
| 01-flat-vector | 扁平矢量 | popwise「One Dot」 | 30 |
| 02-line-art | 線條動畫 | ATELIER LINEA | 30 |
| 03-isometric | 等軸 2.5D | ISOPOLIS | 30 |
| 04-3d-render | 3D 渲染（Blender） | soft. | 24 |
| 05-cel-boil | 逐帧手绘／線條沸騰 | HAND MADE | 24 |
| 06-collage | 拼貼剪貼 | NOGGIN | 30 |
| 07-liquid | 液態流動 | drop. | 30 |
| 08-morph | 形變 | One Shape, Every Story | 30 |
| 09-bauhaus | 幾何構成／包豪斯 | KONSTRUKTION | 30 |
| 10-synthwave | 80s Synthwave／Y2K | NEON DRIVE | 30 |
| 12-aurora-glass | 彌散漸變／玻璃擬態 | Aurora | 30 |
| 18-hanazi | 綜藝花字（直式 1080×1920） | 喵呜日记 | 30 |
| 19-paperclip | 粗描邊貼紙人科普 | 一部手機裡的元素 | 30 |
| 20-pixel | 像素 8-bit | PIXEL QUEST | 30 |
| 22-hud | 賽博朋克 HUD／FUI | KESTREL-9 | 30 |

## 直式短影音範例
`demos/ep1-compound-vertical/`（扁平矢量，財經）與 `demos/ep3-seasons-vertical/`（HUD，科普）：25 s、1080×1920、第 0 幀鉤子、燒入字幕、結尾溶接回開頭可循環。做新集數時複製此資料夾改場景，節拍見 `projects/shorts-series-1/PLAN.md`。

## 原則
- 不可刪 Signature features 段，它是風格被一眼認出的依據。
- 先看關鍵靜幀再做動態；視覺重音要對齊音訊起音。
- 模板感、通用感 = 失敗；發佈用片必須有主題（回答一個問題或講一個冷知識），不是純風格展示；開頭 0.5 秒內要有鉤子（第 0 幀就出現文字或強畫面，不漸入、不先放片名），75% 左右有明確高潮，結尾畫面停留約 1 秒並保持微動。
