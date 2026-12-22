# -*- coding: utf-8 -*-
"""不规则图形（撕纸/拼贴/blobby）二分版式 3 款"""
import os, random
HERE = os.path.dirname(os.path.abspath(__file__))

SEG = [
 ("请基于你对我的了解，结合维果茨基的", 0), ("「最近发展区」", 1),
 ("理论，每天为我写一篇", 0), ("拓展我认知边界", 1),
 ("的文章。主动探索那些我尚未掌握、但经过适当引导和独立思考就能理解的知识，", 0),
 ("动态调整学习难度", 1),
 ("，通过案例、反问和跨学科联想，引导我深入思考，真正理解和内化知识，不断拓展我的认知边界。请为文章中的关键知识和观点附上", 0),
 ("真实、可核实的参考来源及链接", 1),
 ("。并参考以往的学习记录，", 0), ("避免重复", 1),
 ("推荐已经分享过的内容。最后，提出三个具体、可回答且非开放性的问题，检验我是否真正理解了所学知识的核心原理。", 0),
]
def prompt():
    return "".join(f'<span class="hl">{t}</span>' if h else t for t, h in SEG)

ROWS = [
 ("01", "主动出题", "不问「答案」，让 AI 替你找<b>不知道自己不知道</b>的"),
 ("02", "卡住难度", "落在最近发展区：<b>点拨一下就能懂</b>，太浅太深都不要"),
 ("03", "懂你", "读你的记忆与近况，从你<b>聊过的事往外延伸</b>"),
 ("04", "逼你思考", "案例、反问、跨学科联想，<b>不直接给结论</b>"),
 ("05", "可查可验", "附真实来源、篇末 3 题自测、避开讲过的内容"),
]
MINI = [("01","主动出题","找盲区"),("02","卡住难度","最近发展区"),("03","读懂你","记忆与近况"),("04","逼思考","不给结论"),("05","可查可验","来源+自测")]
STATS = [("20","天","作者连续使用"),("20","篇","每天定时推送一篇"),("3","题","篇末检验是否真懂"),("100","%","附可核实参考文献")]

FONTS = """
@font-face{font-family:'NSerif';src:url('fonts/Serif700.woff2') format('woff2');font-weight:700}
@font-face{font-family:'NSerif';src:url('fonts/Serif500.woff2') format('woff2');font-weight:500}
@font-face{font-family:'NSerif';src:url('fonts/Serif400.woff2') format('woff2');font-weight:400}
@font-face{font-family:'NSans';src:url('fonts/Sans400.woff2') format('woff2');font-weight:400}
@font-face{font-family:'NSans';src:url('fonts/Sans500.woff2') format('woff2');font-weight:500}
@font-face{font-family:'NSans';src:url('fonts/Sans700.woff2') format('woff2');font-weight:700}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px}
.pg{width:1080px;height:1440px;position:relative;overflow:hidden;font-family:'NSans','Microsoft YaHei',sans-serif;-webkit-font-smoothing:antialiased}
.grain{position:absolute;inset:0;pointer-events:none;opacity:.6;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='240' height='240' filter='url(%23n)' opacity='0.24'/></svg>")}
.kick{font-family:'NSans';font-weight:500;font-size:22px;letter-spacing:.24em}
.by{font-family:'NSans';font-weight:500;font-size:22px;letter-spacing:.08em}
"""

def rows_simple():
    return "".join(f'<div class="row"><span class="no">{n}</span><span class="label">{l}</span><span class="desc">{d}</span></div>' for n,l,d in ROWS)
def stats_simple():
    return "".join(f'<div class="st"><div class="num">{n}<small>{u}</small></div><div class="cap">{c}</div></div>' for n,u,c in STATS)
def rows_mini():
    return "".join(f'<div class="mrow"><span class="mno">{n}</span><span class="mlb">{l}</span><span class="mds">{d}</span></div>' for n,l,d in MINI)

SHEETS = []

