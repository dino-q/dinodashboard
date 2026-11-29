# App 圖示紀錄（DinoDashboard）

> 2026-11-29 定案。**通用規則（做法、尺寸、背景、上線檢查）只看唯一正本 `C:\Users\AG_Di\Desktop\automation\Claude_code\side_project\Dino_Brand\docs\App圖示設計規範.md`**；本檔只記 DinoDashboard 自己的母圖、檔名、實際數值與重產指令。

![母圖](app-icon-master.png)

## 1. 設計

- 等角立體的 **D 形控制台**：深藍主體、左邊橘色推桿、右邊大旋鈕；米白底 `#F6EFE4`。
- 母圖：`docs/app-icon-master.png`（1254 × 1254，Codex image_gen 產出，Dino 選定）。所有尺寸都從這張裁，不另畫。
- 左上角在小尺寸看起來像「斜切一刀」，是等角立體的直邊與角度造成，不是被裁到。Dino 2026-11-29 確認維持原圖（圓角改稿 B 款留在 `C:\Users\AG_Di\Desktop\automation\Claude_code\agent_team\workspace\tor_design\dino-dashboard-round-b.png` 備用）。

## 2. 本專案的背景與大小

| 用途 | 背景 | 圖案大小 | 原因 |
|---|---|---|---|
| 手機主畫面 | 米白**滿版** | 最外緣 ≤ 半徑 29% | 手機會裁成圓形，四周要留空 |
| 電腦分頁 | **透明** | 撐滿，四周各留 2% | 分頁不裁切；滿版底會變灰方塊 |

原因與通用規則見正本第 2 節。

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

## 4. 重產分頁透明圖

腳本 `scripts/make_tab_favicon.py`（做法說明在正本第 3 節；2026-11-29 已驗證重跑結果與線上 `tab-v4` 四張逐位元相同）：

```
"C:/Users/AG_Di/Desktop/automation/Playwright/.venv/Scripts/python.exe" scripts/make_tab_favicon.py docs/app-icon-master.png static/favicon dino-dashboard-tab-v5
```

## 5. 本專案改版要動的地方

通用步驟（換新檔名、實機檢查）照正本第 4 節。本專案：

1. 分頁圖：新前綴（如 `dino-dashboard-tab-v5`）重跑上面指令，改 `templates/base.html` 四個 `rel="icon"` 連結。
2. 手機圖：新檔名放 `static/favicon/`，改 `static/manifest.json` 三張、`base.html` 的 `apple-touch-icon` 與 manifest 連結 `?v=` 加一。
3. push 到 main，Render 自動部署；`curl -sL https://dinodashboard.onrender.com/` 確認網頁裡的圖示連結已是新檔名。
