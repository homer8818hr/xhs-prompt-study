# -*- coding: utf-8 -*-
"""不规则二分版式 第二组（24-30）：在 21/22/23 风格上更俏皮，加入荧光笔高亮 / 贴纸标签 / 手绘箭头 / 撞色"""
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
STATS = [("20", "天", "作者连续使用"), ("20", "篇", "每天定时推送一篇"), ("3", "题", "篇末检验是否真懂"), ("100", "%", "附可核实参考文献")]

def rows_html():
    return "".join(f'<div class="row"><span class="no">{n}</span><span class="label">{l}</span><span class="desc">{d}</span></div>' for n, l, d in ROWS)
def stats_html():
    return "".join(f'<div class="st"><span class="num">{n}<small>{u}</small></span><span class="cap">{c}</span></div>' for n, u, c in STATS)

SPARK = 'M20 0C22 12 28 18 40 20C28 22 22 28 20 40C18 28 12 22 0 20C12 18 18 12 20 0Z'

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
.pg em{font-style:normal}
.pg mark{color:inherit}
.grain{position:absolute;inset:0;pointer-events:none;opacity:.5;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='240' height='240' filter='url(%23n)' opacity='0.22'/></svg>")}
.kick{font-weight:700;font-size:21px;letter-spacing:.26em}
.by{font-weight:500;font-size:21px;letter-spacing:.08em}
.sp{position:absolute;pointer-events:none}
"""

# ============================================================
# 24 撕纸+荧光笔
# ============================================================
rnd = random.Random(2406)
N = 26
bottom = []
for i in range(N, -1, -1):
    x = 1000 * i / N
    y = 808 + (rnd.randint(-8, 8) if 0 < i < N else 0)
    bottom.append(f"{x:.0f}px {y:.0f}px")
clip24 = "polygon(0 0, 1000px 0, " + ", ".join(bottom) + ")"

css24 = """
#b24{background:#FFF3DE;color:#2A2118}
#b24 .dots{position:absolute;inset:0;background-image:radial-gradient(#EAD3AE 2.2px,transparent 2.8px);background-size:34px 34px;opacity:.75}
#b24 .paperwrap{position:absolute;left:40px;top:40px;width:1000px;height:826px;transform:rotate(-1deg);filter:drop-shadow(0 20px 26px rgba(130,95,45,.20))}
#b24 .paper{width:1000px;height:826px;background:#FFFDF7;clip-path:CLIP24;padding:52px 62px 0;position:relative}
#b24 .kick{color:#B0562B}
#b24 .by{position:absolute;right:62px;top:54px;color:#A2957F}
#b24 h1{font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.36;margin-top:24px;color:#241C12}
#b24 h1 em{color:#E5482B}
#b24 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#b24 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.78;color:#2E271E;text-align:justify}
#b24 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#b24 .pill{position:absolute;font-weight:700;border-radius:999px;white-space:nowrap;box-shadow:0 5px 0 rgba(60,40,10,.14)}
#b24 .p1{right:52px;top:-20px;background:#241C12;color:#FFDF5E;font-size:22px;padding:11px 26px;transform:rotate(3deg);letter-spacing:.04em}
#b24 .p2{right:58px;top:196px;background:#FF5A36;color:#FFF9EE;font-size:23px;padding:10px 24px;transform:rotate(6deg);letter-spacing:.04em}
#b24 .arrow{position:absolute;inset:0}
#b24 .sp1{left:28px;top:1168px;width:42px;height:42px;transform:rotate(12deg)}
#b24 .sp2{left:986px;top:830px;width:34px;height:34px;transform:rotate(-10deg)}
#b24 .blob{position:absolute;left:62px;top:856px;width:958px;height:528px;background:#FFD84D;border-radius:150px 70px 150px 70px;box-shadow:0 22px 40px rgba(150,100,20,.20);padding:66px 74px 40px;transform:rotate(.5deg)}
#b24 .bh{display:flex;align-items:center;gap:16px;margin-bottom:6px}
#b24 .tag{background:#E5482B;color:#FFF6E6;font-weight:700;font-size:21px;padding:7px 18px;border-radius:999px;transform:rotate(-4deg);letter-spacing:.08em;box-shadow:0 4px 0 rgba(60,20,5,.18);flex:none}
#b24 h2{font-family:'NSerif';font-weight:700;font-size:36px;color:#2B2110;letter-spacing:.02em}
#b24 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1.5px dashed rgba(60,44,14,.28)}
#b24 .row:nth-last-of-type(1){border-bottom:none}
#b24 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#C2401B;flex:none}
#b24 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#2B2110;flex:none;line-height:1.35}
#b24 .desc{font-size:21.5px;line-height:1.45;color:rgba(43,33,16,.84)}
#b24 .desc b{color:#B23311;font-weight:700}
#b24 .stats{display:flex;margin-top:8px;padding-top:12px;border-top:1.5px solid rgba(60,44,14,.28)}
#b24 .st{flex:1;display:flex;flex-direction:column}
#b24 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#B23311;line-height:1.25}
#b24 .num small{font-size:17px;margin-left:2px}
#b24 .cap{font-size:17px;color:rgba(60,44,14,.66);margin-top:2px}
#b24 .foot{position:absolute;left:72px;bottom:18px;font-size:17px;letter-spacing:.14em;color:#A08D6E}
""".replace("CLIP24", clip24)

html24 = f"""
<section class="pg" id="b24"><div class="dots"></div>
<div class="paperwrap">
  <div class="paper"><span class="kick">PROMPT STUDY 03</span><span class="by">無事不AI · 职场提示词专家</span>
  <h1>让 <em>AI</em> 每天主动<br><mark>打破我的认知盲区</mark></h1>
  <div class="q">{prompt()}</div></div>
  <div class="pill p1">218 字 · 一字未改</div>
  <div class="pill p2">亲测 20 天</div>
</div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M796 742 C 858 758, 882 790, 860 834" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round"/>
  <path d="M840 822 L 858 836 L 873 814" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF8A3D"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#E5482B"/></svg>
<div class="blob">
  <div class="bh"><span class="tag">划重点</span><h2>它其实在替你干 5 件事</h2></div>
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

# ============================================================
# 25 斜切撞色（奶油 + 珊瑚红）
# ============================================================
rnd = random.Random(25)
M = 30
pts25 = []
for i in range(M + 1):
    t = i / M
    x = 1080 * t
    y = 780 + 100 * t
    if 0 < i < M:
        x += rnd.randint(-5, 5)
        y += rnd.randint(-9, 9)
    pts25.append((x, y))
clip25 = "polygon(0 0, 1080px 0, " + ", ".join(f"{x:.0f}px {y:.0f}px" for x, y in reversed(pts25)) + ")"

css25 = """
#b25{background:#FF6B4A;color:#FFF6EC}
#b25 .top{position:absolute;left:0;top:0;width:1080px;height:960px;background:#FFF6E9;clip-path:CLIP25;padding:44px 64px 0;color:#241C12}
#b25 .tape{position:absolute;left:46px;top:34px;background:#FFD23F;color:#241C12;font-weight:700;font-size:21px;letter-spacing:.14em;padding:10px 26px;transform:rotate(-2.6deg);box-shadow:0 5px 0 rgba(70,45,10,.14);border-radius:4px}
#b25 .badge{position:absolute;right:54px;top:46px;width:152px;height:152px;border-radius:50%;background:#241C12;color:#FFD84D;transform:rotate(7deg);display:flex;flex-direction:column;align-items:center;justify-content:center;border:3px dashed rgba(255,216,77,.75);box-shadow:0 8px 0 rgba(60,35,8,.16)}
#b25 .badge b{font-family:'NSerif';font-weight:700;font-size:46px;line-height:1}
#b25 .badge span{font-size:17px;margin-top:6px;letter-spacing:.06em}
#b25 h1{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.34;margin-top:88px;color:#241C12}
#b25 h1 em{display:inline-block;background:#FF5A36;color:#FFF8EC;padding:0 16px;border-radius:18px;transform:rotate(-3deg);margin:0 4px;line-height:1.18}
#b25 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#b25 .q{margin-top:26px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.78;color:#2E271E;text-align:justify}
#b25 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#b25 .arrow{position:absolute;inset:0}
#b25 .bot{position:absolute;left:0;top:902px;width:1080px;padding:0 64px;color:#FFF6EC}
#b25 .bh{display:flex;align-items:center;gap:16px;margin-bottom:8px}
#b25 .tag{background:#241C12;color:#FFD84D;font-weight:700;font-size:21px;padding:7px 18px;border-radius:999px;transform:rotate(-3deg);letter-spacing:.08em;flex:none}
#b25 h2{font-family:'NSerif';font-weight:700;font-size:38px;color:#FFF9F0;letter-spacing:.02em}
#b25 .row{display:flex;align-items:baseline;padding:12px 0;border-bottom:1.5px solid rgba(255,246,236,.30)}
#b25 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#FFD84D;flex:none}
#b25 .label{width:156px;font-family:'NSerif';font-weight:700;font-size:28px;color:#FFF9F0;flex:none;line-height:1.35}
#b25 .desc{font-size:22px;line-height:1.45;color:rgba(255,246,236,.92)}
#b25 .desc b{color:#FFE066;font-weight:700}
#b25 .stats{display:flex;margin-top:14px}
#b25 .st{flex:1;display:flex;flex-direction:column}
#b25 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFE066;line-height:1.25}
#b25 .num small{font-size:17px;margin-left:2px}
#b25 .cap{font-size:17px;color:rgba(255,246,236,.78);margin-top:2px}
#b25 .foot{position:absolute;left:64px;bottom:22px;font-size:17px;letter-spacing:.14em;color:rgba(255,246,236,.62)}
#b25 .sp1{left:920px;top:692px;width:44px;height:44px;transform:rotate(14deg)}
#b25 .sp2{left:1006px;top:640px;width:26px;height:26px;transform:rotate(-8deg)}
""".replace("CLIP25", clip25)

html25 = f"""
<section class="pg" id="b25">
<div class="top">
  <div class="tape">PROMPT STUDY 03 · 职场提示词专家</div>
  <div class="badge"><b>218</b><span>字 · 一字未改</span></div>
  <h1>让 <em>AI</em> 每天主动<br>打破我的<mark>认知盲区</mark></h1>
  <div class="q">{prompt()}</div>
</div>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF5A36"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FFD23F"/></svg>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M906 732 C 962 754, 978 792, 950 836" stroke="#241C12" stroke-width="4.4" stroke-linecap="round"/>
  <path d="M928 824 L 948 840 L 964 816" stroke="#241C12" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<div class="bot">
  <div class="bh"><span class="tag">划重点</span><h2>它其实在替你干 5 件事</h2></div>
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

# ============================================================
# 26 云朵波浪边（奶油 + 墨绿）
# ============================================================
circles26 = "".join(f'<i style="left:{i*108-10}px"></i>' for i in range(10))

css26 = """
#b26{background:#FFF6E9;color:#1E1A14}
#b26 .top{position:absolute;left:0;top:0;width:1080px;padding:48px 64px 0}
#b26 .kick{color:#C2521F}
#b26 .by{float:right;color:#9C8E7B;margin-top:2px}
#b26 .tape{position:absolute;right:56px;top:104px;background:#FFD23F;color:#241C12;font-weight:700;font-size:21px;padding:10px 24px;transform:rotate(4deg);letter-spacing:.04em;box-shadow:0 5px 0 rgba(70,45,10,.14);clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%);padding-left:28px;padding-right:28px}
#b26 h1{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.34;margin-top:24px;color:#1E1A14;text-shadow:4px 4px 0 #FFD23F}
#b26 h1 em{color:#E5482B}
#b26 mark{background:linear-gradient(180deg,transparent 12%,#FFD23F 12%,#FFD23F 90%,transparent 90%);padding:0 8px;text-shadow:none}
#b26 .q{margin-top:22px;font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.78;color:#2E271E;text-align:justify}
#b26 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFD23F 56%);padding:0 2px}
#b26 .panel{position:absolute;left:0;top:826px;width:1080px;height:614px;background:#17544A}
#b26 .scallops{position:absolute;left:0;top:764px;width:1080px;height:130px;pointer-events:none}
#b26 .scallops i{position:absolute;top:0;width:128px;height:128px;border-radius:50%;background:#FFF6E9}
#b26 .sticker{position:absolute;right:54px;top:800px;width:122px;height:122px;border-radius:50%;background:#FF5A36;color:#FFF6E9;transform:rotate(9deg);box-shadow:0 8px 0 rgba(0,0,0,.20);text-align:center;padding-top:20px;font-weight:700;font-size:18px;line-height:1.2;z-index:5}
#b26 .sticker b{display:block;font-family:'NSerif';font-weight:700;font-size:32px;line-height:1.2}
#b26 .inner{position:absolute;left:0;top:902px;width:1080px;padding:0 64px;z-index:3}
#b26 h2{font-family:'NSerif';font-weight:700;font-size:38px;color:#FFF8EC;letter-spacing:.02em;margin-bottom:4px}
#b26 h2 span{color:#FFD23F;font-size:46px;line-height:1}
#b26 .row{display:flex;align-items:center;padding:9px 0;border-bottom:1.5px dashed rgba(255,248,236,.28)}
#b26 .row:nth-last-of-type(1){border-bottom:none}
#b26 .no{display:inline-flex;width:42px;height:42px;border-radius:50%;background:#FFD23F;color:#173B34;align-items:center;justify-content:center;font-size:19px;font-family:'NSerif';font-weight:700;margin-right:16px;flex:none;transform:rotate(-4deg)}
#b26 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27.5px;color:#FFF8EC;flex:none;line-height:1.35}
#b26 .desc{font-size:21.5px;line-height:1.45;color:rgba(255,248,236,.86)}
#b26 .desc b{color:#FFD23F;font-weight:700}
#b26 .stats{display:flex;margin-top:10px;padding-top:14px;border-top:1.5px solid rgba(255,248,236,.22)}
#b26 .st{flex:1;display:flex;flex-direction:column}
#b26 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFD23F;line-height:1.25}
#b26 .num small{font-size:17px;margin-left:2px}
#b26 .cap{font-size:17px;color:rgba(255,248,236,.65);margin-top:2px}
#b26 .foot{position:absolute;left:66px;bottom:20px;font-size:16px;letter-spacing:.14em;color:rgba(255,248,236,.5)}
#b26 .arrow{position:absolute;inset:0}
#b26 .sp1{left:24px;top:646px;width:40px;height:40px;transform:rotate(-10deg)}
#b26 .sp2{left:990px;top:940px;width:30px;height:30px;transform:rotate(16deg)}
""".replace("CLIP25", clip25)

html26 = f"""
<section class="pg" id="b26">
<div class="top"><span class="kick">PROMPT STUDY 03</span><span class="by">無事不AI · 职场提示词专家</span>
  <div class="tape">218 字 · 一字未改</div>
  <h1>让 <em>AI</em> 每天主动<br><mark>打破我的认知盲区</mark></h1>
  <div class="q">{prompt()}</div>
</div>
<div class="panel"></div>
<div class="scallops">{circles26}</div>
<div class="sticker">亲测<b>20 天</b></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M884 716 C 920 748, 922 782, 896 808" stroke="#1E1A14" stroke-width="4.4" stroke-linecap="round"/>
  <path d="M878 790 L 895 810 L 915 790" stroke="#1E1A14" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF5A36"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FFD23F"/></svg>
<div class="inner">
  <h2>它其实在替你干 <span>5</span> 件事</h2>
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

# ============================================================
# 27 便签 + 和纸胶带（蓝底，白便签 + 黄便签）
# ============================================================
css27 = """
#b27{background:#E7EEFF;color:#2A2410}
#b27 .grid{position:absolute;inset:0;background-image:linear-gradient(rgba(120,150,220,.14) 1px,transparent 1px),linear-gradient(90deg,rgba(120,150,220,.14) 1px,transparent 1px);background-size:36px 36px}
#b27 .note1{position:absolute;left:52px;top:58px;width:976px;height:754px;background:#FFFEFA;transform:rotate(-1.8deg);box-shadow:0 18px 32px rgba(70,90,150,.20);padding:52px 56px 0}
#b27 .kick{color:#C2521F}
#b27 .by{float:right;color:#A79E8C;margin-top:2px}
#b27 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.36;margin-top:18px;color:#241C12}
#b27 h1 em{color:#E5482B}
#b27 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#b27 .q{margin-top:20px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.77;color:#2E271E;text-align:justify}
#b27 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#b27 .tape{position:absolute;z-index:6;box-shadow:0 2px 5px rgba(0,0,0,.10)}
#b27 .t1{left:412px;top:28px;width:256px;height:60px;background:#241C12;transform:rotate(-3deg);display:flex;align-items:center;justify-content:center;color:#FFDF5E;font-weight:700;font-size:27px;letter-spacing:.12em;border-radius:8px;box-shadow:0 5px 0 rgba(60,40,10,.18)}
#b27 .t2{left:930px;top:74px;width:122px;height:38px;background:rgba(255,150,185,.82);transform:rotate(38deg)}
#b27 .t3{left:104px;top:836px;width:156px;height:46px;background:rgba(110,175,255,.80);transform:rotate(-9deg)}
#b27 .note2{position:absolute;left:66px;top:858px;width:948px;height:512px;background:#FFE45C;transform:rotate(1.3deg);box-shadow:0 18px 32px rgba(120,100,20,.24);padding:48px 56px 34px}
#b27 .bh{display:flex;align-items:center;gap:16px;margin-bottom:6px}
#b27 .tag{background:#FF5A36;color:#FFF6E6;font-weight:700;font-size:21px;padding:7px 18px;border-radius:999px;transform:rotate(-4deg);letter-spacing:.08em;flex:none;box-shadow:0 4px 0 rgba(80,30,5,.16)}
#b27 h2{font-family:'NSerif';font-weight:700;font-size:36px;color:#2A2410;letter-spacing:.02em}
#b27 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1.5px dashed rgba(60,44,10,.32)}
#b27 .row:nth-last-of-type(1){border-bottom:none}
#b27 .no{width:50px;font-family:'NSerif';font-weight:700;font-size:22px;color:#D8451F;flex:none}
#b27 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#2A2410;flex:none;line-height:1.35}
#b27 .desc{font-size:21.5px;line-height:1.45;color:rgba(42,36,16,.86)}
#b27 .desc b{color:#B23311;font-weight:700}
#b27 .stats{display:flex;margin-top:8px;padding-top:12px;border-top:1.5px solid rgba(60,44,10,.30)}
#b27 .st{flex:1;display:flex;flex-direction:column}
#b27 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#B23311;line-height:1.25}
#b27 .num small{font-size:17px;margin-left:2px}
#b27 .cap{font-size:17px;color:rgba(60,44,10,.68);margin-top:2px}
#b27 .sticker{position:absolute;right:50px;top:798px;width:136px;height:136px;border-radius:50%;background:#FF5A36;color:#FFF6E6;transform:rotate(9deg);box-shadow:0 8px 0 rgba(90,30,10,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:7;font-weight:700}
#b27 .sticker span{font-size:18px;letter-spacing:.08em;line-height:1.3}
#b27 .sticker b{font-family:'NSerif';font-weight:700;font-size:32px;line-height:1.25}
#b27 .arrow{position:absolute;inset:0}
#b27 .sp1{left:986px;top:30px;width:38px;height:38px;transform:rotate(12deg)}
#b27 .sp2{left:34px;top:900px;width:30px;height:30px;transform:rotate(-8deg)}
#b27 .foot{position:absolute;left:70px;bottom:20px;font-size:17px;letter-spacing:.14em;color:#8C9AB8}
""".replace("CLIP25", clip25)

html27 = f"""
<section class="pg" id="b27"><div class="grid"></div>
<div class="note1"><span class="kick">PROMPT STUDY 03</span><span class="by">無事不AI · 职场提示词专家</span>
  <h1>让 <em>AI</em> 每天主动<br>打破我的<mark>认知盲区</mark></h1>
  <div class="q">{prompt()}</div>
</div>
<div class="tape t1"><span>提示词原文</span></div><div class="tape t2"></div><div class="tape t3"></div>
<div class="note2">
  <div class="bh"><span class="tag">划重点</span><h2>它其实在替你干 5 件事</h2></div>
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<div class="sticker"><span>替你干</span><b>5 件事</b></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M300 806 C 268 824, 270 852, 310 858" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round"/>
  <path d="M290 842 L 312 860 L 320 834" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF5A36"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#6FAFFF"/></svg>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

# ============================================================
# 28 大圆弧黑胶盘（奶油 + 炭黑）
# ============================================================
css28 = """
#b28{background:#FFF2E2;color:#23201D}
#b28 .kick{position:absolute;left:64px;top:50px;color:#C2521F}
#b28 .by{position:absolute;right:64px;top:50px;color:#9C8E7B}
#b28 .tag{position:absolute;right:56px;top:96px;background:#FF5A36;color:#FFF8EC;font-weight:700;font-size:22px;padding:10px 24px;border-radius:999px;transform:rotate(5deg);letter-spacing:.04em;box-shadow:0 5px 0 rgba(90,30,10,.16)}
#b28 h1{position:absolute;left:64px;top:98px;font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.34;color:#23201D}
#b28 h1 em{color:#E5482B}
#b28 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#b28 .q{position:absolute;left:64px;top:316px;width:952px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.78;color:#2E271E;text-align:justify}
#b28 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#b28 .disc{position:absolute;left:-310px;top:766px;width:1700px;height:1700px;border-radius:50%;background:#23201D}
#b28 .bh{position:absolute;left:50%;transform:translateX(-50%) rotate(-1.6deg);top:806px;background:#FFD23F;color:#23201D;padding:13px 38px;border-radius:999px;font-family:'NSerif';font-weight:700;font-size:34px;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.42);z-index:3;display:flex;align-items:center;gap:12px}
#b28 .bh span{background:#23201D;color:#FFD23F;font-family:'NSans';font-weight:700;font-size:19px;padding:5px 15px;border-radius:999px;transform:rotate(-4deg);letter-spacing:.08em}
#b28 .bh b{color:#E5482B;font-size:42px}
#b28 .dcontent{position:absolute;left:112px;top:928px;width:856px;color:#FFF6E6}
#b28 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1.5px dashed rgba(255,246,230,.22)}
#b28 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#FFD23F;flex:none}
#b28 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#FFF8EC;flex:none;line-height:1.35}
#b28 .desc{font-size:21.5px;line-height:1.45;color:rgba(255,246,230,.84)}
#b28 .desc b{color:#FFD23F;font-weight:700}
#b28 .stats{display:flex;margin-top:12px;padding-top:14px;border-top:1.5px solid rgba(255,246,230,.20)}
#b28 .st{flex:1;display:flex;flex-direction:column}
#b28 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFD23F;line-height:1.25}
#b28 .num small{font-size:17px;margin-left:2px}
#b28 .cap{font-size:17px;color:rgba(255,246,230,.6);margin-top:2px}
#b28 .foot{position:absolute;left:0;bottom:24px;width:1080px;text-align:center;font-size:16px;letter-spacing:.16em;color:rgba(255,246,230,.42);z-index:3}
#b28 .sp1{left:34px;top:700px;width:42px;height:42px;transform:rotate(-8deg);z-index:4}
#b28 .sp2{left:998px;top:766px;width:34px;height:34px;transform:rotate(10deg);z-index:4}
""".replace("CLIP25", clip25)

html28 = f"""
<section class="pg" id="b28">
<span class="kick">PROMPT STUDY 03</span><span class="by">無事不AI · 职场提示词专家</span>
<div class="tag">218 字 · 一字未改</div>
<h1>让 <em>AI</em> 每天主动<br><mark>打破我的认知盲区</mark></h1>
<div class="q">{prompt()}</div>
<div class="disc"></div>
<div class="bh"><span>划重点</span>它其实在替你干 <b>5</b> 件事</div>
<div class="dcontent">
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF5A36"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FFD23F"/></svg>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

# ============================================================
# 29 齿孔邮票撕页（天空蓝 + 明黄）
# ============================================================
pts29 = []
i = 0
x = 1080
while x >= 0:
    y = 866 + (13 if i % 2 == 0 else -13)
    pts29.append(f"{x:.0f}px {y:.0f}px")
    x -= 36
    i += 1
clip29 = "polygon(0 0, 1080px 0, " + ", ".join(pts29) + ", 0px 866px)"

css29 = """
#b29{background:#DCEBFF;color:#241C10}
#b29 .botbg{position:absolute;left:0;top:846px;width:1080px;height:594px;background:#FFD23F}
#b29 .paperwrap{position:absolute;left:0;top:0;width:1080px;height:900px;filter:drop-shadow(0 12px 0 rgba(60,90,150,.14))}
#b29 .paper{width:1080px;height:900px;background:#FFFFFF;clip-path:CLIP29;padding:50px 64px 0;position:relative}
#b29 .kick{color:#C2521F}
#b29 .by{position:absolute;right:64px;top:52px;color:#A79E8C}
#b29 .stamp{position:absolute;right:58px;top:94px;border:3px dashed #FF5A36;color:#E5482B;background:rgba(255,255,255,.75);transform:rotate(5deg);text-align:center;font-weight:700;font-size:19px;line-height:1.35;padding:8px 15px;border-radius:10px;letter-spacing:.04em}
#b29 h1{font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.36;margin-top:24px;color:#241C12}
#b29 h1 em{color:#E5482B}
#b29 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#b29 .q{margin-top:22px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.78;color:#2E271E;text-align:justify}
#b29 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#b29 .bot{position:absolute;left:0;top:906px;width:1080px;padding:0 64px;z-index:3}
#b29 .bh{margin-bottom:4px}
#b29 h2{font-family:'NSerif';font-weight:700;font-size:38px;color:#241C12;letter-spacing:.02em;display:flex;align-items:center}
#b29 .five{display:inline-flex;width:52px;height:52px;border-radius:50%;background:#FF5A36;color:#FFF8EC;align-items:center;justify-content:center;font-family:'NSerif';font-weight:700;font-size:30px;margin:0 10px;transform:rotate(-6deg);flex:none}
#b29 .row{display:flex;align-items:baseline;padding:11px 0;border-bottom:2px dashed rgba(40,30,10,.32)}
#b29 .row:nth-last-of-type(1){border-bottom:none}
#b29 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#B23311;flex:none}
#b29 .label{width:154px;font-family:'NSerif';font-weight:700;font-size:28px;color:#241C12;flex:none;line-height:1.35}
#b29 .desc{font-size:22px;line-height:1.45;color:rgba(36,28,10,.86)}
#b29 .desc b{color:#B23311;font-weight:700}
#b29 .stats{display:flex;margin-top:12px;padding-top:12px;border-top:2px solid rgba(40,30,10,.4)}
#b29 .st{flex:1;display:flex;flex-direction:column}
#b29 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#B23311;line-height:1.25}
#b29 .num small{font-size:17px;margin-left:2px}
#b29 .cap{font-size:17px;color:rgba(50,38,12,.68);margin-top:2px}
#b29 .foot{position:absolute;left:64px;bottom:18px;font-size:16px;letter-spacing:.14em;color:rgba(60,44,14,.58);z-index:3}
#b29 .arrow{position:absolute;inset:0;z-index:2}
#b29 .sp1{left:958px;top:700px;width:40px;height:40px;transform:rotate(10deg);z-index:4}
#b29 .sp2{left:24px;top:772px;width:34px;height:34px;transform:rotate(-12deg);z-index:4}
""".replace("CLIP29", clip29)

html29 = f"""
<section class="pg" id="b29">
<div class="botbg"></div>
<div class="paperwrap"><div class="paper">
  <span class="kick">PROMPT STUDY 03</span><span class="by">無事不AI · 职场提示词专家</span>
  <div class="stamp">218 字<br>一字未改</div>
  <h1>让 <em>AI</em> 每天主动<br><mark>打破我的认知盲区</mark></h1>
  <div class="q">{prompt()}</div>
</div></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M896 742 C 934 780, 932 828, 898 860" stroke="#241C12" stroke-width="4.4" stroke-linecap="round"/>
  <path d="M880 842 L 896 862 L 918 844" stroke="#241C12" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF5A36"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FFD23F"/></svg>
<div class="bot">
  <div class="bh"><h2>它其实在替你干 <span class="five">5</span> 件事</h2></div>
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

# ============================================================
# 30 粗描边对话泡（粉底 + 薄荷绿，新粗野）
# ============================================================
css30 = """
#b30{background:#FFE7EF;color:#1F1B19}
#b30 .plus{position:absolute;inset:0;background-image:radial-gradient(#F6BFD4 2.6px,transparent 3.2px);background-size:32px 32px}
#b30 .bub1{position:absolute;left:46px;top:50px;width:988px;height:756px;background:#FFFDF8;border:5px solid #1F1B19;border-radius:46px;box-shadow:12px 12px 0 #1F1B19;padding:44px 54px 0;transform:rotate(-.7deg)}
#b30 .bub1:after{content:"";position:absolute;left:114px;bottom:-36px;width:54px;height:54px;background:#FFFDF8;border-right:5px solid #1F1B19;border-bottom:5px solid #1F1B19;transform:rotate(45deg)}
#b30 .kick{color:#E5482B}
#b30 .by{float:right;color:#8F8580;margin-top:2px}
#b30 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.34;margin-top:20px;color:#1F1B19}
#b30 h1 em{color:#E5482B}
#b30 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#b30 .q{margin-top:20px;font-family:'NSerif';font-weight:500;font-size:26.5px;line-height:1.74;color:#2E271E;text-align:justify}
#b30 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#b30 .pillz{position:absolute;right:44px;top:24px;background:#FF5A36;color:#FFF8EC;font-weight:700;font-size:22px;padding:9px 24px;border-radius:999px;border:4px solid #1F1B19;box-shadow:5px 5px 0 #1F1B19;transform:rotate(5deg);letter-spacing:.03em;z-index:4}
#b30 .bub2{position:absolute;left:62px;top:858px;width:956px;height:518px;background:#93E8CF;border:5px solid #1F1B19;border-radius:44px;box-shadow:12px 12px 0 #1F1B19;padding:40px 50px 32px;transform:rotate(.5deg)}
#b30 .bh{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}
#b30 h2{font-family:'NSerif';font-weight:700;font-size:37px;color:#1F1B19;letter-spacing:.02em;display:flex;align-items:center}
#b30 .five{display:inline-flex;width:50px;height:50px;border-radius:50%;background:#FFE15A;border:3px solid #1F1B19;align-items:center;justify-content:center;font-family:'NSerif';font-weight:700;font-size:30px;margin:0 8px;flex:none;transform:rotate(-6deg)}
#b30 .mini{background:#FFE15A;border:3px solid #1F1B19;border-radius:999px;padding:5px 15px;font-weight:700;font-size:19px;transform:rotate(-4deg);letter-spacing:.06em;box-shadow:3px 3px 0 #1F1B19;flex:none}
#b30 .row{display:flex;align-items:baseline;padding:8px 0;border-bottom:2px dashed rgba(31,27,25,.28)}
#b30 .row:nth-last-of-type(1){border-bottom:none}
#b30 .no{display:inline-block;background:#1F1B19;color:#FFE15A;border-radius:8px;padding:2px 9px;font-family:'NSerif';font-weight:700;font-size:18px;margin-right:12px;transform:rotate(-3deg);width:46px;text-align:center;flex:none;line-height:1.4}
#b30 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#1F1B19;flex:none;line-height:1.35}
#b30 .desc{font-size:21.5px;line-height:1.5;color:rgba(31,27,25,.86)}
#b30 .desc b{background:#FFE15A;color:#1F1B19;font-weight:700;padding:0 4px;border-radius:4px}
#b30 .stats{display:flex;margin-top:8px;padding-top:12px;border-top:4px solid #1F1B19}
#b30 .st{flex:1;display:flex;flex-direction:column}
#b30 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#1F1B19;line-height:1.25}
#b30 .num small{font-size:17px;margin-left:2px}
#b30 .cap{font-size:17px;color:rgba(31,27,25,.66);margin-top:2px}
#b30 .arrow{position:absolute;inset:0;z-index:5}
#b30 .sp1{left:948px;top:798px;width:40px;height:40px;transform:rotate(12deg);z-index:5}
#b30 .sp2{left:22px;top:952px;width:32px;height:32px;transform:rotate(-10deg);z-index:5}
#b30 .foot{position:absolute;left:70px;bottom:12px;font-size:16px;letter-spacing:.14em;color:#9C8490;z-index:5}
""".replace("CLIP25", clip25)

html30 = f"""
<section class="pg" id="b30"><div class="plus"></div>
<div class="bub1"><span class="kick">PROMPT STUDY 03</span><span class="by">無事不AI · 职场提示词专家</span>
  <h1>让 <em>AI</em> 每天主动<br><mark>打破我的认知盲区</mark></h1>
  <div class="q">{prompt()}</div>
</div>
<div class="pillz">PROMPT 03 · 218 字</div>
<div class="bub2">
  <div class="bh"><h2>它其实在替你干 <span class="five">5</span> 件事</h2><span class="mini">划重点</span></div>
  {rows_html()}
  <div class="stats">{stats_html()}</div>
</div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M292 812 C 330 836, 352 848, 390 844" stroke="#1F1B19" stroke-width="5" stroke-linecap="round"/>
  <path d="M368 826 L 392 844 L 366 858" stroke="#1F1B19" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<svg class="sp sp1" viewBox="0 0 40 40"><path d="{SPARK}" fill="#FF5A36"/></svg>
<svg class="sp sp2" viewBox="0 0 40 40"><path d="{SPARK}" fill="#1F1B19"/></svg>
<div class="foot">無事不AI · 职场提示词专家 · PROMPT STUDY 03</div>
</section>"""

SHEETS = [
    ("24_撕纸荧光笔", css24, html24),
    ("25_斜切撞色", css25, html25),
    ("26_云朵波浪边", css26, html26),
    ("27_便签胶带", css27, html27),
    ("28_大圆弧黑盘", css28, html28),
    ("29_齿孔邮票页", css29, html29),
    ("30_粗描边对话泡", css30, html30),
]

css_all = "".join(c for _, c, _ in SHEETS)
html_all = "".join(h for _, _, h in SHEETS)
out_html = f"<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><style>{FONTS}{css_all}</style></head><body style='margin:0'>{html_all}</body></html>"
open(os.path.join(HERE, "blobs2.html"), "w", encoding="utf-8").write(out_html)
open(os.path.join(HERE, "blob2_names.txt"), "w", encoding="utf-8").write("\n".join(n for n, _, _ in SHEETS))
print("ok", len(SHEETS))
