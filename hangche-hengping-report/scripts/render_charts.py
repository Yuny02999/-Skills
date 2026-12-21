#!/usr/bin/env python3
"""渲染【行车横评】报告的三张配图。

用法：
    python3 render_charts.py --data report_data.json --outdir ./charts
    python3 render_charts.py --data report_data.json --outdir ./charts --only kpi,objective

输入：report_data.json（结构见 references/data-mapping.md）
输出（均 2x 高清 PNG）：
    03_城区与高快NOA_MPCI_MPI对比.png   ← data.kpi_dashboard   （3200 px 宽）
    01_用户画像_特斯拉_vs_蓝山C01T.png   ← data.persona_cards   （3200 px 宽）
    02_客观评价_接管指标对比.png         ← data.objective_eval  （1808 px 宽）

依赖：playwright（python）+ Chromium。脚本会自动寻找本机 Chromium：
环境变量 REPORT_CHROMIUM → /usr/local/bin/chromium → PATH 中的 chromium/chromium-browser/google-chrome
→ Playwright 自带浏览器。
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = SKILL_DIR / "assets" / "templates"

TARGETS = {
    "kpi": {
        "key": "kpi_dashboard",
        "template": "kpi_dashboard.html",
        "filename": "03_城区与高快NOA_MPCI_MPI对比.png",
        "width": 1600,
    },
    "persona": {
        "key": "persona_cards",
        "template": "persona_cards.html",
        "filename": "01_用户画像_特斯拉_vs_蓝山C01T.png",
        "width": 1600,
    },
    "objective": {
        "key": "objective_eval",
        "template": "objective_eval.html",
        "filename": "02_客观评价_接管指标对比.png",
        "width": 904,
    },
}


def find_chromium():
    env = os.environ.get("REPORT_CHROMIUM")
    if env and Path(env).exists():
        return env
    for cand in ("/usr/local/bin/chromium", "/usr/bin/chromium", "/usr/bin/chromium-browser",
                 "/usr/bin/google-chrome", "/usr/bin/google-chrome-stable"):
        if Path(cand).exists():
            return cand
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        p = shutil.which(name)
        if p:
            return p
    return None  # 交给 playwright 的默认浏览器


def render_one(page, data, target, outdir, tmpdir):
    html = (TEMPLATE_DIR / target["template"]).read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("/*__DATA__*/null", payload)
    tmp_html = Path(tmpdir) / (target["template"])
    tmp_html.write_text(html, encoding="utf-8")

    page.set_viewport_size({"width": target["width"], "height": 360})
    page.goto(tmp_html.as_uri(), wait_until="load")
    page.wait_for_timeout(120)
    out = Path(outdir) / target["filename"]
    page.screenshot(path=str(out), full_page=True)
    return out


def main():
    ap = argparse.ArgumentParser(description="渲染行车横评报告的三张配图")
    ap.add_argument("--data", required=True, help="report_data.json 路径")
    ap.add_argument("--outdir", required=True, help="输出图片目录（不存在会自动创建）")
    ap.add_argument("--only", default="", help="只渲染指定图：kpi,persona,objective，逗号分隔；默认全部")
    args = ap.parse_args()

    data_path = Path(args.data).expanduser().resolve()
    if not data_path.exists():
        sys.exit(f"[错误] 找不到数据文件：{data_path}")
    data = json.loads(data_path.read_text(encoding="utf-8"))
    outdir = Path(args.outdir).expanduser().resolve()
    outdir.mkdir(parents=True, exist_ok=True)

    keys = [k.strip() for k in args.only.split(",") if k.strip()] or list(TARGETS.keys())
    unknown = [k for k in keys if k not in TARGETS]
    if unknown:
        sys.exit(f"[错误] --only 只支持 {list(TARGETS)}，收到：{unknown}")

    try:
        from playwright.sync_api import sync_playwright
    except Exception as exc:  # pragma: no cover
        sys.exit(f"[错误] 需要 python playwright：{exc}\n请先执行：pip install playwright")

    exe = find_chromium()
    with tempfile.TemporaryDirectory(prefix="hpcharts_") as tmpdir:
        with sync_playwright() as p:
            launch_kwargs = {"args": ["--no-sandbox", "--disable-dev-shm-usage", "--font-render-hinting=none"]}
            if exe:
                launch_kwargs["executable_path"] = exe
            browser = p.chromium.launch(**launch_kwargs)
            ctx = browser.new_context(device_scale_factor=2)
            page = ctx.new_page()
            for k in keys:
                t = TARGETS[k]
                if t["key"] not in data:
                    print(f"[跳过] {k}: report_data.json 缺少 '{t['key']}'")
                    continue
                out = render_one(page, data[t["key"]], t, outdir, tmpdir)
                from PIL import Image
                with Image.open(out) as im:
                    print(f"[完成] {k}: {out}  ({im.size[0]}x{im.size[1]})")
            browser.close()


if __name__ == "__main__":
    main()
