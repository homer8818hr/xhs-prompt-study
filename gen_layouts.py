# -*- coding: utf-8 -*-
"""20 种不同版式（不只是换色）的小红书海报生成器"""
import os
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
def prompt(hl_class="hl"):
    return "".join(f'<span class="{hl_class}">{t}</span>' if h else t for t, h in SEG)

ROWS = [
 ("01", "主动出题", "不问「答案」，让 AI 替你找<b>不知道自己不知道</b>的"),
 ("02", "卡住难度", "落在最近发展区：<b>点拨一下就能懂</b>，太浅太深都不要"),
 ("03", "懂你", "读你的记忆与近况，从你<b>聊过的事往外延伸</b>"),
 ("04", "逼你思考", "案例、反问、跨学科联想，<b>不直接给结论</b>"),
 ("05", "可查可验", "附真实来源、篇末 3 题自测、避开讲过的内容"),
]
STATS = [("20", "天", "作者连续使用"), ("20", "篇", "每天定时推送一篇"), ("3", "题", "篇末检验是否真懂"), ("100", "%", "附可核实参考文献")]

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
.grain{position:absolute;inset:0;pointer-events:none;opacity:.45;mix-blend-mode:multiply;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='240' height='240' filter='url(%23n)' opacity='0.22'/></svg>")}
.kick{font-family:'NSans';font-weight:500;font-size:21px;letter-spacing:.26em}
.by{font-family:'NSans';font-weight:500;font-size:22px;letter-spacing:.06em}
.h-mark{font-family:'NSerif';font-weight:700}
"""

def rows_simple(prefix="", rowcls="row"):
    return "".join(f'<div class="{rowcls}"><span class="no">{n}</span><span class="label">{l}</span><span class="desc">{d}</span></div>' for n,l,d in ROWS)
def stats_simple(cls="st"):
    return "".join(f'<div class="{cls}"><div class="num">{n}<small>{u}</small></div><div class="cap">{c}</div></div>' for n,u,c in STATS)

SHEETS = []

# ============ 01 暖纸卡片 ============
SHEETS.append(("暖纸卡片", """
#s01{background:radial-gradient(760px 520px at 100% -6%,rgba(232,108,58,.16),rgba(232,108,58,0) 62%),radial-gradient(640px 520px at -8% 104%,rgba(226,160,92,.2),rgba(226,160,92,0) 64%),#F5EEE3;color:#241C15}
#s01 .w{position:absolute;inset:0;padding:50px 48px 44px;display:flex;flex-direction:column}
#s01 .tb{display:flex;justify-content:space-between;align-items:center}
#s01 .tb .k{display:flex;align-items:center;gap:12px}
#s01 .dot{width:12px;height:12px;border-radius:3px;background:#D2481D}
#s01 .kick{color:#9B8B79}
#s01 .by{color:#9B8B79}
#s01 h1{font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.32;margin-top:18px;color:#211913}
#s01 h1 .em{color:#D2481D}
#s01 .card{margin-top:20px;background:#FFFCF6;border:1px solid rgba(72,48,22,.08);border-radius:28px;padding:32px 42px 34px;box-shadow:0 22px 46px rgba(96,52,18,.09)}
#s01 .ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
#s01 .tag{display:flex;align-items:center;gap:12px}
#s01 .tag i{width:26px;height:2px;background:#D2481D}
#s01 .tag b{font-size:21px;letter-spacing:.18em;color:#D2481D}
#s01 .tag span{font-family:'NSerif';font-weight:500;font-size:25px;color:#4A3B2D}
#s01 .meta{font-size:19px;letter-spacing:.06em;color:#ABA092}
#s01 .q{font-family:'NSerif';font-weight:500;font-size:28.5px;line-height:1.76;color:#2C241C;text-align:justify}
#s01 .hl{font-weight:700;color:#C8421A;background:linear-gradient(180deg,rgba(0,0,0,0) 60%,rgba(232,96,44,.22) 60%);padding:0 2px}
#s01 .panel{margin-top:18px;flex:1;background:linear-gradient(155deg,#261E18,#1B1511);border-radius:28px;padding:28px 42px 30px;color:#F6EEE2;display:flex;flex-direction:column;justify-content:space-between}
#s01 .ph{display:flex;justify-content:space-between;align-items:baseline}
#s01 .ph h2{font-family:'NSerif';font-weight:700;font-size:34px;color:#FFF7EC;letter-spacing:.04em}
#s01 .ph span{font-size:18px;letter-spacing:.24em;color:rgba(246,222,200,.42)}
#s01 .row{display:flex;align-items:baseline;padding:11px 0;border-top:1px solid rgba(255,236,216,.1)}
#s01 .row:nth-child(1){border-top:none}
#s01 .no{width:54px;font-family:'NSerif';font-weight:700;font-size:22px;color:#F0713E}
#s01 .label{width:168px;font-family:'NSerif';font-weight:700;font-size:31px;color:#FDF4E7}
#s01 .desc{font-size:25px;color:rgba(248,236,220,.68)}
#s01 .desc b{color:#FFD9BF;font-weight:500}
#s01 .stats{display:flex;padding-top:16px;border-top:1px solid rgba(255,236,216,.14)}
#s01 .st{flex:1;padding-left:22px;border-left:2px solid rgba(240,113,62,.55)}
#s01 .st:nth-child(1){padding-left:0;border-left:none}
#s01 .num{font-family:'NSerif';font-weight:700;font-size:36px;color:#F0713E}
#s01 .num small{font-size:20px;color:#FFB290;margin-left:4px}
#s01 .cap{font-size:19px;color:rgba(248,236,220,.55);margin-top:2px}
""", f"""
<section class="pg" id="s01"><div class="grain"></div><div class="w">
<div class="tb"><div class="k"><span class="dot"></span><span class="kick">PROMPT STUDY&nbsp;03</span></div><div class="by">职场提示词专家</div></div>
<h1>让 AI 每天主动<br>打破我的<span class="em">认知盲区</span></h1>
<div class="card"><div class="ch"><div class="tag"><i></i><b>PROMPT</b><span>提示词原文</span></div><div class="meta">一字未改 · 共 218 字</div></div>
<div class="q">{prompt()}</div></div>
<div class="panel"><div class="ph"><h2>它其实在替你干 5 件事</h2><span>WHAT IT DOES</span></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div></div>
</div></section>"""))

# ============ 02 落日渐变分屏 ============
SHEETS.append(("落日分屏", """
#s02{background:#FFF8EF}
#s02 .top{position:absolute;left:0;top:0;width:1080px;height:790px;padding:50px 56px 0;background:linear-gradient(158deg,#FF9C57 0%,#EC5A26 55%,#C93A16 100%);color:#FFF6EC}
#s02 .tb{display:flex;justify-content:space-between;align-items:center}
#s02 .kick{color:rgba(255,240,225,.78)}
#s02 .by{color:rgba(255,240,225,.78)}
#s02 h1{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.3;margin-top:20px;color:#FFFBF5}
#s02 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.74;color:rgba(255,249,240,.94);text-align:justify}
#s02 .hl{font-weight:700;color:#FFE0AE;border-bottom:2px solid rgba(255,224,174,.55)}
#s02 .bottom{position:absolute;left:0;top:752px;width:1080px;height:688px;background:#FFF8EF;border-radius:38px 38px 0 0;padding:48px 56px 40px;display:flex;flex-direction:column}
#s02 .bh{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px}
#s02 .bh h2{font-family:'NSerif';font-weight:700;font-size:36px;color:#2A1C12;letter-spacing:.03em}
#s02 .bh span{font-size:18px;letter-spacing:.22em;color:#C2AF9B}
#s02 .row{display:flex;align-items:baseline;padding:12px 0;border-bottom:1px solid #EFE3D4}
#s02 .no{width:56px;font-family:'NSerif';font-weight:700;font-size:23px;color:#E05425}
#s02 .label{width:172px;font-family:'NSerif';font-weight:700;font-size:31px;color:#2A1C12}
#s02 .desc{font-size:25px;color:rgba(42,28,18,.70)}
#s02 .desc b{color:#C8421A;font-weight:500}
#s02 .stats{display:flex;margin-top:auto;padding-top:20px}
#s02 .st{flex:1}
#s02 .num{font-family:'NSerif';font-weight:700;font-size:40px;color:#D9491D}
#s02 .num small{font-size:20px;color:#D9491D;margin-left:3px}
#s02 .cap{font-size:19px;color:#9A8774;margin-top:2px}
""", f"""
<section class="pg" id="s02">
<div class="top"><div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="q">{prompt()}</div></div>
<div class="bottom"><div class="bh"><h2>它其实在替你干 5 件事</h2><span>WHAT IT DOES</span></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div></div>
</section>"""))

# ============ 03 深夜巨型引号 ============
SHEETS.append(("深夜引号", """
#s03{background:#13110F;color:#F2E8D8}
#s03 .bigq{position:absolute;left:18px;top:120px;font-family:'NSerif';font-weight:700;font-size:760px;line-height:1;color:rgba(240,138,75,.09);pointer-events:none}
#s03 .w{position:absolute;inset:0;padding:56px 64px 50px;display:flex;flex-direction:column}
#s03 .tb{display:flex;justify-content:space-between;align-items:center;position:relative}
#s03 .kick{color:#F08A4B}
#s03 .by{color:rgba(242,232,216,.5)}
#s03 h1{font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.3;margin-top:22px;color:#FBF3E6;position:relative}
#s03 .q{position:relative;margin-top:28px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.84;color:#E8DAC7;text-align:justify}
#s03 .hl{font-weight:700;color:#FFA76B;border-bottom:2px solid rgba(255,167,107,.4)}
#s03 .rule{margin-top:28px;height:1px;background:rgba(255,236,214,.16)}
#s03 .rows{position:relative;margin-top:16px}
#s03 .row{display:flex;align-items:baseline;padding:11px 0}
#s03 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:21px;color:#F08A4B}
#s03 .label{width:165px;font-family:'NSerif';font-weight:700;font-size:30px;color:#FBF3E6}
#s03 .desc{font-size:24px;color:rgba(242,232,216,.62)}
#s03 .desc b{color:#FFC59B;font-weight:500}
#s03 .stats{margin-top:auto;display:flex;gap:40px;padding-top:22px;border-top:1px solid rgba(255,236,214,.16);position:relative}
#s03 .st{display:flex;align-items:baseline;gap:12px}
#s03 .num{font-family:'NSerif';font-weight:700;font-size:34px;color:#F08A4B}
#s03 .num small{font-size:19px;margin-left:2px}
#s03 .cap{font-size:20px;color:rgba(242,232,216,.55)}
""", f"""
<section class="pg" id="s03"><div class="bigq">“</div><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="q">{prompt()}</div>
<div class="rule"></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 04 对开双栏 ============
SHEETS.append(("对开双栏", """
#s04{background:#F3ECE1;display:flex}
#s04 .L{width:566px;height:1440px;padding:52px 42px 48px;display:flex;flex-direction:column;border-right:1px solid rgba(40,26,12,.14)}
#s04 .kick{color:#B0562B}
#s04 .by{display:none}
#s04 h1{font-family:'NSerif';font-weight:700;font-size:54px;line-height:1.32;margin-top:22px;color:#221912}
#s04 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:26.5px;line-height:1.8;color:#33281F;text-align:justify}
#s04 .hl{font-weight:700;color:#C4441B;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#s04 .stats{margin-top:auto;padding-top:22px;border-top:2px solid #221912}
#s04 .st{display:flex;align-items:baseline;gap:14px;padding:9px 0}
#s04 .num{font-family:'NSerif';font-weight:700;font-size:34px;color:#C4441B;width:110px}
#s04 .num small{font-size:19px;margin-left:2px}
#s04 .cap{font-size:20px;color:#8B7A68}
#s04 .R{width:514px;height:1440px;background:#211A14;color:#F5EBDB;padding:52px 40px 46px;display:flex;flex-direction:column}
#s04 .R .lab{font-size:18px;letter-spacing:.24em;color:rgba(245,235,219,.45)}
#s04 .R h2{font-family:'NSerif';font-weight:700;font-size:34px;line-height:1.35;color:#FDF6EA;margin-top:12px}
#s04 .row{padding:16px 0;border-bottom:1px solid rgba(255,235,212,.12)}
#s04 .rh{display:flex;align-items:baseline;gap:14px}
#s04 .no{font-family:'NSerif';font-weight:700;font-size:20px;color:#F08A4B}
#s04 .label{font-family:'NSerif';font-weight:700;font-size:29px;color:#FDF6EA}
#s04 .desc{margin-top:7px;font-size:22px;line-height:1.55;color:rgba(245,235,219,.64)}
#s04 .desc b{color:#FFC59B;font-weight:500}
#s04 .end{margin-top:auto;font-family:'NSerif';font-weight:700;font-size:25px;line-height:1.7;color:#F08A4B;padding-top:18px;border-top:2px solid #F08A4B}
""", f"""
<section class="pg" id="s04">
<div class="L"><span class="kick">PROMPT STUDY&nbsp;03</span>
<h1>让 AI 每天<br>主动打破我的<br>认知盲区</h1>
<div class="q">{prompt()}</div>
<div class="stats">{"".join(f'<div class="st"><div class="num">{n}<small>{u}</small></div><div class="cap">{c}</div></div>' for n,u,c in STATS)}</div></div>
<div class="R"><span class="lab">WHAT IT DOES</span><h2>它其实在替你干 5 件事</h2>
<div class="rows">{"".join(f'<div class="row"><div class="rh"><span class="no">{n}</span><span class="label">{l}</span></div><div class="desc">{d}</div></div>' for n,l,d in ROWS)}</div>
<div class="end">提示词的本质<br>定规则 · 定标准 · 定验收</div></div>
</section>"""))

# ============ 05 瑞士白网格 ============
SHEETS.append(("瑞士网格", """
#s05{background:#FFFFFF;color:#111}
#s05 .w{position:absolute;inset:0;padding:60px 64px 54px;display:flex;flex-direction:column}
#s05 .tb{display:flex;justify-content:space-between;border-bottom:2px solid #111;padding-bottom:16px}
#s05 .kick{color:#111}
#s05 .by{color:#111}
#s05 h1{font-family:'NSans';font-weight:700;font-size:88px;line-height:1.16;letter-spacing:-.01em;margin-top:34px;color:#111}
#s05 h1 .em{color:#E5352B}
#s05 .qbox{display:flex;gap:26px;margin-top:32px}
#s05 .qbox .bar{width:8px;flex:none;background:#E5352B}
#s05 .q{font-family:'NSans';font-weight:400;font-size:28px;line-height:1.78;color:#1B1B1B;text-align:justify}
#s05 .hl{font-weight:700;color:#111;background:#FFE0DB;padding:0 2px;box-decoration-break:clone}
#s05 .rows{margin-top:34px;border-top:2px solid #111}
#s05 .row{display:flex;align-items:baseline;padding:13px 0;border-bottom:1px solid rgba(17,17,17,.16)}
#s05 .no{width:70px;font-family:'NSans';font-weight:700;font-size:22px;color:#E5352B}
#s05 .label{width:200px;font-family:'NSans';font-weight:700;font-size:29px;color:#111}
#s05 .desc{font-size:24px;color:rgba(17,17,17,.62)}
#s05 .desc b{color:#111;font-weight:700}
#s05 .stats{margin-top:auto;display:flex;border-top:2px solid #111;padding-top:16px}
#s05 .st{flex:1;border-left:1px solid rgba(17,17,17,.2);padding-left:20px}
#s05 .st:nth-child(1){border-left:none;padding-left:0}
#s05 .num{font-family:'NSans';font-weight:700;font-size:50px;color:#111;line-height:1}
#s05 .num small{font-size:20px;margin-left:3px;color:#E5352B}
#s05 .cap{font-size:19px;color:rgba(17,17,17,.55);margin-top:6px}
""", f"""
<section class="pg" id="s05"><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY 03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的<span class="em">认知盲区</span></h1>
<div class="qbox"><div class="bar"></div><div class="q">{prompt()}</div></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 06 手账便签 ============
SHEETS.append(("手账便签", """
#s06{background:#FDF9EE}
#s06 .lines{position:absolute;inset:0;background-image:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 45px,rgba(74,120,160,.16) 45px 46px);background-position:0 140px}
#s06 .hl-line{position:absolute;left:120px;top:0;bottom:0;width:2px;background:rgba(226,90,70,.35)}
#s06 .w{position:absolute;inset:0;padding:40px 44px 40px 118px;display:flex;flex-direction:column}
#s06 .tb{display:flex;justify-content:space-between;align-items:center}
#s06 .kick{font-family:'STKaiti','KaiTi',serif;color:#3B5B7E;letter-spacing:.1em;font-size:23px}
#s06 .by{font-family:'STKaiti','KaiTi',serif;color:#3B5B7E;font-size:23px}
#s06 h1{font-family:'STKaiti','KaiTi','NSerif',serif;font-weight:700;font-size:62px;line-height:1.3;color:#26374A;margin-top:16px}
#s06 h1 em{font-style:normal;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(255,196,90,.75) 62%);padding:0 4px}
#s06 .note{position:relative;margin-top:20px;background:#FFFDF5;border:1px solid rgba(70,100,60,.18);border-radius:4px;padding:26px 30px 24px;box-shadow:0 14px 26px rgba(120,100,60,.16);transform:rotate(-1.1deg)}
#s06 .note .tape{position:absolute;left:50%;top:-15px;width:170px;height:32px;margin-left:-85px;background:rgba(246,176,92,.72);transform:rotate(2deg);box-shadow:0 2px 4px rgba(0,0,0,.06)}
#s06 .note .tt{font-family:'STKaiti','KaiTi',serif;font-size:23px;color:#8A6A42;margin-bottom:8px}
#s06 .q{font-family:'STKaiti','KaiTi',serif;font-size:28px;line-height:1.74;color:#2B2E33;text-align:justify}
#s06 .hl{background:linear-gradient(180deg,rgba(0,0,0,0) 58%,rgba(255,190,80,.62) 58%);font-weight:700;color:#1E3350}
#s06 .rows{margin-top:20px}
#s06 .row{display:flex;align-items:baseline;padding:8px 0}
#s06 .no{font-family:'STKaiti','KaiTi',serif;font-size:25px;color:#C25A2E;width:64px;flex:none}
#s06 .label{font-family:'STKaiti','KaiTi',serif;font-weight:700;font-size:31px;color:#26374A;width:160px;flex:none}
#s06 .desc{font-family:'STKaiti','KaiTi',serif;font-size:25px;color:#3A3F45}
#s06 .desc b{color:#C2451B;font-weight:700}
#s06 .stats{margin-top:auto;display:flex;gap:18px}
#s06 .st{background:#FFF3D6;border:1px solid rgba(190,140,60,.35);padding:12px 22px;border-radius:10px;box-shadow:0 6px 0 rgba(190,140,60,.18)}
#s06 .st:nth-child(2){background:#E9F1E6;border-color:rgba(90,140,90,.35);transform:rotate(1.4deg)}
#s06 .st:nth-child(4){transform:rotate(-1.2deg)}
#s06 .num{font-family:'STKaiti','KaiTi',serif;font-weight:700;font-size:36px;color:#B4501F}
#s06 .num small{font-size:20px;margin-left:2px}
#s06 .cap{font-family:'STKaiti','KaiTi',serif;font-size:19px;color:#6B5A42}
""", f"""
<section class="pg" id="s06"><div class="lines"></div><div class="hl-line"></div><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY 03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的<em>认知盲区</em></h1>
<div class="note"><span class="tape"></span><div class="tt">— 提示词原文 · 抄了 218 字 —</div><div class="q">{prompt()}</div></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 07 对话气泡 ============
SHEETS.append(("对话气泡", """
#s07{background:#F1EDE6;color:#1E1B17}
#s07 .w{position:absolute;inset:0;padding:42px 44px 38px;display:flex;flex-direction:column}
#s07 .bar{display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:1px solid rgba(30,27,23,.1)}
#s07 .bar b{font-size:22px;font-weight:700;letter-spacing:.04em}
#s07 .bar span{font-size:19px;color:#9A9083;letter-spacing:.08em}
#s07 h1{font-family:'NSerif';font-weight:700;font-size:48px;line-height:1.34;margin-top:22px;color:#1E1B17}
#s07 h1 em{font-style:normal;color:#D2481D}
#s07 .u{align-self:flex-end;margin-top:22px;max-width:910px;background:#26221D;color:#F6EEE1;border-radius:26px 26px 6px 26px;padding:26px 30px;box-shadow:0 16px 30px rgba(40,28,14,.18)}
#s07 .u .who{font-size:18px;letter-spacing:.12em;color:rgba(246,238,225,.45);margin-bottom:10px}
#s07 .u p{font-family:'NSerif';font-weight:500;font-size:25px;line-height:1.7;text-align:justify}
#s07 .u .hl{color:#FFB07A;font-weight:700}
#s07 .a{margin-top:22px;background:#FFFDF8;border:1px solid rgba(60,40,20,.08);border-radius:26px 26px 26px 6px;padding:26px 30px 24px;box-shadow:0 16px 30px rgba(60,40,20,.08);flex:1;display:flex;flex-direction:column}
#s07 .a h2{font-family:'NSerif';font-weight:700;font-size:30px;color:#221B14}
#s07 .rows{margin-top:10px}
#s07 .row{display:flex;align-items:baseline;padding:10px 0;border-top:1px dashed rgba(40,30,20,.14)}
#s07 .row:nth-child(1){border-top:none}
#s07 .no{width:50px;font-family:'NSerif';font-weight:700;font-size:21px;color:#D2481D}
#s07 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:28px;color:#221B14}
#s07 .desc{font-size:24px;color:rgba(34,27,20,.66)}
#s07 .desc b{color:#B5401A;font-weight:500}
#s07 .tags{margin-top:auto;display:flex;gap:12px;padding-top:14px}
#s07 .tg{background:#F4EBDD;border-radius:999px;padding:9px 20px;font-size:21px;color:#5A4A38}
#s07 .tg b{color:#C2451B;font-weight:700;margin-right:4px}
#s07 .foot{margin-top:14px;font-size:18px;color:#A0968A;letter-spacing:.06em;text-align:center}
""", f"""
<section class="pg" id="s07"><div class="w">
<div class="bar"><b>和 AI 的一段真实对话</b><span>PROMPT STUDY 03</span></div>
<h1>让 AI 每天主动<br>打破我的<em>认知盲区</em></h1>
<div class="u"><div class="who">我 · 发出的提示词</div><p>{prompt()}</p></div>
<div class="a"><h2>收到，这条提示词其实在替你干 5 件事 ↓</h2>
<div class="rows">{rows_simple()}</div>
<div class="tags">{"".join(f'<div class="tg"><b>{n}{u}</b>{c}</div>' for n,u,c in STATS)}</div></div>
<div class="foot">真实对话整理 · 职场提示词专家</div>
</div></section>"""))

# ============ 08 亮黄大字报 ============
SHEETS.append(("亮黄大字报", """
#s08{background:#FFD540;color:#141210}
#s08 .w{position:absolute;inset:0;padding:44px 48px 40px;display:flex;flex-direction:column}
#s08 .tb{display:flex;justify-content:space-between;align-items:center}
#s08 .kick{color:#141210}
#s08 .by{color:#141210}
#s08 h1{font-family:'NSans';font-weight:700;font-size:84px;line-height:1.14;margin-top:18px;letter-spacing:-.01em}
#s08 .card{margin-top:22px;background:#FFFDF7;border:3px solid #141210;border-radius:6px;padding:26px 32px;box-shadow:10px 10px 0 #141210}
#s08 .ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
#s08 .ch b{font-size:21px;letter-spacing:.16em;color:#141210}
#s08 .ch span{font-size:19px;color:#7A7263}
#s08 .q{font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.72;color:#1B1814;text-align:justify}
#s08 .hl{font-weight:700;background:#FFD540;color:#141210;padding:0 2px;box-decoration-break:clone}
#s08 .blk{margin-top:22px;flex:1;background:#141210;color:#F7F1E3;border-radius:14px;padding:26px 32px;display:flex;flex-direction:column;justify-content:space-between}
#s08 .row{display:flex;align-items:baseline;padding:11px 0;border-top:1px solid rgba(255,255,255,.12)}
#s08 .row:nth-child(1){border-top:none}
#s08 .no{width:48px;font-family:'NSans';font-weight:700;font-size:21px;color:#FFD540}
#s08 .label{width:156px;font-family:'NSans';font-weight:700;font-size:29px;color:#FFF9EA}
#s08 .desc{font-size:23px;color:rgba(247,241,227,.68)}
#s08 .desc b{color:#FFD540;font-weight:700}
#s08 .stats{display:flex;padding-top:16px;border-top:1px solid rgba(255,255,255,.16)}
#s08 .st{flex:1}
#s08 .num{font-family:'NSans';font-weight:700;font-size:36px;color:#FFD540}
#s08 .num small{font-size:19px;margin-left:2px}
#s08 .cap{font-size:18px;color:rgba(247,241,227,.55);margin-top:2px}
""", f"""
<section class="pg" id="s08"><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="card"><div class="ch"><b>PROMPT · 原文 218 字</b><span>一字未改</span></div><div class="q">{prompt()}</div></div>
<div class="blk"><div class="rows">{rows_simple()}</div><div class="stats">{stats_simple()}</div></div>
</div></section>"""))

# ============ 09 目录页 ============
SHEETS.append(("目录页", """
#s09{background:#F6F1E8;color:#1D1711;display:flex}
#s09 .side{width:118px;height:1440px;background:#1D1711;color:#F6EFE2;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:46px 0}
#s09 .side .rot{writing-mode:vertical-rl;font-family:'NSans';font-weight:500;font-size:22px;letter-spacing:.44em;color:rgba(246,239,226,.72)}
#s09 .side .no{font-family:'NSerif';font-weight:700;font-size:54px;color:#F0713E;letter-spacing:0}
#s09 .main{flex:1;height:1440px;padding:50px 52px 44px;display:flex;flex-direction:column}
#s09 .tb{display:flex;justify-content:space-between;align-items:center}
#s09 .kick{color:#9B8B79}
#s09 .by{color:#9B8B79}
#s09 .qlabel{margin-top:26px;display:flex;align-items:center;gap:12px}
#s09 .qlabel i{width:22px;height:2px;background:#D2481D}
#s09 .qlabel b{font-size:20px;letter-spacing:.18em;color:#D2481D}
#s09 .holine{margin-top:6px;font-family:'NSerif';font-weight:700;font-size:46px;line-height:1.3;color:#1D1711}
#s09 .holine em{font-style:normal;color:#D2481D}
#s09 .q{margin-top:16px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.76;color:#332A20;text-align:justify}
#s09 .hl{font-weight:700;color:#C4441B;background:linear-gradient(180deg,rgba(0,0,0,0) 60%,rgba(232,96,44,.2) 60%)}
#s09 .toc-h{margin-top:26px;padding-top:16px;border-top:2px solid #1D1711;display:flex;justify-content:space-between;align-items:baseline}
#s09 .toc-h b{font-family:'NSerif';font-weight:700;font-size:30px;color:#1D1711;letter-spacing:.04em}
#s09 .toc-h span{font-size:18px;letter-spacing:.2em;color:#A2937F}
#s09 .item{display:flex;align-items:baseline;padding:13px 0;border-bottom:1px dotted rgba(29,23,17,.28)}
#s09 .no{width:66px;font-family:'NSerif';font-weight:700;font-size:40px;color:#D2481D;line-height:1}
#s09 .label{width:168px;font-family:'NSerif';font-weight:700;font-size:29px;color:#1D1711}
#s09 .desc{font-size:23px;color:rgba(29,23,17,.64)}
#s09 .desc b{color:#1D1711;font-weight:500}
#s09 .stats{margin-top:auto;display:flex;padding-top:20px;border-top:2px solid #1D1711}
#s09 .st{flex:1}
#s09 .num{font-family:'NSerif';font-weight:700;font-size:36px;color:#1D1711}
#s09 .num small{font-size:19px;color:#D2481D;margin-left:3px}
#s09 .cap{font-size:18px;color:#9B8B79;margin-top:2px}
""", f"""
<section class="pg" id="s09"><div class="side"><span class="rot">PROMPT STUDY · 职场提示词专家</span><span class="no">03</span></div>
<div class="main"><div class="tb"><span class="kick">PROMPT STUDY 03</span><span class="by">一本关于提示词的读物</span></div>
<div class="qlabel"><i></i><b>PROMPT · 原文</b></div>
<h1 class="holine">让 AI 每天主动<br>打破我的<em>认知盲区</em></h1>
<div class="q">{prompt()}</div>
<div class="toc-h"><b>目录 · 它其实在替你干 5 件事</b><span>CONTENTS</span></div>
<div class="items">{"".join(f'<div class="item"><span class="no">{n}</span><span class="label">{l}</span><span class="desc">{d}</span></div>' for n,l,d in ROWS)}</div>
<div class="stats">{stats_simple()}</div></div>
</section>"""))

# ============ 10 电影字幕 ============
SHEETS.append(("电影字幕", """
#s10{background:#0B0B0B;color:#EFE7DA}
#s10 .frame{position:absolute;inset:32px;border:1px solid rgba(255,255,255,.22);border-radius:2px}
#s10 .w{position:absolute;inset:32px;padding:64px 70px;display:flex;flex-direction:column;justify-content:center;text-align:center}
#s10 .kick{color:rgba(239,231,218,.5);letter-spacing:.34em}
#s10 h1{font-family:'NSerif';font-weight:700;font-size:56px;line-height:1.34;margin-top:18px;color:#F8F1E4}
#s10 .q{margin-top:32px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.92;color:#E6DCCB;text-align:center}
#s10 .hl{color:#FFB454;font-weight:700}
#s10 .chips{margin-top:34px;display:flex;justify-content:center;gap:12px;flex-wrap:wrap}
#s10 .chip{border:1px solid rgba(255,180,84,.5);border-radius:999px;padding:10px 22px;font-size:22px;color:#FFCF8F}
#s10 .chip b{font-family:'NSerif';font-weight:700;margin-right:8px;color:#FFB454}
#s10 .stats{margin-top:36px;display:flex;justify-content:center;gap:56px}
#s10 .st{text-align:center}
#s10 .num{font-family:'NSerif';font-weight:700;font-size:38px;color:#FFB454}
#s10 .num small{font-size:19px;margin-left:2px}
#s10 .cap{font-size:18px;color:rgba(239,231,218,.48);margin-top:4px;letter-spacing:.06em}
""", f"""
<section class="pg" id="s10"><div class="frame"></div><div class="w">
<span class="kick">PROMPT STUDY&nbsp;03</span>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="q">{prompt()}</div>
<div class="chips">{"".join(f'<div class="chip"><b>{n}</b>{l}</div>' for n,l,d in ROWS)}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 11 蓝紫玻璃卡片 ============
SHEETS.append(("蓝紫玻璃", """
#s11{background:radial-gradient(720px 620px at 88% 4%,rgba(129,140,248,.55),rgba(129,140,248,0) 62%),radial-gradient(700px 660px at 4% 92%,rgba(192,132,252,.45),rgba(192,132,252,0) 60%),linear-gradient(160deg,#14123A 0%,#1E1B4B 46%,#312E81 100%);color:#EEF0FF}
#s11 .w{position:absolute;inset:0;padding:50px 50px 46px;display:flex;flex-direction:column}
#s11 .tb{display:flex;justify-content:space-between;align-items:center}
#s11 .kick{color:#A5B4FC}
#s11 .by{color:rgba(238,240,255,.62)}
#s11 h1{font-family:'NSans';font-weight:700;font-size:60px;line-height:1.3;margin-top:20px;color:#FFFFFF}
#s11 .glass{margin-top:22px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.22);border-radius:28px;padding:30px 36px;box-shadow:0 24px 50px rgba(8,8,40,.4);backdrop-filter:blur(10px)}
#s11 .ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
#s11 .ch b{font-size:20px;letter-spacing:.2em;color:#C7D2FE}
#s11 .ch span{font-size:19px;color:rgba(238,240,255,.55)}
#s11 .q{font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.76;color:rgba(245,246,255,.94);text-align:justify}
#s11 .hl{font-weight:700;color:#FDE68A;border-bottom:2px solid rgba(253,230,138,.5)}
#s11 .rows{margin-top:20px;display:flex;flex-direction:column;gap:10px}
#s11 .row{display:flex;align-items:baseline;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:14px 24px}
#s11 .no{width:48px;font-family:'NSans';font-weight:700;font-size:20px;color:#93C5FD}
#s11 .label{width:150px;font-family:'NSans';font-weight:700;font-size:27px;color:#FFFFFF}
#s11 .desc{font-size:23px;color:rgba(238,240,255,.72)}
#s11 .desc b{color:#FDE68A;font-weight:500}
#s11 .stats{margin-top:auto;display:flex;padding-top:16px}
#s11 .st{flex:1;text-align:center}
#s11 .num{font-family:'NSans';font-weight:700;font-size:38px;color:#C7D2FE}
#s11 .num small{font-size:19px;margin-left:2px;color:#A5B4FC}
#s11 .cap{font-size:18px;color:rgba(238,240,255,.55);margin-top:2px}
""", f"""
<section class="pg" id="s11"><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="glass"><div class="ch"><b>PROMPT · 原文</b><span>一字未改 · 218 字</span></div><div class="q">{prompt()}</div></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 12 学术论文 ============
SHEETS.append(("学术论文", """
#s12{background:#FBF8F1;color:#26221C}
#s12 .w{position:absolute;inset:0;padding:54px 74px 44px;display:flex;flex-direction:column}
#s12 .top{text-align:center}
#s12 .kick{display:block;color:#8A7A66;letter-spacing:.34em;font-size:19px}
#s12 h1{font-family:'NSerif';font-weight:700;font-size:46px;line-height:1.38;margin-top:14px;color:#1E1A15}
#s12 .au{margin-top:10px;font-family:'NSerif';font-size:21px;color:#6C6154;letter-spacing:.08em}
#s12 .dbl{margin-top:16px;height:5px;border-top:1px solid #26221C;border-bottom:1px solid #26221C}
#s12 .sec{margin-top:22px;display:flex;align-items:baseline;gap:12px}
#s12 .sec b{font-family:'NSerif';font-weight:700;font-size:23px;letter-spacing:.1em;color:#26221C}
#s12 .sec span{font-size:18px;letter-spacing:.2em;color:#A89A85}
#s12 .abs{margin-top:12px;padding-left:26px;border-left:3px solid #9C6B3F}
#s12 .q{font-family:'NSerif';font-weight:500;font-size:26px;line-height:1.8;color:#2C2720;text-align:justify;column-count:2;column-gap:44px}
#s12 .hl{font-weight:700;color:#8F4A1E;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(200,130,70,.22) 62%)}
#s12 .sec2{margin-top:26px}
#s12 .row{display:flex;align-items:baseline;padding:10px 0;border-bottom:1px solid rgba(38,34,28,.14)}
#s12 .no{width:66px;font-family:'NSerif';font-weight:700;font-size:22px;color:#8F4A1E}
#s12 .label{width:168px;font-family:'NSerif';font-weight:700;font-size:27px;color:#221E18}
#s12 .desc{font-size:23px;color:rgba(38,34,28,.66)}
#s12 .desc b{font-weight:700;color:#221E18}
#s12 .kw{margin-top:26px;font-size:20px;color:#6C6154;letter-spacing:.04em}
#s12 .kw b{font-family:'NSerif';font-weight:700;color:#8F4A1E;margin-right:10px}
#s12 .stats{margin-top:auto;padding-top:18px;border-top:1px solid #26221C;display:flex;justify-content:space-between;align-items:baseline}
#s12 .st{display:flex;align-items:baseline;gap:8px}
#s12 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#8F4A1E}
#s12 .num small{font-size:18px}
#s12 .cap{font-size:19px;color:#6C6154}
""", f"""
<section class="pg" id="s12"><div class="w">
<div class="top"><span class="kick">PROMPT STUDY · NO.03</span>
<h1>让 AI 每天主动打破我的认知盲区</h1>
<div class="au">职场提示词专家 · 一条提示词的文本分析</div><div class="dbl"></div></div>
<div class="sec"><b>摘要</b><span>ABSTRACT / 提示词原文 · 218 字</span></div>
<div class="abs"><div class="q">{prompt()}</div></div>
<div class="sec sec2"><b>一、它在做什么</b><span>WHAT IT DOES</span></div>
<div class="rows">{rows_simple()}</div>
<div class="kw"><b>关键词</b>最近发展区 · 认知盲区 · 任务设计 · 提示词工程</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 13 Bento 网格 ============
SHEETS.append(("Bento 网格", """
#s13{background:#F2EEE7;color:#1D1711}
#s13 .w{position:absolute;inset:0;padding:36px 38px 36px;display:flex;flex-direction:column;gap:14px}
#s13 .tA{background:#1D1711;color:#F8F1E4;border-radius:26px;padding:22px 30px;display:flex;justify-content:space-between;align-items:flex-end;height:178px}
#s13 .tA .k{color:#F0713E}
#s13 .tA h1{font-family:'NSerif';font-weight:700;font-size:52px;line-height:1.26;margin-top:14px;color:#FCF6EB}
#s13 .tA .r{font-size:19px;color:rgba(248,241,228,.5);letter-spacing:.08em;text-align:right}
#s13 .mid{display:flex;gap:14px;height:540px}
#s13 .tB{flex:1;background:#FFFCF6;border:1px solid rgba(60,40,20,.08);border-radius:26px;padding:26px 30px;display:flex;flex-direction:column}
#s13 .tB .lb{display:flex;justify-content:space-between;font-size:19px;letter-spacing:.14em;color:#C2451B;font-weight:700}
#s13 .tB .lb span{color:#B3A695;font-weight:400;letter-spacing:.05em}
#s13 .q{margin-top:12px;font-family:'NSerif';font-weight:500;font-size:25.5px;line-height:1.76;color:#2B241C;text-align:justify}
#s13 .hl{font-weight:700;color:#C8421A;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#s13 .col{width:296px;display:flex;flex-direction:column;gap:14px}
#s13 .tC{background:#E8552A;color:#FFF6EC;border-radius:26px;padding:22px 26px;height:250px;display:flex;flex-direction:column;justify-content:space-between}
#s13 .tC .big{font-family:'NSerif';font-weight:700;font-size:92px;line-height:1}
#s13 .tC .sm{font-size:21px;color:rgba(255,246,236,.85)}
#s13 .tD{flex:1;background:#221B15;color:#F7EFE1;border-radius:26px;padding:22px 26px;display:flex;flex-direction:column}
#s13 .tD .row{display:flex;justify-content:space-between;align-items:baseline;padding:7px 0;border-top:1px solid rgba(255,236,214,.12)}
#s13 .tD .row:nth-child(1){border-top:none}
#s13 .tD .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#F0713E}
#s13 .tD .num small{font-size:17px;margin-left:2px}
#s13 .tD .cap{font-size:18px;color:rgba(247,239,225,.6)}
#s13 .bot{display:flex;gap:14px;flex:1}
#s13 .tE{flex:1;background:#FFFCF6;border:1px solid rgba(60,40,20,.08);border-radius:26px;padding:20px 18px;display:flex;flex-direction:column}
#s13 .tE .no{font-family:'NSerif';font-weight:700;font-size:34px;color:#E8552A}
#s13 .tE .label{font-family:'NSerif';font-weight:700;font-size:28px;color:#1D1711;margin-top:4px}
#s13 .tE .desc{margin-top:8px;font-size:19px;line-height:1.5;color:rgba(29,23,17,.62)}
#s13 .tE .desc b{color:#B5401A;font-weight:500}
""", f"""
<section class="pg" id="s13"><div class="w">
<div class="tA"><div><span class="kick">PROMPT STUDY&nbsp;03</span><h1>让 AI 每天主动<br>打破我的认知盲区</h1></div><div class="r">职场提示词专家<br>218 字 / 5 件事</div></div>
<div class="mid"><div class="tB"><div class="lb">PROMPT 原文<span>一字未改</span></div><div class="q">{prompt()}</div></div>
<div class="col"><div class="tC"><div class="big">218</div><div class="sm">字原文，拆出<br>5 件它偷偷干的事</div></div>
<div class="tD">{"".join(f'<div class="row"><div class="num">{n}<small>{u}</small></div><div class="cap">{c}</div></div>' for n,u,c in STATS)}</div></div></div>
<div class="bot">{"".join(f'<div class="tE"><div class="no">{n}</div><div class="label">{l}</div><div class="desc">{d}</div></div>' for n,l,d in ROWS)}</div>
</div></section>"""))

# ============ 14 红白撞色 ============
SHEETS.append(("红白撞色", """
#s14{background:#FAF6EF;color:#141210}
#s14 .red{position:absolute;left:0;top:0;width:1080px;height:318px;background:#E23A2E;padding:44px 50px 0;color:#FFF7F0}
#s14 .tb{display:flex;justify-content:space-between;align-items:center}
#s14 .kick{color:rgba(255,247,240,.82)}
#s14 .by{color:rgba(255,247,240,.82)}
#s14 h1{font-family:'NSans';font-weight:700;font-size:68px;line-height:1.22;margin-top:16px;color:#FFF9F3}
#s14 .card{position:absolute;left:50px;top:352px;width:980px;background:#FFFDF9;border:3px solid #141210;border-radius:4px;padding:28px 34px;box-shadow:12px 12px 0 rgba(20,18,16,.92)}
#s14 .ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
#s14 .ch b{font-size:21px;letter-spacing:.16em;color:#E23A2E}
#s14 .ch span{font-size:19px;color:#8E8474}
#s14 .q{font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.72;color:#1B1814;text-align:justify}
#s14 .hl{font-weight:700;color:#D32F22;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(226,58,46,.16) 62%)}
#s14 .rows{position:absolute;left:50px;top:888px;width:980px}
#s14 .row{display:flex;align-items:baseline;padding:12px 0;border-bottom:2px solid #141210}
#s14 .no{width:64px;font-family:'NSans';font-weight:700;font-size:26px;color:#E23A2E}
#s14 .label{width:180px;font-family:'NSans';font-weight:700;font-size:31px;color:#141210}
#s14 .desc{font-size:24px;color:rgba(20,18,16,.68)}
#s14 .desc b{color:#D32F22;font-weight:700}
#s14 .stats{position:absolute;left:0;bottom:0;width:1080px;background:#141210;color:#FBF3E7;display:flex;padding:26px 50px 28px}
#s14 .st{flex:1}
#s14 .num{font-family:'NSans';font-weight:700;font-size:38px;color:#FF6A55}
#s14 .num small{font-size:19px;margin-left:2px}
#s14 .cap{font-size:18px;color:rgba(251,243,231,.6);margin-top:2px}
""", f"""
<section class="pg" id="s14">
<div class="red"><div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1></div>
<div class="card"><div class="ch"><b>PROMPT · 原文</b><span>一字未改 · 218 字</span></div><div class="q">{prompt()}</div></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</section>"""))

# ============ 15 时间轴 ============
SHEETS.append(("时间轴", """
#s15{background:#F7F3EC;color:#1F1914}
#s15 .w{position:absolute;inset:0;padding:46px 52px 42px;display:flex;flex-direction:column}
#s15 .tb{display:flex;justify-content:space-between;align-items:center}
#s15 .kick{color:#A08E79}
#s15 .by{color:#A08E79}
#s15 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.3;margin-top:16px;color:#1F1914}
#s15 h1 em{font-style:normal;color:#D2481D}
#s15 .card{margin-top:18px;background:#FFFCF6;border:1px solid rgba(60,40,20,.08);border-radius:22px;padding:24px 32px 26px;box-shadow:0 16px 34px rgba(90,55,20,.08)}
#s15 .ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px}
#s15 .ch b{font-size:20px;letter-spacing:.16em;color:#C2451B}
#s15 .ch span{font-size:19px;color:#A5977F}
#s15 .q{font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.72;color:#2B241C;text-align:justify}
#s15 .hl{font-weight:700;color:#C8421A;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#s15 .tl{flex:1;margin-top:22px;position:relative;padding-left:60px}
#s15 .tl .line{position:absolute;left:19px;top:10px;bottom:10px;width:3px;background:linear-gradient(180deg,#F0713E,#D2481D)}
#s15 .it{position:relative;padding:10px 0 12px}
#s15 .it .dot{position:absolute;left:-51px;top:20px;width:21px;height:21px;border-radius:50%;background:#FFFCF6;border:4px solid #E0562A}
#s15 .ih{display:flex;align-items:baseline;gap:14px}
#s15 .no{font-family:'NSerif';font-weight:700;font-size:22px;color:#E0562A}
#s15 .label{font-family:'NSerif';font-weight:700;font-size:31px;color:#1F1914}
#s15 .desc{margin-top:5px;font-size:24px;color:rgba(31,25,20,.66)}
#s15 .desc b{color:#B5401A;font-weight:500}
#s15 .stats{display:flex;padding-top:18px;border-top:1px solid rgba(31,25,20,.16)}
#s15 .st{flex:1}
#s15 .num{font-family:'NSerif';font-weight:700;font-size:36px;color:#1F1914}
#s15 .num small{font-size:19px;color:#D2481D;margin-left:3px}
#s15 .cap{font-size:18px;color:#9B8B79;margin-top:2px}
""", f"""
<section class="pg" id="s15"><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的<em>认知盲区</em></h1>
<div class="card"><div class="ch"><b>PROMPT · 原文</b><span>一字未改 · 218 字</span></div><div class="q">{prompt()}</div></div>
<div class="tl"><div class="line"></div>{"".join(f'<div class="it"><span class="dot"></span><div class="ih"><span class="no">{n}</span><span class="label">{l}</span></div><div class="desc">{d}</div></div>' for n,l,d in ROWS)}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 16 极简留白 ============
SHEETS.append(("极简留白", """
#s16{background:#FCFBF8;color:#2B2620}
#s16 .n03{position:absolute;right:-30px;top:-90px;font-family:'NSerif';font-weight:700;font-size:560px;line-height:1;color:rgba(43,38,32,.045);letter-spacing:-.04em}
#s16 .w{position:absolute;inset:0;padding:64px 76px 56px;display:flex;flex-direction:column}
#s16 .tb{display:flex;justify-content:space-between;align-items:center}
#s16 .kick{color:#A79B88;letter-spacing:.3em}
#s16 .by{color:#A79B88}
#s16 h1{font-family:'NSerif';font-weight:500;font-size:46px;line-height:1.5;margin-top:74px;color:#2B2620;letter-spacing:.02em}
#s16 h1 em{font-style:normal;color:#D2481D;font-weight:700}
#s16 .q{margin-top:44px;font-family:'NSerif';font-weight:400;font-size:26px;line-height:1.95;color:#4B4339;text-align:justify;max-width:840px}
#s16 .hl{font-weight:700;color:#2B2620;border-bottom:2px solid #EAB79F}
#s16 .rows{margin-top:56px;width:860px}
#s16 .row{display:flex;align-items:baseline;padding:13px 0;border-top:1px solid rgba(43,38,32,.14)}
#s16 .no{width:52px;font-family:'NSerif';font-weight:400;font-size:21px;color:#C2451B}
#s16 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:28px;color:#2B2620}
#s16 .desc{font-size:23px;color:rgba(43,38,32,.62)}
#s16 .desc b{color:#2B2620;font-weight:500}
#s16 .stats{margin-top:auto;display:flex;gap:46px;padding-top:20px;border-top:1px solid rgba(43,38,32,.14)}
#s16 .st{display:flex;align-items:baseline;gap:10px}
#s16 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#2B2620}
#s16 .num small{font-size:18px;color:#C2451B;margin-left:2px}
#s16 .cap{font-size:19px;color:#95897A}
""", f"""
<section class="pg" id="s16"><div class="n03">03</div><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY 03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动打破<br>我的<em>认知盲区</em></h1>
<div class="q">{prompt()}</div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 17 杂志封面 ============
SHEETS.append(("杂志封面", """
#s17{background:#EDE4D5;color:#1B1510}
#s17 .w{position:absolute;inset:0;padding:40px 48px 40px;display:flex;flex-direction:column}
#s17 .mast{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #1B1510;padding-bottom:12px}
#s17 .mast .m{font-family:'NSerif';font-weight:700;font-size:64px;line-height:1;letter-spacing:.04em;color:#1B1510}
#s17 .mast .isl{text-align:right;font-family:'NSans';font-weight:500;font-size:19px;letter-spacing:.14em;color:#6E5F4E;line-height:1.5}
#s17 h1{font-family:'NSerif';font-weight:700;font-size:68px;line-height:1.24;margin-top:22px;color:#1B1510}
#s17 h1 em{font-style:normal;color:#D2481D}
#s17 .dek{margin-top:10px;font-size:23px;letter-spacing:.06em;color:#6E5F4E}
#s17 .card{margin-top:20px;flex:1;background:#FFFCF5;border:1px solid rgba(40,26,12,.16);padding:26px 32px;display:flex;flex-direction:column}
#s17 .ch{display:flex;justify-content:space-between;font-size:19px;letter-spacing:.12em;color:#B0562B;font-weight:700;margin-bottom:10px}
#s17 .ch span{color:#A69886;font-weight:400}
#s17 .q{font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.72;color:#241C14;text-align:justify}
#s17 .hl{font-weight:700;color:#C4441B;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#s17 .cover{margin-top:18px;background:#1B1510;color:#F7EFE1;padding:22px 30px 24px}
#s17 .row{display:flex;align-items:baseline;padding:8px 0;border-top:1px solid rgba(247,239,225,.13)}
#s17 .row:nth-child(1){border-top:none}
#s17 .no{width:48px;font-family:'NSerif';font-weight:700;font-size:20px;color:#F0713E}
#s17 .label{width:152px;font-family:'NSerif';font-weight:700;font-size:27px;color:#FDF5E8}
#s17 .desc{font-size:21px;color:rgba(247,239,225,.62)}
#s17 .desc b{color:#FFC59B;font-weight:500}
#s17 .stats{display:flex;padding-top:14px;margin-top:2px;border-top:1px solid rgba(247,239,225,.2)}
#s17 .st{flex:1}
#s17 .num{font-family:'NSerif';font-weight:700;font-size:28px;color:#F0713E}
#s17 .num small{font-size:17px;margin-left:2px}
#s17 .cap{font-size:16px;color:rgba(247,239,225,.5)}
""", f"""
<section class="pg" id="s17"><div class="w">
<div class="mast"><div class="m">提示词研究</div><div class="isl">PROMPT STUDY<br>ISSUE 03 · 2026</div></div>
<h1>让 AI 每天主动<br>打破我的<em>认知盲区</em></h1>
<div class="dek">封面故事 ｜ 一条 218 字的 Prompt，和它偷偷干的 5 件事</div>
<div class="card"><div class="ch">PROMPT · 原文<span>一字未改</span></div><div class="q">{prompt()}</div></div>
<div class="cover"><div class="rows">{rows_simple()}</div><div class="stats">{stats_simple()}</div></div>
</div></section>"""))

# ============ 18 数据仪表盘 ============
SHEETS.append(("数据面板", """
#s18{background:#0C1A26;color:#E8F1F8}
#s18 .w{position:absolute;inset:0;padding:46px 50px 44px;display:flex;flex-direction:column}
#s18 .tb{display:flex;justify-content:space-between;align-items:center}
#s18 .kick{color:#5AA7D8}
#s18 .by{color:rgba(232,241,248,.5)}
#s18 h1{font-family:'NSans';font-weight:700;font-size:56px;line-height:1.28;margin-top:16px;color:#F6FBFF}
#s18 .card{margin-top:18px;background:rgba(255,255,255,.045);border:1px solid rgba(150,200,240,.18);border-radius:16px;padding:22px 28px}
#s18 .ch{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
#s18 .ch b{font-size:19px;letter-spacing:.16em;color:#5AA7D8}
#s18 .ch span{font-size:18px;color:rgba(232,241,248,.45)}
#s18 .q{font-size:25px;line-height:1.7;color:rgba(232,241,248,.86);text-align:justify}
#s18 .hl{color:#7CC4F2;font-weight:700;border-bottom:1px solid rgba(124,196,242,.5)}
#s18 .panel{margin-top:16px;flex:1;background:rgba(255,255,255,.04);border:1px solid rgba(150,200,240,.16);border-radius:16px;padding:20px 28px;display:flex;flex-direction:column}
#s18 .row{display:flex;align-items:center;padding:12px 0;border-top:1px dashed rgba(150,200,240,.18)}
#s18 .row:nth-child(1){border-top:none}
#s18 .no{width:70px;font-family:'NSans';font-weight:700;font-size:30px;color:#5AA7D8;letter-spacing:.02em}
#s18 .label{width:170px;font-family:'NSans';font-weight:700;font-size:27px;color:#F2FAFF}
#s18 .desc{font-size:23px;color:rgba(232,241,248,.66)}
#s18 .desc b{color:#7CC4F2;font-weight:500}
#s18 .stats{margin-top:auto;display:flex;padding-top:16px;border-top:1px solid rgba(150,200,240,.22)}
#s18 .st{flex:1;border-left:1px solid rgba(150,200,240,.22);padding-left:20px}
#s18 .st:nth-child(1){border-left:none;padding-left:0}
#s18 .num{font-family:'NSans';font-weight:700;font-size:40px;color:#7CC4F2;line-height:1}
#s18 .num small{font-size:18px;margin-left:2px;color:#5AA7D8}
#s18 .cap{font-size:17px;color:rgba(232,241,248,.5);margin-top:6px}
""", f"""
<section class="pg" id="s18"><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的认知盲区</h1>
<div class="card"><div class="ch"><b>INPUT · PROMPT 原文</b><span>218 字 · 一字未改</span></div><div class="q">{prompt()}</div></div>
<div class="panel"><div class="rows">{rows_simple()}</div><div class="stats">{stats_simple()}</div></div>
</div></section>"""))

# ============ 19 卡片阵列（3+2） ============
SHEETS.append(("卡片阵列", """
#s19{background:#F2EEE5;color:#211A12}
#s19 .w{position:absolute;inset:0;padding:44px 46px 42px;display:flex;flex-direction:column}
#s19 .tb{display:flex;justify-content:space-between;align-items:center}
#s19 .kick{color:#A08E79}
#s19 .by{color:#A08E79}
#s19 h1{font-family:'NSerif';font-weight:700;font-size:56px;line-height:1.3;margin-top:14px;text-align:center;color:#211A12}
#s19 h1 em{font-style:normal;color:#D2481D}
#s19 .box{margin-top:26px;background:#FFFDF7;border:2px dashed rgba(150,95,50,.45);border-radius:18px;padding:22px 30px;position:relative}
#s19 .box .lb{position:absolute;left:24px;top:-15px;background:#FFFDF7;padding:0 12px;font-size:19px;letter-spacing:.16em;color:#B0562B;font-weight:700}
#s19 .q{font-family:'NSerif';font-weight:500;font-size:26.5px;line-height:1.72;color:#2B241C;text-align:justify}
#s19 .hl{font-weight:700;color:#C8421A;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#s19 .grid{margin-top:18px;flex:1;display:flex;flex-wrap:wrap;gap:14px;align-content:flex-start}
#s19 .c{width:calc(33.333% - 10px);height:236px;background:#FFFCF6;border:1px solid rgba(60,40,20,.08);border-radius:20px;padding:20px 22px;box-shadow:0 12px 26px rgba(90,55,20,.07);display:flex;flex-direction:column}
#s19 .c:nth-child(4),#s19 .c:nth-child(5){width:calc(50% - 7px);height:226px}
#s19 .no{font-family:'NSerif';font-weight:700;font-size:40px;line-height:1;color:#E0562A}
#s19 .label{font-family:'NSerif';font-weight:700;font-size:28px;color:#211A12;margin-top:12px}
#s19 .desc{margin-top:8px;font-size:20px;line-height:1.55;color:rgba(33,26,18,.65)}
#s19 .desc b{color:#B5401A;font-weight:500}
#s19 .stats{display:flex;padding-top:14px;border-top:1px solid rgba(33,26,18,.16);margin-top:6px}
#s19 .st{flex:1}
#s19 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#211A12}
#s19 .num small{font-size:18px;color:#D2481D;margin-left:2px}
#s19 .cap{font-size:17px;color:#9B8B79}
""", f"""
<section class="pg" id="s19"><div class="w">
<div class="tb"><span class="kick">PROMPT STUDY&nbsp;03</span><span class="by">职场提示词专家</span></div>
<h1>让 AI 每天主动<br>打破我的<em>认知盲区</em></h1>
<div class="box"><span class="lb">PROMPT · 原文</span><div class="q">{prompt()}</div></div>
<div class="grid">{"".join(f'<div class="c"><div class="no">{n}</div><div class="label">{l}</div><div class="desc">{d}</div></div>' for n,l,d in ROWS)}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

# ============ 20 墨绿报纸 ============
SHEETS.append(("墨绿报纸", """
#s20{background:#0E2A22;color:#F1E7D3}
#s20 .w{position:absolute;inset:0;padding:42px 52px 40px;display:flex;flex-direction:column}
#s20 .mast{display:flex;justify-content:space-between;align-items:center;border-top:3px double #F1E7D3;border-bottom:1px solid rgba(241,231,211,.5);padding:12px 0}
#s20 .mast b{font-family:'NSerif';font-weight:700;font-size:26px;letter-spacing:.18em;color:#F1E7D3}
#s20 .mast span{font-size:19px;letter-spacing:.14em;color:rgba(241,231,211,.6)}
#s20 .hero{display:flex;align-items:flex-end;justify-content:space-between;margin-top:16px}
#s20 .hero .big{font-family:'NSerif';font-weight:700;font-size:118px;line-height:.95;color:#E9B44C;letter-spacing:-.01em}
#s20 .hero .big small{font-size:40px;margin-left:8px;letter-spacing:.06em}
#s20 .hero .side{text-align:right;font-size:21px;line-height:1.6;color:rgba(241,231,211,.62);padding-bottom:8px}
#s20 h1{font-family:'NSerif';font-weight:700;font-size:50px;line-height:1.32;margin-top:14px;color:#FBF4E6}
#s20 .card{margin-top:16px;border:1px solid rgba(241,231,211,.42);border-radius:2px;padding:22px 26px}
#s20 .ch{display:flex;justify-content:space-between;font-size:19px;letter-spacing:.14em;color:#E9B44C;font-weight:700;margin-bottom:8px}
#s20 .ch span{color:rgba(241,231,211,.5);font-weight:400}
#s20 .q{font-family:'NSerif';font-weight:500;font-size:26px;line-height:1.72;color:#EFE4CF;text-align:justify}
#s20 .hl{font-weight:700;color:#F3CC7E;border-bottom:2px solid rgba(243,204,126,.5)}
#s20 .rows{flex:1;margin-top:12px;display:flex;flex-direction:column;justify-content:space-between}
#s20 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1px solid rgba(241,231,211,.16)}
#s20 .no{width:50px;font-family:'NSerif';font-weight:700;font-size:20px;color:#E9B44C}
#s20 .label{width:160px;font-family:'NSerif';font-weight:700;font-size:29px;color:#FBF4E6}
#s20 .desc{font-size:23px;color:rgba(241,231,211,.66)}
#s20 .desc b{color:#F3CC7E;font-weight:500}
#s20 .stats{display:flex;padding-top:14px;border-top:2px solid #E9B44C}
#s20 .st{flex:1}
#s20 .num{font-family:'NSerif';font-weight:700;font-size:32px;color:#E9B44C}
#s20 .num small{font-size:18px;margin-left:2px}
#s20 .cap{font-size:17px;color:rgba(241,231,211,.55)}
""", f"""
<section class="pg" id="s20"><div class="w">
<div class="mast"><b>每日认知报</b><span>PROMPT STUDY · NO.03 · 职场提示词专家</span></div>
<div class="hero"><div class="big">20<small>天</small></div><div class="side">作者连续使用这条 Prompt<br>每天定时收到一篇文章</div></div>
<h1>让 AI 每天主动打破<br>我的认知盲区</h1>
<div class="card"><div class="ch">PROMPT · 原文<span>218 字 · 一字未改</span></div><div class="q">{prompt()}</div></div>
<div class="rows">{rows_simple()}</div>
<div class="stats">{stats_simple()}</div>
</div></section>"""))

names, css_list, html_parts = [], [], []
for i, (name, css, html) in enumerate(SHEETS, 1):
    names.append(f"{i:02d}_{name}")
    css_list.append(css)
    html_parts.append(html)

doc = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>20 layouts</title><style>{FONTS}{''.join(css_list)}</style></head>
<body style="margin:0">{''.join(html_parts)}</body></html>"""
open(os.path.join(HERE, "layouts.html"), "w", encoding="utf-8").write(doc)
open(os.path.join(HERE, "layout_names.txt"), "w", encoding="utf-8").write("\n".join(names))
print("ok", len(names))
for n in names: print(n)