# ---------- 21 拼贴便签（参考图同款：鼠尾草绿圆角卡 + 明黄团块 + 手绘箭头） ----------
SHEETS.append(("拼贴便签", """
#b21{background:#F4F0E6;color:#26311F}
#b21 .card{position:absolute;left:46px;top:58px;width:716px;height:906px;background:#D9E0D3;border-radius:64px;transform:rotate(-1.3deg);box-shadow:0 26px 50px rgba(70,70,50,.20);padding:54px 50px}
#b21 .card .kick{color:#55684F}
#b21 h1{font-family:'NSerif';font-weight:700;font-size:54px;line-height:1.32;margin-top:22px;color:#243020}
#b21 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.78;color:#2C3726;text-align:justify}
#b21 .hl{font-weight:700;color:#8C451B;background:linear-gradient(180deg,rgba(0,0,0,0) 60%,rgba(255,226,150,.85) 60%);padding:0 2px}
#b21 .blob{position:absolute;left:524px;top:798px;width:540px;height:570px;background:#F4C55E;border-radius:58% 42% 46% 54% / 52% 46% 54% 48%;transform:rotate(2.6deg);box-shadow:0 26px 46px rgba(110,80,20,.22);padding:104px 62px 60px;color:#3E2F10}
#b21 .blob h2{font-family:'NSerif';font-weight:700;font-size:26px;letter-spacing:.04em;color:#3E2F10;text-align:center}
#b21 .mrow{display:flex;align-items:baseline;padding:9px 0 7px;border-bottom:1px dashed rgba(62,47,16,.22)}
#b21 .mrow:last-child{border-bottom:none}
#b21 .mno{width:40px;font-family:'NSerif';font-weight:700;font-size:19px;color:#9A5A1C}
#b21 .mlb{width:116px;font-family:'NSerif';font-weight:700;font-size:24px;color:#3A2B0E}
#b21 .mds{font-size:19px;color:rgba(58,43,14,.72)}
#b21 .stats{position:absolute;left:64px;top:1030px;width:436px;display:grid;grid-template-columns:1fr 1fr;gap:20px 26px}
#b21 .num{font-family:'NSerif';font-weight:700;font-size:34px;color:#B4501F}
#b21 .num small{font-size:18px;margin-left:2px}
#b21 .cap{font-size:18px;color:#8B7F6A;margin-top:2px}
#b21 .foot{position:absolute;left:66px;bottom:52px;font-size:19px;letter-spacing:.12em;color:#9C917C}
#b21 .arrow{position:absolute;inset:0;pointer-events:none}
""", f"""
<section class="pg" id="b21"><div class="grain"></div>
<div class="card"><span class="kick">PROMPT STUDY&nbsp;03</span>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="q">{prompt()}</div></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none"><path d="M690 700 C 772 712, 806 752, 792 822" stroke="#5B4A2E" stroke-width="3.6" stroke-linecap="round"/><path d="M772 808 L 792 830 L 812 806" stroke="#5B4A2E" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="blob"><h2>它其实在替你干 5 件事</h2>{rows_mini()}</div>
<div class="stats">{stats_simple()}</div>
<div class="foot">职场提示词专家 · PROMPT STUDY 03</div>
</section>"""))

# ---------- 22 撕纸上下二分 ----------
rnd = random.Random(7)
pts_top = []
N = 22
for i in range(N + 1):
    x = 1080 * i / N
    y = 800 + (rnd.randint(-26, 26) if 0 < i < N else 0)
    pts_top.append(f"{x:.0f}px {y:.0f}px")
tear_top = "polygon(0 0, 1080px 0, " + ", ".join(f"{1080 - 1080*i/N:.0f}px {800 + (rnd.randint(-22,22) if 0<i<N else 0):.0f}px" for i in range(N + 1)) + ")"
SHEETS.append(("撕纸二分", f"""
#b22{{background:#DFF0EA;color:#1E2B26}}
#b22 .top{{position:absolute;left:0;top:0;width:1080px;height:1440px;background:#FBF7EC;clip-path:{tear_top};padding:56px 64px 0}}
#b22 .top .kick{{color:#8B7A66}}
#b22 .top .by{{float:right;color:#8B7A66}}
#b22 h1{{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.3;margin-top:26px;color:#221C14}}
#b22 .q{{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.76;color:#2E271E;text-align:justify}}
#b22 .hl{{font-weight:700;color:#C2451B;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.22) 62%)}}
#b22 .bot{{position:absolute;left:0;top:0;width:1080px;height:1440px;display:flex;flex-direction:column;justify-content:flex-end;padding:0 64px 44px}}
#b22 .bh{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px}}
#b22 .bh h2{{font-family:'NSerif';font-weight:700;font-size:36px;color:#17332A;letter-spacing:.03em}}
#b22 .bh span{{font-size:18px;letter-spacing:.22em;color:#6C8C80}}
#b22 .row{{display:flex;align-items:baseline;padding:11px 0;border-bottom:1px solid rgba(23,51,42,.2)}}
#b22 .no{{width:56px;font-family:'NSerif';font-weight:700;font-size:22px;color:#B4501F}}
#b22 .label{{width:170px;font-family:'NSerif';font-weight:700;font-size:30px;color:#17332A}}
#b22 .desc{{font-size:24px;color:rgba(23,51,42,.74)}}
#b22 .desc b{{color:#8C451B;font-weight:500}}
#b22 .stats{{display:flex;padding-top:18px;margin-top:6px}}
#b22 .st{{flex:1}}
#b22 .num{{font-family:'NSerif';font-weight:700;font-size:32px;color:#17332A}}
#b22 .num small{{font-size:18px;color:#B4501F;margin-left:2px}}
#b22 .cap{{font-size:18px;color:#4E6C60;margin-top:2px}}
""", f"""
<section class="pg" id="b22"><div class="grain"></div>
<div class="top"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="q">{prompt()}</div></div>
<div class="bot"><div class="bh"><h2>它其实在替你干 5 件事</h2><span>WHAT IT DOES</span></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div></div>
</section>"""))

