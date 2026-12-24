# -*- coding: utf-8 -*-
"""一键出图：起本地服务 → playwright-cli 逐个截 #t01..#t20 → 拼总览 → 校验尺寸

用法（在 templates_final 目录）:
    python shot.py                     # 全部 20 款 → final_png/ + 最终20款总览.png
    python shot.py --ids T02           # 只截某几款（如换封面）
    python shot.py --html posts/P03_打破认知盲区/build.html --outdir posts/P03_打破认知盲区
    python shot.py --thumbs 240        # 额外出 240px 缩略图到 final_png/_thumbs（封面可读性自检）

前提：已 `python build.py`（生成 preview.html 或指定的 --html）；playwright-cli 可用。
"""
import os, sys, socket, subprocess, time, argparse, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                     # xiaohongshu/
sys.path.insert(0, HERE)
from build import STYLES                          # noqa: E402

NAMES = {s[0]: f"{s[0]}_{s[1]}.png" for s in STYLES}
ORDER = [s[0] for s in STYLES]


def pw_exe():
    for c in (shutil.which("playwright-cli"), shutil.which("playwright-cli.cmd"), "playwright-cli"):
        if c and (os.path.isabs(c) or shutil.which(c)):
            return c
    for base in (os.path.expanduser("~/.workbuddy/binaries/node/versions"),):
        if os.path.isdir(base):
            for v in sorted(os.listdir(base), reverse=True):
                c = os.path.join(base, v, "playwright-cli.cmd")
                if os.path.exists(c): return c
    raise SystemExit("找不到 playwright-cli，请确认它在 PATH 中")


def free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def wait_port(port, timeout=8):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            s = socket.create_connection(("127.0.0.1", port), 0.4); s.close(); return True
        except OSError:
            time.sleep(0.2)
    return False


def make_overview(outdir, dst):
    cw, ch, cap, gap, pad, cols = 432, 576, 48, 20, 26, 5
    rows = (len(STYLES) + cols - 1) // cols
    W = cw * cols + gap * (cols - 1) + pad * 2
    H = rows * (ch + cap) + gap * (rows - 1) + pad * 2
    sheet = Image.new("RGB", (W, H), (244, 240, 233))
    from PIL import ImageDraw, ImageFont
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype("C:/Windows/Fonts/msyhbd.ttc", 24)
    for i, (tid, nm, _, _) in enumerate(STYLES):
        p = os.path.join(outdir, NAMES[tid])
        if not os.path.exists(p):
            print("! 总览缺图:", NAMES[tid]); continue
        r, c = divmod(i, cols)
        x = pad + c * (cw + gap); y = pad + r * (ch + cap + gap)
        im = Image.open(p).convert("RGB").resize((cw, ch), Image.LANCZOS)
        sheet.paste(im, (x, y))
        d.text((x + cw / 2, y + ch + 11), f"{tid}  {nm}", font=f, fill=(38, 31, 22), anchor="ma")
    sheet.save(dst)
    print("overview ->", dst, sheet.size)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="", help="如 T02 或 T02,T07；留空=全部 10 款")
    ap.add_argument("--html", default="templates_final/preview.html", help="相对 xiaohongshu/ 的页面路径")
    ap.add_argument("--outdir", default=os.path.join(HERE, "final_png"))
    ap.add_argument("--overview", default=os.path.join(HERE, "最终20款总览.png"), help="总览输出（空串=不拼）")
    ap.add_argument("--port", type=int, default=0)
    ap.add_argument("--thumbs", type=int, default=0, help="额外生成 N px 宽缩略图（自检封面可读性）")
    a = ap.parse_args()

    ids = [x.strip().upper() for x in a.ids.split(",") if x.strip()] or ORDER
    bad = [i for i in ids if i not in NAMES]
    if bad:
        raise SystemExit("未知模板: " + ",".join(bad))
    os.makedirs(a.outdir, exist_ok=True)

    port = a.port or free_port()
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                           cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sess = "shot"
    ok = True
    try:
        if not wait_port(port):
            raise SystemExit("本地服务启动失败")
        from urllib.parse import quote
        url = f"http://127.0.0.1:{port}/{quote(a.html.replace(os.sep, '/'), safe='/')}"
        exe = pw_exe()
        pw = lambda *args: subprocess.run([exe, f"-s={sess}", *args], capture_output=True, text=True)
        pw("open", url)
        pw("resize", "1100", "1500")
        time.sleep(1.2)
        for tid in ids:
            p = os.path.join(os.path.abspath(a.outdir), NAMES[tid])
            r = pw("screenshot", f"#{tid.lower()}", "--filename", p)
            if r.returncode != 0 or not os.path.exists(p):
                print("FAIL", tid, (r.stderr or r.stdout or "").strip()[:200]); ok = False; continue
            w, h = Image.open(p).size
            flag = "ok" if (w, h) == (1080, 1440) else f"SIZE! {w}x{h}"
            if flag != "ok": ok = False
            print(f"{tid} {NAMES[tid]}  {w}x{h}  {flag}")
        pw("close")
    finally:
        srv.terminate()
        try: srv.wait(timeout=3)
        except Exception: srv.kill()

    if a.overview:
        if all(os.path.exists(os.path.join(a.outdir, NAMES[t])) for t in ORDER):
            make_overview(a.outdir, a.overview)
        else:
            print("! 10 款未齐，跳过总览")
    if a.thumbs:
        td = os.path.join(a.outdir, "_thumbs"); os.makedirs(td, exist_ok=True)
        for tid in ids:
            src = os.path.join(a.outdir, NAMES[tid])
            if os.path.exists(src):
                im = Image.open(src).convert("RGB")
                w = a.thumbs; h = round(im.height * w / im.width)
                im.resize((w, h), Image.LANCZOS).save(os.path.join(td, f"{tid}_{w}px.png"))
        print("thumbs ->", td)
    print("DONE" if ok else "DONE WITH ERRORS")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
