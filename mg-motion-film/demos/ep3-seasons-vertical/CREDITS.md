# EP3 素材來源
- 海岸線 `data/coast.json`：沿用 `demos/earth-seasons-hud`（公有領域地理資料）。
- 字體：WenQuanYi Zen Hei（GPL+字型例外）、JetBrains Mono（OFL）。
- 配樂與音效：`lib/audio` 合成，取樣為 CC0 VCSL。
- 渲染：`node render.mjs frames 4 && python3 audio.py && node render.mjs mp4`；檢查：`node ../../tools/shorts-check.mjs out/video.mp4`。
