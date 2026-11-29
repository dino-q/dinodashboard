# App 圖示規範（DinoDashboard）

> 2026-11-29 定案。通用做法與英文 App 範例見 `C:\Users\AG_Di\Desktop\automation\Antigravity\Dino_dailyEnglish\docs\APP_ICON.md`；本檔只記 DinoDashboard 的實際尺寸、背景設定與重產步驟。

![母圖](app-icon-master.png)

## 1. 設計

- 等角立體的 **D 形控制台**：深藍主體、左邊橘色推桿、右邊大旋鈕；米白底 `#F6EFE4`。
- 母圖：`docs/app-icon-master.png`（1254 × 1254，Codex image_gen 產出，Dino 選定）。所有尺寸都從這張裁，不另畫。
- 左上角在小尺寸看起來像「斜切一刀」，是等角立體的直邊與角度造成，不是被裁到。Dino 2026-11-29 確認維持原圖（圓角改稿 B 款留在 `C:\Users\AG_Di\Desktop\automation\Claude_code\agent_team\workspace\tor_design\dino-dashboard-round-b.png` 備用）。

## 2. 兩種圖示、兩種背景（重點）

| 用途 | 背景 | 圖案大小 | 原因 |
|---|---|---|---|
| 手機主畫面 | 米白**滿版** | 最外緣 ≤ 半徑 29% | 手機會裁成圓形，四周要留空 |
| 電腦分頁 | **透明** | 撐滿，四周各留 2% | 分頁不裁切；滿版底會變灰方塊 |

- **分頁不可以用手機那張圖**：米白底在深色分頁上是一個灰方塊，圖案又只占中間一小塊，看起來太小（2026-11-29 Dino 回報）。
- `<link rel="icon">` **只掛分頁用的透明圖**，不要掛 192／512 手機圖；Chrome 會挑大張的縮小來用。

## 3. 檔案與尺寸（`static/favicon/`）

| 檔案 | 尺寸 | 背景 | 用在哪 |
|---|---|---|---|
| `dino-dashboard-tab-v4-16.png` | 16 | 透明 | 分頁（`base.html` `rel="icon"`） |
| `dino-dashboard-tab-v4-32.png` | 32 | 透明 | 分頁 |
| `dino-dashboard-tab-v4-48.png` | 48 | 透明 | 分頁 |
| `dino-dashboard-tab-v4-96.png` | 96 | 透明 | 分頁（高解析螢幕） |
| `apple-touch-icon-v3.png` | 180 | 米白滿版 | iPhone 加到主畫面 |
| `dino-dashboard-v3-192.png` | 192 | 米白滿版 | Android 安裝（manifest，`any`） |
| `dino-dashboard-v3-512.png` | 512 | 米白滿版 | Android 安裝（manifest，`any`） |
| `dino-dashboard-v3-maskable-512.png` | 512 | 米白滿版 | Android 裁圓形（manifest，`maskable`） |

- 設定位置：`templates/base.html`（分頁圖示、apple-touch-icon、manifest 連結 `?v=3`）、`static/manifest.json`（手機三張）。
- 沒在用的舊檔：`dino-dashboard-32/48/192/512.png`、`dino-dashboard-maskable-512.png`、`apple-touch-icon.png`、`dino-*.svg`（保留不刪，網頁已不引用）。

## 4. 分頁透明圖怎麼做（去背）

腳本：`scripts/make_tab_favicon.py`（2026-11-29 已驗證：重跑結果與線上 `tab-v4` 四張逐位元相同）。

1. 以母圖左上角像素當底色。
2. 每個像素跟底色的差距（RGB 三色裡差最多的那個）：
   - ≤ 45 → 全透明（底色和淡淡的陰影一起去掉）
   - ≥ 155 → 全不透明
   - 中間漸變（過渡寬度 110）
3. 半透明的邊緣像素把混進去的米白扣掉（反混色），邊緣才不會留一圈白毛邊。
4. 以不透明度 > 0.5 的範圍取外框，正方形裁切、四周各留 2%，縮成 16／32／48／96。

```
"C:/Users/AG_Di/Desktop/automation/Playwright/.venv/Scripts/python.exe" scripts/make_tab_favicon.py docs/app-icon-master.png static/favicon dino-dashboard-tab-v5
```

## 5. 改版步驟

1. 換母圖或調參數後，**檔名換新版本號**（`-v5-`），`base.html` 連結一起改；手機用圖改版時 `manifest.json` 檔名與 `base.html` 的 `?v=` 也加一。同檔名改圖，手機和瀏覽器會一直用舊圖。
2. 上線前模擬深色、淺色分頁看一次（2026-11-29 用的比對圖：`C:\Users\AG_Di\AppData\Local\Temp\dde_icon_gen\tab_board.png`，暫存資料夾，可能被清掉）。
3. push 到 main，Render 自動部署；用 `curl -sL https://dinodashboard.onrender.com/` 確認網頁裡的圖示連結已是新檔名。
4. 請 Dino 在分頁按 `Ctrl + Shift + R`；手機要刪掉舊捷徑再重新加到主畫面。
