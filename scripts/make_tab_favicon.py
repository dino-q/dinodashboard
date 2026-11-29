"""把「純色滿版底」的 App 圖示母圖，做成瀏覽器分頁用的透明底小圖示。

為什麼需要：手機用的圖示是米白滿版底、圖案只占中間（留空白給手機裁圓形）。
直接拿來當分頁圖示，深色分頁會出現米白／灰方塊、圖案又太小。

做法（2026-11-29 DinoDashboard 定案）：
1. 以左上角像素當底色，每個像素跟底色的差距（RGB 最大差）換算透明度：
   差距 ≤ BG_CUT 全透明（底色與淡陰影一起去掉），≥ BG_CUT + FEATHER 全不透明，中間漸變。
2. 半透明的邊緣像素「反混色」：把混進去的底色扣掉，邊緣才不會留一圈米白毛邊。
3. 以不透明度 > 0.5 的範圍取外框，正方形裁切、四周各留 MARGIN，縮成各尺寸。

用法（需要 Playwright，沿用共用安裝）：
  "C:/Users/AG_Di/Desktop/automation/Playwright/.venv/Scripts/python.exe" scripts/make_tab_favicon.py <母圖.png> <輸出資料夾> <檔名前綴>
  例：... scripts/make_tab_favicon.py docs/app-icon-master.png static/favicon dino-dashboard-tab-v5
  會產生 <前綴>-16.png、-32.png、-48.png、-96.png。改版時前綴要換新版本號，HTML 連結一起改。
"""
import base64
import pathlib
import sys

from playwright.sync_api import sync_playwright

SIZES = [16, 32, 48, 96]
BG_CUT = 45      # 與底色差距 ≤ 這個值視為底色／陰影 → 透明
FEATHER = 110    # 從半透明到全不透明的過渡寬度
MARGIN = 0.02    # 裁切時四周各留的空白（占邊長比例）

JS = r"""
async ({u, sizes, cut, feather, margin}) => {
  const img = new Image(); img.src = u; await img.decode();
  const W = img.width, H = img.height;
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const x = c.getContext('2d'); x.drawImage(img, 0, 0);
  const d = x.getImageData(0, 0, W, H); const p = d.data;
  const bg = [p[0], p[1], p[2]];
  let minx = W, miny = H, maxx = 0, maxy = 0;
  for (let i = 0; i < W * H; i++) {
    const k = i * 4;
    const diff = Math.max(Math.abs(p[k] - bg[0]), Math.abs(p[k+1] - bg[1]), Math.abs(p[k+2] - bg[2]));
    const a = Math.min(1, Math.max(0, (diff - cut) / feather));
    if (a > 0) for (let j = 0; j < 3; j++) p[k+j] = Math.min(255, Math.max(0, (p[k+j] - (1 - a) * bg[j]) / a));
    p[k+3] = Math.round(a * 255);
    if (a > 0.5) { const px = i % W, py = (i / W) | 0;
      if (px < minx) minx = px; if (px > maxx) maxx = px; if (py < miny) miny = py; if (py > maxy) maxy = py; }
  }
  x.putImageData(d, 0, 0);
  const side = Math.max(maxx - minx, maxy - miny) * (1 + 2 * margin);
  const cx = (minx + maxx) / 2, cy = (miny + maxy) / 2;
  const out = {};
  for (const n of sizes) {
    const o = document.createElement('canvas'); o.width = n; o.height = n;
    const ox = o.getContext('2d'); ox.imageSmoothingQuality = 'high';
    ox.drawImage(c, cx - side / 2, cy - side / 2, side, side, 0, 0, n, n);
    out[n] = o.toDataURL('image/png');
  }
  return {out, bg};
}
"""


def make_tab_favicons(src, out_dir, prefix, sizes=SIZES):
    """回傳寫出的檔案路徑清單。"""
    src = pathlib.Path(src)
    out_dir = pathlib.Path(out_dir)
    u = "data:image/png;base64," + base64.b64encode(src.read_bytes()).decode()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        r = page.evaluate(JS, {"u": u, "sizes": sizes, "cut": BG_CUT, "feather": FEATHER, "margin": MARGIN})
        browser.close()
    written = []
    for n, data in r["out"].items():
        path = out_dir / f"{prefix}-{n}.png"
        path.write_bytes(base64.b64decode(data.split(",")[1]))
        written.append(path)
    print(f"底色 RGB {r['bg']}")
    return written


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)
    for f in make_tab_favicons(*sys.argv[1:]):
        print(f)