# ---------- 23 不规则对话泡 ----------
SHEETS.append(("不规则气泡", """
#b23{background:#F7EFE6;color:#221B14}
#b23 .b1{position:absolute;left:50px;top:54px;width:978px;height:774px;background:#FFFCF5;border:2px solid rgba(120,80,50,.16);border-radius:74px 98px 86px 66px / 82px 74px 94px 78px;box-shadow:0 22px 46px rgba(120,80,40,.10);padding:46px 54px}
#b23 .kick{color:#B0562B}
#b23 .by{float:right;color:#A8998A}
#b23 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.3;margin-top:22px;color:#221B14}
#b23 .q{margin-top:22px;font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.76;color:#2E271E;text-align:justify}
#b23 .hl{font-weight:700;color:#C2451B;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#b23 .b2{position:absolute;right:48px;top:822px;width:748px;height:572px;background:#E5602F;color:#FFF6EC;border-radius:100px 62px 92px 72px / 84px 94px 62px 88px;box-shadow:0 24px 44px rgba(150,60,20,.26);padding:44px 46px 38px;display:flex;flex-direction:column}
#b23 .b2 h2{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFF8EF;letter-spacing:.03em}
#b23 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1px solid rgba(255,240,228,.22)}
#b23 .row:nth-child(1){border-top:none}
#b23 .no{width:48px;font-family:'NSerif';font-weight:700;font-size:20px;color:#FFD9AE}
#b23 .label{width:146px;font-family:'NSerif';font-weight:700;font-size:27px;color:#FFF8EF}
#b23 .desc{font-size:22px;color:rgba(255,242,230,.82)}
#b23 .desc b{color:#FFE1BC;font-weight:500}
#b23 .stats{margin-top:auto;display:flex;padding-top:14px}
#b23 .st{flex:1}
#b23 .num{font-family:'NSerif';font-weight:700;font-size:28px;color:#FFE1BC}
#b23 .num small{font-size:17px;margin-left:2px}
#b23 .cap{font-size:17px;color:rgba(255,242,230,.72);margin-top:2px}
#b23 .side{position:absolute;left:68px;top:874px;width:220px}
#b23 .side b{display:block;font-family:'NSerif';font-weight:700;font-size:26px;line-height:1.5;color:#245043}
#b23 .side span{display:block;margin-top:14px;font-size:19px;letter-spacing:.1em;color:#8C7F6E}
#b23 .doodle{position:absolute;left:66px;top:1034px}
""", f"""
<section class="pg" id="b23"><div class="grain"></div>
<div class="b1"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="q">{prompt()}</div></div>
<div class="side"><b>一条提示词<br>拆出 5 件事</b><span>218 字 · 一字未改</span></div>
<svg class="doodle" width="200" height="200" viewBox="0 0 280 280" fill="none"><circle cx="130" cy="130" r="92" stroke="#245043" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/><path d="M96 150 C 120 108, 160 104, 186 132" stroke="#245043" stroke-width="4" stroke-linecap="round"/><path d="M170 112 L 189 134 L 160 142" stroke="#245043" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="b2"><h2>它其实在替你干 5 件事</h2>{rows_simple()}<div class="stats">{stats_simple()}</div></div>
</section>"""))

names, css, html = [], [], []
for i,(n,c,h) in enumerate(SHEETS, 21):
    names.append(f"{i}_{n}"); css.append(c); html.append(h)
open(os.path.join(HERE,"blobs.html"),"w",encoding="utf-8").write(
 f"<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><style>{FONTS}{''.join(css)}</style></head><body style='margin:0'>{''.join(html)}</body></html>")
open(os.path.join(HERE,"blob_names.txt"),"w",encoding="utf-8").write("\n".join(names))
print("ok", names)
