# -*- coding: utf-8 -*-
"""小红书海报模板库 · 最终 10 款（不规则二分风格 T01-T10）

用法:
    python build.py                     # 用默认内容生成 preview.html（全部 10 款）
    python build.py --only T04,T07      # 只生成指定款
    python build.py --json my.json      # 用 JSON 覆盖文案（键同 DEFAULT_CONTENT）
    python build.py --out xxx.html

出图：用浏览器/playwright 打开 preview.html，对 #t01 ... #t10 逐个截图（1080x1440）。

风格铁律（10 款通用）:
  1. 上下二分：上 = 提示词原文（一字不改，关键词高亮）；下 = 它其实在替你干 5 件事 + 4 个数据
  2. 上区必须有「提示词原文」标签；下区必须有「划重点」类标签或等价标题
  3. 每个模板必须有一处"不规则"（撕边/斜切/云朵/圆弧/齿孔/气泡/便签叠放）——这是本系列的家族特征
  4. 品牌落款：無事不AI · 职场提示词专家（页脚 + 上区署名）
  5. 画布固定 1080 x 1440，正文最小 17px，正文对比度要够
"""
import os, re, json, random, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_BASE = "../fonts/"

# ============================================================
# 内容（换一篇帖子只改这里，或传 --json）
# ============================================================
DEFAULT_CONTENT = {
    # 顶部标识 / 署名
    "kicker": "PROMPT STUDY 03",
    "brand": "無事不AI",
    "role": "职场提示词专家",
    "byline": "無事不AI · 职场提示词专家",
    "foot": "無事不AI · 职场提示词专家 · PROMPT STUDY 03",
    "qlabel": "提示词原文",

    # 标题（可用 <em> 强调、<mark> 荧光笔高亮；<br> 换行）
    "title": "让 <em>AI</em> 每天主动<br><mark>打破我的认知盲区</mark>",

    # 提示词原文：[(文本, 是否高亮), ...]，拼起来就是原文，一字不改
    "prompt": [
        ["请基于你对我的了解，结合维果茨基的", 0], ["「最近发展区」", 1],
        ["理论，每天为我写一篇", 0], ["拓展我认知边界", 1],
        ["的文章。主动探索那些我尚未掌握、但经过适当引导和独立思考就能理解的知识，", 0],
        ["动态调整学习难度", 1],
        ["，通过案例、反问和跨学科联想，引导我深入思考，真正理解和内化知识，不断拓展我的认知边界。请为文章中的关键知识和观点附上", 0],
        ["真实、可核实的参考来源及链接", 1],
        ["。并参考以往的学习记录，", 0], ["避免重复", 1],
        ["推荐已经分享过的内容。最后，提出三个具体、可回答且非开放性的问题，检验我是否真正理解了所学知识的核心原理。", 0],
    ],

    # 上 / 下区的贴纸标签文案
    "tag_main": "227 字 · 一字未改",
    "tag_alt": "亲测 20 天",
    "badge_big": "227",
    "badge_small": "字 · 一字未改",
    "stamp": "227 字<br>一字未改",
    "side_title": "一条提示词<br>拆出 5 件事",
    "side_note": "227 字 · 一字未改",

    # 下区标题（拆成 前 / 大数字 / 后 三段，各模板自行决定数字样式）
    "section_tag": "划重点",
    "sec_pre": "它其实在替你干 ",
    "sec_big": "5",
    "sec_post": " 件事",

    # 5 条拆解：编号 / 小标题 / 说明（说明里可用 <b> 强调）
    "rows": [
        ["01", "主动出题", "不问「答案」，让 AI 替你找<b>不知道自己不知道</b>的"],
        ["02", "卡住难度", "落在最近发展区：<b>点拨一下就能懂</b>，太浅太深都不要"],
        ["03", "懂你", "读你的记忆与近况，从你<b>聊过的事往外延伸</b>"],
        ["04", "逼你思考", "案例、反问、跨学科联想，<b>不直接给结论</b>"],
        ["05", "可查可验", "附真实来源、篇末 3 题自测、避开讲过的内容"],
    ],
    # T01 专用：塞进不规则色块里的极简版（编号/两字标签/三字要点）
    "mini": [
        ["01", "主动出题", "找盲区"], ["02", "卡住难度", "最近发展区"],
        ["03", "读懂你", "记忆与近况"], ["04", "逼思考", "不给结论"],
        ["05", "可查可验", "来源+自测"],
    ],
    # 4 个数据：数字 / 单位 / 说明
    "stats": [
        ["20", "天", "作者连续使用"], ["20", "篇", "每天定时推送一篇"],
        ["3", "题", "篇末检验是否真懂"], ["100", "%", "附可核实参考文献"],
    ],
}

# 模板目录：编号 -> (中文名, 一句话特征, 适合场景)
STYLES = [
    ("T01", "拼贴便签", "鼠尾草绿圆角卡 + 明黄不规则团块 + 手绘箭头", "最稳的日常款，任何主题都能套"),
    ("T02", "撕纸二分", "上白纸张撕边压住薄荷底，极简留白", "文字多、想显干净时"),
    ("T03", "不规则气泡", "白底不规则圆角卡 + 橙色不规则块 + 侧边大字", "需要一点设计感又不想太闹"),
    ("T04", "撕纸荧光笔", "米黄圆点底 + 撕边白纸 + 明黄叶片形块 + 荧光笔", "最接近参考图的俏皮高亮款"),
    ("T05", "斜切撞色", "奶油 vs 珊瑚红斜向撕边切开，AI 变红色贴纸", "强冲击封面、观点型内容"),
    ("T06", "云朵波浪边", "奶油 + 墨绿，云朵形分割，标题黄色硬投影", "活泼又显高级，系列感强"),
    ("T07", "便签胶带", "蓝格底，白便签 + 黄便签错位叠放 + 三色胶带", "便签感最适合小红书封面"),
    ("T08", "大圆弧黑盘", "奶油 + 炭黑大圆弧，黄胶囊标题压弧线", "高对比、数据感强"),
    ("T09", "齿孔邮票页", "天空蓝 + 明黄，锯齿撕页 + 虚线邮票印记", "清爽、有收藏感"),
    ("T10", "粗描边对话泡", "粉底 + 薄荷绿，黑边硬阴影气泡（新粗野）", "最潮、最像小红书原生帖"),
]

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
""".replace("fonts/", "@@FB@@/")

SPARK = "M20 0C22 12 28 18 40 20C28 22 22 28 20 40C18 28 12 22 0 20C12 18 18 12 20 0Z"


# ============================================================
# 内容渲染
# ============================================================
def prompt_html(C):
    return "".join(f'<span class="hl">{t}</span>' if h else t for t, h in C["prompt"])

def rows_html(C):
    return "".join(f'<div class="row"><span class="no">{n}</span><span class="label">{l}</span><span class="desc">{d}</span></div>' for n, l, d in C["rows"])

def mini_html(C):
    return "".join(f'<div class="mrow"><span class="mno">{n}</span><span class="mlb">{l}</span><span class="mds">{d}</span></div>' for n, l, d in C["mini"])

def stats_html(C):
    return "".join(f'<div class="st"><span class="num">{n}<small>{u}</small></span><span class="cap">{c}</span></div>' for n, u, c in C["stats"])

def sec_title(C, mode="plain"):
    pre, big, post = C["sec_pre"], C["sec_big"], C["sec_post"]
    if mode == "span":
        return f"{pre}<span>{big}</span>{post}"
    if mode == "b":
        return f"{pre}<b>{big}</b>{post}"
    if mode == "five":
        return f'{pre}<span class="five">{big}</span>{post}'
    return f"{pre}{big}{post}"

def spark(color, cls):
    return f'<svg class="sp {cls}" viewBox="0 0 40 40"><path d="{SPARK}" fill="{color}"/></svg>'


# ============================================================
# 各模板 CSS（T01-T10）
# ============================================================
def clip_torn(seed, W=1000, base=808, amp=8, n=26):
    rnd = random.Random(seed)
    pts = []
    for i in range(n, -1, -1):
        x = W * i / n
        y = base + (rnd.randint(-amp, amp) if 0 < i < n else 0)
        pts.append(f"{x:.0f}px {y:.0f}px")
    return "polygon(0 0, " + f"{W}px 0, " + ", ".join(pts) + ")"

def clip_diag(seed=25, M=30):
    rnd = random.Random(seed)
    pts = []
    for i in range(M + 1):
        t = i / M
        x, y = 1080 * t, 780 + 100 * t
        if 0 < i < M:
            x += rnd.randint(-5, 5)
            y += rnd.randint(-9, 9)
        pts.append((x, y))
    return "polygon(0 0, 1080px 0, " + ", ".join(f"{x:.0f}px {y:.0f}px" for x, y in reversed(pts)) + ")"

def clip_zigzag(W=1080, base=866, amp=13, step=36):
    pts = []
    i = 0
    x = W
    while x >= 0:
        y = base + (amp if i % 2 == 0 else -amp)
        pts.append(f"{x:.0f}px {y:.0f}px")
        x -= step
        i += 1
    return "polygon(0 0, 1080px 0, " + ", ".join(pts) + ", 0px 866px)"

def clip_tear02(seed=7, n=22, base=800, amp=22):
    rnd = random.Random(seed)
    pts = []
    for i in range(n + 1):
        x = 1080 - 1080 * i / n
        y = base + (rnd.randint(-amp, amp) if 0 < i < n else 0)
        pts.append(f"{x:.0f}px {y:.0f}px")
    return "polygon(0 0, 1080px 0, " + ", ".join(pts) + ")"

CLIP24 = clip_torn(2406)
CLIP25 = clip_diag()
CLIP29 = clip_zigzag()

css = {}

# ---------- T01 拼贴便签 ----------
css["T01"] = """
#t01{background:#F4F0E6;color:#26311F}
#t01 .card{position:absolute;left:46px;top:58px;width:716px;height:906px;background:#D9E0D3;border-radius:64px;transform:rotate(-1.3deg);box-shadow:0 26px 50px rgba(70,70,50,.20);padding:54px 50px}
#t01 .card .kick{color:#55684F}
#t01 .qlabel{display:inline-block;margin-left:14px;background:#243020;color:#FFE7A8;font-weight:700;font-size:19px;padding:4px 15px;border-radius:999px;transform:rotate(2deg);letter-spacing:.06em;vertical-align:middle}
#t01 h1{font-family:'NSerif';font-weight:700;font-size:54px;line-height:1.32;margin-top:22px;color:#243020}
#t01 h1 em{color:#B4501F}
#t01 mark{color:#8C451B;background:linear-gradient(180deg,transparent 60%,rgba(255,226,150,.9) 60%);padding:0 6px}
#t01 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.78;color:#2C3726;text-align:justify}
#t01 .hl{font-weight:700;color:#8C451B;background:linear-gradient(180deg,rgba(0,0,0,0) 60%,rgba(255,226,150,.85) 60%);padding:0 2px}
#t01 .blob{position:absolute;left:524px;top:798px;width:540px;height:570px;background:#F4C55E;border-radius:58% 42% 46% 54% / 52% 46% 54% 48%;transform:rotate(2.6deg);box-shadow:0 26px 46px rgba(110,80,20,.22);padding:104px 62px 60px;color:#3E2F10}
#t01 .blob h2{font-family:'NSerif';font-weight:700;font-size:26px;letter-spacing:.04em;color:#3E2F10;text-align:center}
#t01 .mrow{display:flex;align-items:baseline;padding:9px 0 7px;border-bottom:1px dashed rgba(62,47,16,.22)}
#t01 .mrow:last-child{border-bottom:none}
#t01 .mno{width:40px;font-family:'NSerif';font-weight:700;font-size:19px;color:#9A5A1C}
#t01 .mlb{width:116px;font-family:'NSerif';font-weight:700;font-size:24px;color:#3A2B0E}
#t01 .mds{font-size:19px;color:rgba(58,43,14,.72)}
#t01 .stats{position:absolute;left:64px;top:1036px;width:436px;display:grid;grid-template-columns:1fr 1fr;gap:20px 26px}
#t01 .st{display:flex;flex-direction:column}
#t01 .num{font-family:'NSerif';font-weight:700;font-size:34px;color:#B4501F;line-height:1.2}
#t01 .num small{font-size:18px;margin-left:2px}
#t01 .cap{font-size:18px;color:#8B7F6A;margin-top:2px}
#t01 .foot{position:absolute;left:66px;bottom:52px;font-size:19px;letter-spacing:.12em;color:#9C917C}
#t01 .arrow{position:absolute;inset:0;pointer-events:none}
"""

# ---------- T02 撕纸二分 ----------
css["T02"] = """
#t02{background:#DFF0EA;color:#1E2B26}
#t02 .top{position:absolute;left:0;top:0;width:1080px;height:1440px;background:#FBF7EC;clip-path:CLIP02;padding:56px 64px 0}
#t02 .top .kick{color:#8B7A66}
#t02 .top .by{float:right;color:#8B7A66}
#t02 .qlabel{display:inline-block;margin-left:12px;background:#17332A;color:#FFE9B0;font-weight:700;font-size:19px;padding:4px 14px;border-radius:999px;transform:rotate(2deg);letter-spacing:.06em;vertical-align:middle}
#t02 h1{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.3;margin-top:26px;color:#221C14}
#t02 h1 em{color:#C2451B}
#t02 mark{color:#A83A12;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.24) 62%);padding:0 4px}
#t02 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.76;color:#2E271E;text-align:justify}
#t02 .hl{font-weight:700;color:#C2451B;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.22) 62%)}
#t02 .bot{position:absolute;left:0;top:0;width:1080px;height:1440px;display:flex;flex-direction:column;justify-content:flex-end;padding:0 64px 44px}
#t02 .bh{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px}
#t02 .bh h2{font-family:'NSerif';font-weight:700;font-size:36px;color:#17332A;letter-spacing:.03em}
#t02 .bh .bt{font-size:18px;letter-spacing:.22em;color:#6C8C80}
#t02 .row{display:flex;align-items:baseline;padding:11px 0;border-bottom:1px solid rgba(23,51,42,.2)}
#t02 .no{width:56px;font-family:'NSerif';font-weight:700;font-size:22px;color:#B4501F}
#t02 .label{width:170px;font-family:'NSerif';font-weight:700;font-size:30px;color:#17332A}
#t02 .desc{font-size:24px;color:rgba(23,51,42,.74)}
#t02 .desc b{color:#8C451B;font-weight:500}
#t02 .stats{display:flex;padding-top:18px;margin-top:6px}
#t02 .st{flex:1;display:flex;flex-direction:column}
#t02 .num{font-family:'NSerif';font-weight:700;font-size:32px;color:#17332A}
#t02 .num small{font-size:18px;color:#B4501F;margin-left:2px}
#t02 .cap{font-size:18px;color:#4E6C60;margin-top:2px}
""".replace("CLIP02", clip_tear02())

# ---------- T03 不规则气泡 ----------
css["T03"] = """
#t03{background:#F7EFE6;color:#221B14}
#t03 .b1{position:absolute;left:50px;top:54px;width:978px;height:774px;background:#FFFCF5;border:2px solid rgba(120,80,50,.16);border-radius:74px 98px 86px 66px / 82px 74px 94px 78px;box-shadow:0 22px 46px rgba(120,80,40,.10);padding:46px 54px}
#t03 .kick{color:#B0562B}
#t03 .by{float:right;color:#A8998A}
#t03 .qlabel{display:inline-block;margin-left:14px;background:#245043;color:#FFE6B8;font-weight:700;font-size:19px;padding:4px 15px;border-radius:999px;transform:rotate(2deg);letter-spacing:.06em;vertical-align:middle}
#t03 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.3;margin-top:22px;color:#221B14}
#t03 h1 em{color:#C2451B}
#t03 mark{color:#B8431C;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.22) 62%);padding:0 4px}
#t03 .q{margin-top:22px;font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.76;color:#2E271E;text-align:justify}
#t03 .hl{font-weight:700;color:#C2451B;background:linear-gradient(180deg,rgba(0,0,0,0) 62%,rgba(232,96,44,.2) 62%)}
#t03 .b2{position:absolute;right:48px;top:822px;width:748px;height:572px;background:#E5602F;color:#FFF6EC;border-radius:100px 62px 92px 72px / 84px 94px 62px 88px;box-shadow:0 24px 44px rgba(150,60,20,.26);padding:44px 46px 38px;display:flex;flex-direction:column}
#t03 .b2 h2{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFF8EF;letter-spacing:.03em}
#t03 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1px solid rgba(255,240,228,.22)}
#t03 .row:nth-last-of-type(1){border-bottom:none}
#t03 .no{width:48px;font-family:'NSerif';font-weight:700;font-size:20px;color:#FFD9AE}
#t03 .label{width:146px;font-family:'NSerif';font-weight:700;font-size:27px;color:#FFF8EF}
#t03 .desc{font-size:22px;color:rgba(255,242,230,.82)}
#t03 .desc b{color:#FFE1BC;font-weight:500}
#t03 .stats{margin-top:auto;display:flex;padding-top:14px}
#t03 .st{flex:1;display:flex;flex-direction:column}
#t03 .num{font-family:'NSerif';font-weight:700;font-size:28px;color:#FFE1BC}
#t03 .num small{font-size:17px;margin-left:2px}
#t03 .cap{font-size:17px;color:rgba(255,242,230,.72);margin-top:2px}
#t03 .side{position:absolute;left:68px;top:874px;width:220px}
#t03 .side b{display:block;font-family:'NSerif';font-weight:700;font-size:26px;line-height:1.5;color:#245043}
#t03 .side span{display:block;margin-top:14px;font-size:19px;letter-spacing:.1em;color:#8C7F6E}
#t03 .doodle{position:absolute;left:66px;top:1034px}
"""

# ---------- T04 撕纸荧光笔 ----------
css["T04"] = """
#t04{background:#FFF3DE;color:#2A2118}
#t04 .dots{position:absolute;inset:0;background-image:radial-gradient(#EAD3AE 2.2px,transparent 2.8px);background-size:34px 34px;opacity:.75}
#t04 .paperwrap{position:absolute;left:40px;top:40px;width:1000px;height:826px;transform:rotate(-1deg);filter:drop-shadow(0 20px 26px rgba(130,95,45,.20))}
#t04 .paper{width:1000px;height:826px;background:#FFFDF7;clip-path:CLIP24;padding:52px 62px 0;position:relative}
#t04 .kick{color:#B0562B}
#t04 .by{position:absolute;right:62px;top:54px;color:#A2957F}
#t04 .qlabel{display:inline-block;margin-left:14px;background:#241C12;color:#FFDF5E;font-weight:700;font-size:20px;padding:5px 16px;border-radius:8px;transform:rotate(-2deg);letter-spacing:.08em;vertical-align:middle}
#t04 h1{font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.36;margin-top:24px;color:#241C12}
#t04 h1 em{color:#E5482B}
#t04 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#t04 .q{margin-top:24px;font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.78;color:#2E271E;text-align:justify}
#t04 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#t04 .pill{position:absolute;font-weight:700;border-radius:999px;white-space:nowrap;box-shadow:0 5px 0 rgba(60,40,10,.14)}
#t04 .p1{right:52px;top:-20px;background:#241C12;color:#FFDF5E;font-size:22px;padding:11px 26px;transform:rotate(3deg);letter-spacing:.04em}
#t04 .p2{right:58px;top:196px;background:#FF5A36;color:#FFF9EE;font-size:23px;padding:10px 24px;transform:rotate(6deg);letter-spacing:.04em}
#t04 .arrow{position:absolute;inset:0}
#t04 .sp1{left:28px;top:1168px;width:42px;height:42px;transform:rotate(12deg)}
#t04 .sp2{left:986px;top:830px;width:34px;height:34px;transform:rotate(-10deg)}
#t04 .blob{position:absolute;left:62px;top:856px;width:958px;height:528px;background:#FFD84D;border-radius:150px 70px 150px 70px;box-shadow:0 22px 40px rgba(150,100,20,.20);padding:66px 74px 40px;transform:rotate(.5deg)}
#t04 .bh{display:flex;align-items:center;gap:16px;margin-bottom:6px}
#t04 .tag{background:#E5482B;color:#FFF6E6;font-weight:700;font-size:21px;padding:7px 18px;border-radius:999px;transform:rotate(-4deg);letter-spacing:.08em;box-shadow:0 4px 0 rgba(60,20,5,.18);flex:none}
#t04 h2{font-family:'NSerif';font-weight:700;font-size:36px;color:#2B2110;letter-spacing:.02em}
#t04 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1.5px dashed rgba(60,44,14,.28)}
#t04 .row:nth-last-of-type(1){border-bottom:none}
#t04 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#C2401B;flex:none}
#t04 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#2B2110;flex:none;line-height:1.35}
#t04 .desc{font-size:21.5px;line-height:1.45;color:rgba(43,33,16,.84)}
#t04 .desc b{color:#B23311;font-weight:700}
#t04 .stats{display:flex;margin-top:8px;padding-top:12px;border-top:1.5px solid rgba(60,44,14,.28)}
#t04 .st{flex:1;display:flex;flex-direction:column}
#t04 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#B23311;line-height:1.25}
#t04 .num small{font-size:17px;margin-left:2px}
#t04 .cap{font-size:17px;color:rgba(60,44,14,.66);margin-top:2px}
#t04 .foot{position:absolute;left:72px;bottom:18px;font-size:17px;letter-spacing:.14em;color:#A08D6E}
""".replace("CLIP24", CLIP24)

# ---------- T05 斜切撞色 ----------
css["T05"] = """
#t05{background:#FF6B4A;color:#FFF6EC}
#t05 .top{position:absolute;left:0;top:0;width:1080px;height:960px;background:#FFF6E9;clip-path:CLIP25;padding:44px 64px 0;color:#241C12}
#t05 .tape{position:absolute;left:46px;top:34px;background:#FFD23F;color:#241C12;font-weight:700;font-size:21px;letter-spacing:.14em;padding:10px 26px;transform:rotate(-2.6deg);box-shadow:0 5px 0 rgba(70,45,10,.14);border-radius:4px}
#t05 .qlabel{position:absolute;left:50px;top:96px;background:#241C12;color:#FFD84D;font-weight:700;font-size:20px;padding:5px 16px;border-radius:8px;transform:rotate(-2deg);letter-spacing:.08em;z-index:2}
#t05 .badge{position:absolute;right:54px;top:46px;width:152px;height:152px;border-radius:50%;background:#241C12;color:#FFD84D;transform:rotate(7deg);display:flex;flex-direction:column;align-items:center;justify-content:center;border:3px dashed rgba(255,216,77,.75);box-shadow:0 8px 0 rgba(60,35,8,.16)}
#t05 .badge b{font-family:'NSerif';font-weight:700;font-size:46px;line-height:1}
#t05 .badge span{font-size:17px;margin-top:6px;letter-spacing:.06em}
#t05 h1{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.34;margin-top:100px;color:#241C12}
#t05 h1 em{display:inline-block;background:#FF5A36;color:#FFF8EC;padding:0 16px;border-radius:18px;transform:rotate(-3deg);margin:0 4px;line-height:1.18}
#t05 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#t05 .q{margin-top:26px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.78;color:#2E271E;text-align:justify}
#t05 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#t05 .arrow{position:absolute;inset:0}
#t05 .bot{position:absolute;left:0;top:902px;width:1080px;padding:0 64px;color:#FFF6EC}
#t05 .bh{display:flex;align-items:center;gap:16px;margin-bottom:8px}
#t05 .tag{background:#241C12;color:#FFD84D;font-weight:700;font-size:21px;padding:7px 18px;border-radius:999px;transform:rotate(-3deg);letter-spacing:.08em;flex:none}
#t05 h2{font-family:'NSerif';font-weight:700;font-size:38px;color:#FFF9F0;letter-spacing:.02em}
#t05 .row{display:flex;align-items:baseline;padding:12px 0;border-bottom:1.5px solid rgba(255,246,236,.30)}
#t05 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#FFD84D;flex:none}
#t05 .label{width:156px;font-family:'NSerif';font-weight:700;font-size:28px;color:#FFF9F0;flex:none;line-height:1.35}
#t05 .desc{font-size:22px;line-height:1.45;color:rgba(255,246,236,.92)}
#t05 .desc b{color:#FFE066;font-weight:700}
#t05 .stats{display:flex;margin-top:14px}
#t05 .st{flex:1;display:flex;flex-direction:column}
#t05 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFE066;line-height:1.25}
#t05 .num small{font-size:17px;margin-left:2px}
#t05 .cap{font-size:17px;color:rgba(255,246,236,.78);margin-top:2px}
#t05 .foot{position:absolute;left:64px;bottom:22px;font-size:17px;letter-spacing:.14em;color:rgba(255,246,236,.62)}
#t05 .sp1{left:920px;top:692px;width:44px;height:44px;transform:rotate(14deg)}
#t05 .sp2{left:1006px;top:640px;width:26px;height:26px;transform:rotate(-8deg)}
""".replace("CLIP25", CLIP25)

# ---------- T06 云朵波浪边 ----------
css["T06"] = """
#t06{background:#FFF6E9;color:#1E1A14}
#t06 .top{position:absolute;left:0;top:0;width:1080px;padding:48px 64px 0}
#t06 .kick{color:#C2521F}
#t06 .by{float:right;color:#9C8E7B;margin-top:2px}
#t06 .qlabel{display:inline-block;margin-left:12px;background:#17544A;color:#FFD23F;font-weight:700;font-size:19px;padding:4px 14px;border-radius:999px;transform:rotate(-2deg);letter-spacing:.06em;vertical-align:middle}
#t06 .tape{position:absolute;right:56px;top:104px;background:#FFD23F;color:#241C12;font-weight:700;font-size:21px;padding:10px 28px;transform:rotate(4deg);letter-spacing:.04em;box-shadow:0 5px 0 rgba(70,45,10,.14);clip-path:polygon(0 0,100% 0,95% 50%,100% 100%,0 100%,5% 50%)}
#t06 h1{font-family:'NSerif';font-weight:700;font-size:62px;line-height:1.34;margin-top:24px;color:#1E1A14;text-shadow:4px 4px 0 #FFD23F}
#t06 h1 em{color:#E5482B}
#t06 mark{background:linear-gradient(180deg,transparent 12%,#FFD23F 12%,#FFD23F 90%,transparent 90%);padding:0 8px;text-shadow:none}
#t06 .q{margin-top:22px;font-family:'NSerif';font-weight:500;font-size:27.5px;line-height:1.78;color:#2E271E;text-align:justify}
#t06 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFD23F 56%);padding:0 2px}
#t06 .panel{position:absolute;left:0;top:826px;width:1080px;height:614px;background:#17544A}
#t06 .scallops{position:absolute;left:0;top:764px;width:1080px;height:130px;pointer-events:none}
#t06 .scallops i{position:absolute;top:0;width:128px;height:128px;border-radius:50%;background:#FFF6E9}
#t06 .sticker{position:absolute;right:54px;top:800px;width:122px;height:122px;border-radius:50%;background:#FF5A36;color:#FFF6E9;transform:rotate(9deg);box-shadow:0 8px 0 rgba(0,0,0,.20);text-align:center;padding-top:20px;font-weight:700;font-size:18px;line-height:1.2;z-index:5}
#t06 .sticker b{display:block;font-family:'NSerif';font-weight:700;font-size:32px;line-height:1.2}
#t06 .inner{position:absolute;left:0;top:902px;width:1080px;padding:0 64px;z-index:3}
#t06 h2{font-family:'NSerif';font-weight:700;font-size:38px;color:#FFF8EC;letter-spacing:.02em;margin-bottom:4px}
#t06 h2 span{color:#FFD23F;font-size:46px;line-height:1}
#t06 .row{display:flex;align-items:center;padding:9px 0;border-bottom:1.5px dashed rgba(255,248,236,.28)}
#t06 .row:nth-last-of-type(1){border-bottom:none}
#t06 .no{display:inline-flex;width:42px;height:42px;border-radius:50%;background:#FFD23F;color:#173B34;align-items:center;justify-content:center;font-size:19px;font-family:'NSerif';font-weight:700;margin-right:16px;flex:none;transform:rotate(-4deg)}
#t06 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27.5px;color:#FFF8EC;flex:none;line-height:1.35}
#t06 .desc{font-size:21.5px;line-height:1.45;color:rgba(255,248,236,.86)}
#t06 .desc b{color:#FFD23F;font-weight:700}
#t06 .stats{display:flex;margin-top:10px;padding-top:14px;border-top:1.5px solid rgba(255,248,236,.22)}
#t06 .st{flex:1;display:flex;flex-direction:column}
#t06 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFD23F;line-height:1.25}
#t06 .num small{font-size:17px;margin-left:2px}
#t06 .cap{font-size:17px;color:rgba(255,248,236,.65);margin-top:2px}
#t06 .foot{position:absolute;left:66px;bottom:20px;font-size:16px;letter-spacing:.14em;color:rgba(255,248,236,.5)}
#t06 .arrow{position:absolute;inset:0}
#t06 .sp1{left:24px;top:646px;width:40px;height:40px;transform:rotate(-10deg)}
#t06 .sp2{left:990px;top:940px;width:30px;height:30px;transform:rotate(16deg)}
"""

# ---------- T07 便签胶带 ----------
css["T07"] = """
#t07{background:#E7EEFF;color:#2A2410}
#t07 .gridbg{position:absolute;inset:0;background-image:linear-gradient(rgba(120,150,220,.14) 1px,transparent 1px),linear-gradient(90deg,rgba(120,150,220,.14) 1px,transparent 1px);background-size:36px 36px}
#t07 .note1{position:absolute;left:52px;top:58px;width:976px;height:754px;background:#FFFEFA;transform:rotate(-1.8deg);box-shadow:0 18px 32px rgba(70,90,150,.20);padding:52px 56px 0}
#t07 .kick{color:#C2521F}
#t07 .by{float:right;color:#A79E8C;margin-top:2px}
#t07 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.36;margin-top:18px;color:#241C12}
#t07 h1 em{color:#E5482B}
#t07 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#t07 .q{margin-top:20px;font-family:'NSerif';font-weight:500;font-size:27px;line-height:1.77;color:#2E271E;text-align:justify}
#t07 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#t07 .tape{position:absolute;z-index:6;box-shadow:0 2px 5px rgba(0,0,0,.10)}
#t07 .t1{left:412px;top:28px;width:256px;height:60px;background:#241C12;transform:rotate(-3deg);display:flex;align-items:center;justify-content:center;color:#FFDF5E;font-weight:700;font-size:27px;letter-spacing:.12em;border-radius:8px;box-shadow:0 5px 0 rgba(60,40,10,.18)}
#t07 .t2{left:930px;top:74px;width:122px;height:38px;background:rgba(255,150,185,.82);transform:rotate(38deg)}
#t07 .t3{left:104px;top:836px;width:156px;height:46px;background:rgba(110,175,255,.80);transform:rotate(-9deg)}
#t07 .note2{position:absolute;left:66px;top:858px;width:948px;height:512px;background:#FFE45C;transform:rotate(1.3deg);box-shadow:0 18px 32px rgba(120,100,20,.24);padding:48px 56px 34px}
#t07 .bh{display:flex;align-items:center;gap:16px;margin-bottom:6px}
#t07 .tag{background:#FF5A36;color:#FFF6E6;font-weight:700;font-size:21px;padding:7px 18px;border-radius:999px;transform:rotate(-4deg);letter-spacing:.08em;flex:none;box-shadow:0 4px 0 rgba(80,30,5,.16)}
#t07 h2{font-family:'NSerif';font-weight:700;font-size:36px;color:#2A2410;letter-spacing:.02em}
#t07 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1.5px dashed rgba(60,44,10,.32)}
#t07 .row:nth-last-of-type(1){border-bottom:none}
#t07 .no{width:50px;font-family:'NSerif';font-weight:700;font-size:22px;color:#D8451F;flex:none}
#t07 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#2A2410;flex:none;line-height:1.35}
#t07 .desc{font-size:21.5px;line-height:1.45;color:rgba(42,36,16,.86)}
#t07 .desc b{color:#B23311;font-weight:700}
#t07 .stats{display:flex;margin-top:8px;padding-top:12px;border-top:1.5px solid rgba(60,44,10,.30)}
#t07 .st{flex:1;display:flex;flex-direction:column}
#t07 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#B23311;line-height:1.25}
#t07 .num small{font-size:17px;margin-left:2px}
#t07 .cap{font-size:17px;color:rgba(60,44,10,.68);margin-top:2px}
#t07 .sticker{position:absolute;right:50px;top:798px;width:136px;height:136px;border-radius:50%;background:#FF5A36;color:#FFF6E6;transform:rotate(9deg);box-shadow:0 8px 0 rgba(90,30,10,.18);display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:7;font-weight:700}
#t07 .sticker span{font-size:18px;letter-spacing:.08em;line-height:1.3}
#t07 .sticker b{font-family:'NSerif';font-weight:700;font-size:32px;line-height:1.25}
#t07 .arrow{position:absolute;inset:0}
#t07 .sp1{left:986px;top:30px;width:38px;height:38px;transform:rotate(12deg)}
#t07 .sp2{left:34px;top:900px;width:30px;height:30px;transform:rotate(-8deg)}
#t07 .foot{position:absolute;left:70px;bottom:20px;font-size:17px;letter-spacing:.14em;color:#8C9AB8}
"""

# ---------- T08 大圆弧黑盘 ----------
css["T08"] = """
#t08{background:#FFF2E2;color:#23201D}
#t08 .kick{position:absolute;left:64px;top:50px;color:#C2521F}
#t08 .by{position:absolute;right:64px;top:50px;color:#9C8E7B}
#t08 .qlabel{position:absolute;left:356px;top:46px;background:#23201D;color:#FFD23F;font-weight:700;font-size:19px;padding:5px 15px;border-radius:999px;transform:rotate(-2deg);letter-spacing:.06em;z-index:2}
#t08 .tag{position:absolute;right:56px;top:96px;background:#FF5A36;color:#FFF8EC;font-weight:700;font-size:22px;padding:10px 24px;border-radius:999px;transform:rotate(5deg);letter-spacing:.04em;box-shadow:0 5px 0 rgba(90,30,10,.16)}
#t08 h1{position:absolute;left:64px;top:98px;font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.34;color:#23201D}
#t08 h1 em{color:#E5482B}
#t08 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#t08 .q{position:absolute;left:64px;top:316px;width:952px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.78;color:#2E271E;text-align:justify}
#t08 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#t08 .disc{position:absolute;left:-310px;top:766px;width:1700px;height:1700px;border-radius:50%;background:#23201D}
#t08 .bh{position:absolute;left:50%;transform:translateX(-50%) rotate(-1.6deg);top:806px;background:#FFD23F;color:#23201D;padding:13px 38px;border-radius:999px;font-family:'NSerif';font-weight:700;font-size:34px;white-space:nowrap;box-shadow:0 8px 0 rgba(0,0,0,.42);z-index:3;display:flex;align-items:center;gap:12px}
#t08 .bh span{background:#23201D;color:#FFD23F;font-family:'NSans';font-weight:700;font-size:19px;padding:5px 15px;border-radius:999px;transform:rotate(-4deg);letter-spacing:.08em}
#t08 .bh b{color:#E5482B;font-size:42px}
#t08 .dcontent{position:absolute;left:112px;top:928px;width:856px;color:#FFF6E6}
#t08 .row{display:flex;align-items:baseline;padding:9px 0;border-bottom:1.5px dashed rgba(255,246,230,.22)}
#t08 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#FFD23F;flex:none}
#t08 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#FFF8EC;flex:none;line-height:1.35}
#t08 .desc{font-size:21.5px;line-height:1.45;color:rgba(255,246,230,.84)}
#t08 .desc b{color:#FFD23F;font-weight:700}
#t08 .stats{display:flex;margin-top:12px;padding-top:14px;border-top:1.5px solid rgba(255,246,230,.20)}
#t08 .st{flex:1;display:flex;flex-direction:column}
#t08 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#FFD23F;line-height:1.25}
#t08 .num small{font-size:17px;margin-left:2px}
#t08 .cap{font-size:17px;color:rgba(255,246,230,.6);margin-top:2px}
#t08 .foot{position:absolute;left:0;bottom:24px;width:1080px;text-align:center;font-size:16px;letter-spacing:.16em;color:rgba(255,246,230,.42);z-index:3}
#t08 .sp1{left:34px;top:700px;width:42px;height:42px;transform:rotate(-8deg);z-index:4}
#t08 .sp2{left:998px;top:766px;width:34px;height:34px;transform:rotate(10deg);z-index:4}
"""

# ---------- T09 齿孔邮票页 ----------
css["T09"] = """
#t09{background:#DCEBFF;color:#241C10}
#t09 .botbg{position:absolute;left:0;top:846px;width:1080px;height:594px;background:#FFD23F}
#t09 .paperwrap{position:absolute;left:0;top:0;width:1080px;height:900px;filter:drop-shadow(0 12px 0 rgba(60,90,150,.14))}
#t09 .paper{width:1080px;height:900px;background:#FFFFFF;clip-path:CLIP29;padding:50px 64px 0;position:relative}
#t09 .kick{color:#C2521F}
#t09 .by{position:absolute;right:64px;top:52px;color:#A79E8C}
#t09 .qlabel{display:inline-block;margin-left:14px;background:#241C12;color:#FFDF5E;font-weight:700;font-size:20px;padding:5px 16px;border-radius:8px;transform:rotate(-2deg);letter-spacing:.08em;vertical-align:middle}
#t09 .stamp{position:absolute;right:58px;top:94px;border:3px dashed #FF5A36;color:#E5482B;background:rgba(255,255,255,.75);transform:rotate(5deg);text-align:center;font-weight:700;font-size:19px;line-height:1.35;padding:8px 15px;border-radius:10px;letter-spacing:.04em}
#t09 h1{font-family:'NSerif';font-weight:700;font-size:60px;line-height:1.36;margin-top:24px;color:#241C12}
#t09 h1 em{color:#E5482B}
#t09 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#t09 .q{margin-top:22px;font-family:'NSerif';font-weight:500;font-size:28px;line-height:1.78;color:#2E271E;text-align:justify}
#t09 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#t09 .bot{position:absolute;left:0;top:906px;width:1080px;padding:0 64px;z-index:3}
#t09 .bh{margin-bottom:4px}
#t09 h2{font-family:'NSerif';font-weight:700;font-size:38px;color:#241C12;letter-spacing:.02em;display:flex;align-items:center}
#t09 .five{display:inline-flex;width:52px;height:52px;border-radius:50%;background:#FF5A36;color:#FFF8EC;align-items:center;justify-content:center;font-family:'NSerif';font-weight:700;font-size:30px;margin:0 10px;transform:rotate(-6deg);flex:none}
#t09 .row{display:flex;align-items:baseline;padding:11px 0;border-bottom:2px dashed rgba(40,30,10,.32)}
#t09 .row:nth-last-of-type(1){border-bottom:none}
#t09 .no{width:52px;font-family:'NSerif';font-weight:700;font-size:22px;color:#B23311;flex:none}
#t09 .label{width:154px;font-family:'NSerif';font-weight:700;font-size:28px;color:#241C12;flex:none;line-height:1.35}
#t09 .desc{font-size:22px;line-height:1.45;color:rgba(36,28,10,.86)}
#t09 .desc b{color:#B23311;font-weight:700}
#t09 .stats{display:flex;margin-top:12px;padding-top:12px;border-top:2px solid rgba(40,30,10,.4)}
#t09 .st{flex:1;display:flex;flex-direction:column}
#t09 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#B23311;line-height:1.25}
#t09 .num small{font-size:17px;margin-left:2px}
#t09 .cap{font-size:17px;color:rgba(50,38,12,.68);margin-top:2px}
#t09 .foot{position:absolute;left:64px;bottom:18px;font-size:16px;letter-spacing:.14em;color:rgba(60,44,14,.58);z-index:3}
#t09 .arrow{position:absolute;inset:0;z-index:2}
#t09 .sp1{left:958px;top:700px;width:40px;height:40px;transform:rotate(10deg);z-index:4}
#t09 .sp2{left:24px;top:772px;width:34px;height:34px;transform:rotate(-12deg);z-index:4}
""".replace("CLIP29", CLIP29)

# ---------- T10 粗描边对话泡 ----------
css["T10"] = """
#t10{background:#FFE7EF;color:#1F1B19}
#t10 .plus{position:absolute;inset:0;background-image:radial-gradient(#F6BFD4 2.6px,transparent 3.2px);background-size:32px 32px}
#t10 .bub1{position:absolute;left:46px;top:50px;width:988px;height:756px;background:#FFFDF8;border:5px solid #1F1B19;border-radius:46px;box-shadow:12px 12px 0 #1F1B19;padding:44px 54px 0;transform:rotate(-.7deg)}
#t10 .bub1:after{content:"";position:absolute;left:114px;bottom:-36px;width:54px;height:54px;background:#FFFDF8;border-right:5px solid #1F1B19;border-bottom:5px solid #1F1B19;transform:rotate(45deg)}
#t10 .kick{color:#E5482B}
#t10 .by{float:right;color:#8F8580;margin-top:2px}
#t10 .qlabel{display:inline-block;margin-left:12px;background:#FFE15A;color:#1F1B19;font-weight:700;font-size:19px;padding:4px 15px;border-radius:999px;border:3px solid #1F1B19;box-shadow:3px 3px 0 #1F1B19;transform:rotate(-2deg);letter-spacing:.06em;vertical-align:middle}
#t10 h1{font-family:'NSerif';font-weight:700;font-size:58px;line-height:1.34;margin-top:20px;color:#1F1B19}
#t10 h1 em{color:#E5482B}
#t10 mark{background:linear-gradient(180deg,transparent 12%,#FFDF5E 12%,#FFDF5E 90%,transparent 90%);padding:0 8px}
#t10 .q{margin-top:20px;font-family:'NSerif';font-weight:500;font-size:26.5px;line-height:1.74;color:#2E271E;text-align:justify}
#t10 .q .hl{font-weight:700;color:#1F1A14;background:linear-gradient(180deg,transparent 56%,#FFDF5E 56%);padding:0 2px}
#t10 .pillz{position:absolute;right:44px;top:24px;background:#FF5A36;color:#FFF8EC;font-weight:700;font-size:22px;padding:9px 24px;border-radius:999px;border:4px solid #1F1B19;box-shadow:5px 5px 0 #1F1B19;transform:rotate(5deg);letter-spacing:.03em;z-index:4}
#t10 .bub2{position:absolute;left:62px;top:858px;width:956px;height:518px;background:#93E8CF;border:5px solid #1F1B19;border-radius:44px;box-shadow:12px 12px 0 #1F1B19;padding:40px 50px 32px;transform:rotate(.5deg)}
#t10 .bh{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px}
#t10 h2{font-family:'NSerif';font-weight:700;font-size:37px;color:#1F1B19;letter-spacing:.02em;display:flex;align-items:center}
#t10 .five{display:inline-flex;width:50px;height:50px;border-radius:50%;background:#FFE15A;border:3px solid #1F1B19;align-items:center;justify-content:center;font-family:'NSerif';font-weight:700;font-size:30px;margin:0 8px;flex:none;transform:rotate(-6deg)}
#t10 .mini{background:#FFE15A;border:3px solid #1F1B19;border-radius:999px;padding:5px 15px;font-weight:700;font-size:19px;transform:rotate(-4deg);letter-spacing:.06em;box-shadow:3px 3px 0 #1F1B19;flex:none}
#t10 .row{display:flex;align-items:baseline;padding:8px 0;border-bottom:2px dashed rgba(31,27,25,.28)}
#t10 .row:nth-last-of-type(1){border-bottom:none}
#t10 .no{display:inline-block;background:#1F1B19;color:#FFE15A;border-radius:8px;padding:2px 2px;font-family:'NSerif';font-weight:700;font-size:18px;margin-right:12px;transform:rotate(-3deg);width:46px;text-align:center;flex:none;line-height:1.4}
#t10 .label{width:150px;font-family:'NSerif';font-weight:700;font-size:27px;color:#1F1B19;flex:none;line-height:1.35}
#t10 .desc{font-size:21.5px;line-height:1.5;color:rgba(31,27,25,.86)}
#t10 .desc b{background:#FFE15A;color:#1F1B19;font-weight:700;padding:0 4px;border-radius:4px}
#t10 .stats{display:flex;margin-top:8px;padding-top:12px;border-top:4px solid #1F1B19}
#t10 .st{flex:1;display:flex;flex-direction:column}
#t10 .num{font-family:'NSerif';font-weight:700;font-size:30px;color:#1F1B19;line-height:1.25}
#t10 .num small{font-size:17px;margin-left:2px}
#t10 .cap{font-size:17px;color:rgba(31,27,25,.66);margin-top:2px}
#t10 .arrow{position:absolute;inset:0;z-index:5}
#t10 .sp1{left:948px;top:798px;width:40px;height:40px;transform:rotate(12deg);z-index:5}
#t10 .sp2{left:22px;top:952px;width:32px;height:32px;transform:rotate(-10deg);z-index:5}
#t10 .foot{position:absolute;left:70px;bottom:12px;font-size:16px;letter-spacing:.14em;color:#9C8490;z-index:5}
"""


# ============================================================
# 各模板渲染（T01-T10）
# ============================================================
def render(tid, C):
    P = prompt_html(C)
    R = rows_html(C)
    S = stats_html(C)
    NAME = dict((k, n) for k, n, _, _ in STYLES)[tid]

    if tid == "T01":
        return f"""
<section class="pg" id="t01"><div class="grain"></div>
<div class="card"><span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span>
<h1>{C['title']}</h1>
<div class="q">{P}</div></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none"><path d="M690 700 C 772 712, 806 752, 792 822" stroke="#5B4A2E" stroke-width="3.6" stroke-linecap="round"/><path d="M772 808 L 792 830 L 812 806" stroke="#5B4A2E" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="blob"><h2>{sec_title(C)}</h2>{mini_html(C)}</div>
<div class="stats">{S}</div>
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T02":
        return f"""
<section class="pg" id="t02"><div class="grain"></div>
<div class="top"><span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
<h1>{C['title']}</h1>
<div class="q">{P}</div></div>
<div class="bot"><div class="bh"><h2>{sec_title(C)}</h2><span class="bt">WHAT IT DOES</span></div>
<div class="rows">{R}</div>
<div class="stats">{S}</div></div>
</section>"""

    if tid == "T03":
        return f"""
<section class="pg" id="t03"><div class="grain"></div>
<div class="b1"><span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
<h1>{C['title']}</h1>
<div class="q">{P}</div></div>
<div class="side"><b>{C['side_title']}</b><span>{C['side_note']}</span></div>
<svg class="doodle" width="200" height="200" viewBox="0 0 280 280" fill="none"><circle cx="130" cy="130" r="92" stroke="#245043" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/><path d="M96 150 C 120 108, 160 104, 186 132" stroke="#245043" stroke-width="4" stroke-linecap="round"/><path d="M170 112 L 189 134 L 160 142" stroke="#245043" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="b2"><h2>{sec_title(C)}</h2>{R}<div class="stats">{S}</div></div>
</section>"""

    if tid == "T04":
        return f"""
<section class="pg" id="t04"><div class="dots"></div>
<div class="paperwrap">
  <div class="paper"><span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
  <h1>{C['title']}</h1>
  <div class="q">{P}</div></div>
  <div class="pill p1">{C['tag_main']}</div>
  <div class="pill p2">{C['tag_alt']}</div>
</div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M796 742 C 858 758, 882 790, 860 834" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round"/>
  <path d="M840 822 L 858 836 L 873 814" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
{spark("#FF8A3D", "sp1")}
{spark("#E5482B", "sp2")}
<div class="blob">
  <div class="bh"><span class="tag">{C['section_tag']}</span><h2>{sec_title(C)}</h2></div>
  {R}
  <div class="stats">{S}</div>
</div>
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T05":
        return f"""
<section class="pg" id="t05">
<div class="top">
  <div class="tape">{C['kicker']} · {C['byline']}</div>
  <div class="qlabel">{C['qlabel']}</div>
  <div class="badge"><b>{C['badge_big']}</b><span>{C['badge_small']}</span></div>
  <h1>{C['title']}</h1>
  <div class="q">{P}</div>
</div>
{spark("#FF5A36", "sp1")}
{spark("#FFD23F", "sp2")}
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M906 732 C 962 754, 978 792, 950 836" stroke="#241C12" stroke-width="4.4" stroke-linecap="round"/>
  <path d="M928 824 L 948 840 L 964 816" stroke="#241C12" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<div class="bot">
  <div class="bh"><span class="tag">{C['section_tag']}</span><h2>{sec_title(C)}</h2></div>
  {R}
  <div class="stats">{S}</div>
</div>
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T06":
        circles = "".join(f'<i style="left:{i*108-10}px"></i>' for i in range(10))
        return f"""
<section class="pg" id="t06">
<div class="top"><span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
  <div class="tape">{C['tag_main']}</div>
  <h1>{C['title']}</h1>
  <div class="q">{P}</div>
</div>
<div class="panel"></div>
<div class="scallops">{circles}</div>
<div class="sticker">{C['tag_alt'][:2]}<b>{C['tag_alt'][2:]}</b></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M884 716 C 920 748, 922 782, 896 808" stroke="#1E1A14" stroke-width="4.4" stroke-linecap="round"/>
  <path d="M878 790 L 895 810 L 915 790" stroke="#1E1A14" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
{spark("#FF5A36", "sp1")}
{spark("#FFD23F", "sp2")}
<div class="inner">
  <h2>{sec_title(C, "span")}</h2>
  {R}
  <div class="stats">{S}</div>
</div>
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T07":
        return f"""
<section class="pg" id="t07"><div class="gridbg"></div>
<div class="note1"><span class="kick">{C['kicker']}</span><span class="by">{C['byline']}</span>
  <h1>{C['title']}</h1>
  <div class="q">{P}</div>
</div>
<div class="tape t1"><span>{C['qlabel']}</span></div><div class="tape t2"></div><div class="tape t3"></div>
<div class="note2">
  <div class="bh"><span class="tag">{C['section_tag']}</span><h2>{sec_title(C)}</h2></div>
  {R}
  <div class="stats">{S}</div>
</div>
<div class="sticker"><span>替你干</span><b>{C['sec_big']} 件事</b></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M300 806 C 268 824, 270 852, 310 858" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round"/>
  <path d="M290 842 L 312 860 L 320 834" stroke="#3B2E1C" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
{spark("#FF5A36", "sp1")}
{spark("#6FAFFF", "sp2")}
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T08":
        return f"""
<section class="pg" id="t08">
<span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
<div class="tag">{C['tag_main']}</div>
<h1>{C['title']}</h1>
<div class="q">{P}</div>
<div class="disc"></div>
<div class="bh"><span>{C['section_tag']}</span>{sec_title(C, "b")}</div>
<div class="dcontent">
  {R}
  <div class="stats">{S}</div>
</div>
{spark("#FF5A36", "sp1")}
{spark("#FFD23F", "sp2")}
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T09":
        return f"""
<section class="pg" id="t09">
<div class="botbg"></div>
<div class="paperwrap"><div class="paper">
  <span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
  <div class="stamp">{C['stamp']}</div>
  <h1>{C['title']}</h1>
  <div class="q">{P}</div>
</div></div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M896 742 C 934 780, 932 828, 898 860" stroke="#241C12" stroke-width="4.4" stroke-linecap="round"/>
  <path d="M880 842 L 896 862 L 918 844" stroke="#241C12" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
{spark("#FF5A36", "sp1")}
{spark("#FFD23F", "sp2")}
<div class="bot">
  <div class="bh"><h2>{sec_title(C, "five")}</h2></div>
  {R}
  <div class="stats">{S}</div>
</div>
<div class="foot">{C['foot']}</div>
</section>"""

    if tid == "T10":
        return f"""
<section class="pg" id="t10"><div class="plus"></div>
<div class="bub1"><span class="kick">{C['kicker']}</span><span class="qlabel">{C['qlabel']}</span><span class="by">{C['byline']}</span>
  <h1>{C['title']}</h1>
  <div class="q">{P}</div>
</div>
<div class="pillz">{C['kicker']} · {C['badge_big']} 字</div>
<div class="bub2">
  <div class="bh"><h2>{sec_title(C, "five")}</h2><span class="mini">{C['section_tag']}</span></div>
  {R}
  <div class="stats">{S}</div>
</div>
<svg class="arrow" viewBox="0 0 1080 1440" fill="none">
  <path d="M292 812 C 330 836, 352 848, 390 844" stroke="#1F1B19" stroke-width="5" stroke-linecap="round"/>
  <path d="M368 826 L 392 844 L 366 858" stroke="#1F1B19" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
{spark("#FF5A36", "sp1")}
{spark("#1F1B19", "sp2")}
<div class="foot">{C['foot']}</div>
</section>"""

    raise ValueError(tid)


# ============================================================
# 组装 / CLI
# ============================================================
def build(ids, content, out_path):
    order = [k for k, _, _, _ in STYLES]
    ids = [i.upper() for i in ids] if ids else order
    body = "".join(render(i, content) for i in ids)
    used_css = "".join(css[i] for i in ids)
    # 字体用相对路径，随输出文件位置自动计算（避免 --out 到子目录时字体 404 回退系统字体）
    fonts_dir = os.path.normpath(os.path.join(HERE, "..", "fonts"))
    out_dir = os.path.dirname(os.path.abspath(out_path))
    font_rel = os.path.relpath(fonts_dir, out_dir).replace("\\", "/") + "/"
    fonts_css = FONTS.replace("@@FB@@/", font_rel)
    html_doc = (
        "<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>"
        f"<title>小红书海报模板库 · 最终10款</title><style>{fonts_css}{used_css}</style></head>"
        f"<body style='margin:0'>{body}</body></html>"
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_doc)
    return ids

REQUIRED = ["kicker","brand","role","byline","foot","qlabel","title","prompt","tag_main","tag_alt",
            "badge_big","badge_small","stamp","side_title","side_note","section_tag","sec_pre","sec_big",
            "sec_post","rows","mini","stats"]

def _plain(h):
    return re.sub(r"<[^>]+>", "", h or "").strip()

def check(C):
    """返回 (问题列表, 提示列表)。问题=必须改，提示=警告。"""
    err, warn = [], []
    miss = [k for k in REQUIRED if k not in C or C[k] in ("", None, [])]
    if miss:
        err.append("缺少字段: " + ", ".join(miss))
        return err, warn
    # 原文
    if not isinstance(C["prompt"], list):
        err.append("prompt 必须是 [[文本, 0/1], ...] 列表")
        return err, warn
    for seg in C["prompt"]:
        if not (isinstance(seg, (list, tuple)) and len(seg) == 2 and isinstance(seg[0], str) and seg[1] in (0, 1)):
            err.append(f"prompt 片段格式应为 [文本, 0/1]：{seg!r}")
    if err:
        return err, warn
    txt = "".join(seg[0] for seg in C["prompt"])
    n = len(txt)
    if n == 0:
        err.append("prompt 为空")
    if n > 300:
        warn.append(f"原文 {n} 字：超过 300 字只有 T02 / T10 放得下，先用它们试排")
    if "  " in txt:
        warn.append("原文里出现连续空格，核对是否误敲")
    # 字数标注必须等于原文长度（含标点）
    for key in ("tag_main", "badge_big", "stamp", "side_note"):
        nums = re.findall(r"\d+", _plain(C[key]) if key != "badge_big" else str(C[key]))
        if not nums:
            warn.append(f"{key} 里没有字数标注：{C[key]!r}")
        elif int(nums[0]) != n:
            err.append(f"{key} 字数 {nums[0]} != 原文实际 {n} 字")
    # 海报名标题（去标签后的纯文本）
    tlen = len(_plain(C["title"]))
    if tlen > 20:
        warn.append(f"海报标题 {tlen} 字，偏长（建议 ≤20，超过 2-3 行容易压版）")
    # 5 条拆解 / 极简版 / 4 数据
    if not (isinstance(C["rows"], list) and len(C["rows"]) == 5):
        err.append(f"rows 必须 5 条，当前 {len(C['rows']) if isinstance(C['rows'], list) else '?'}")
    for r in C["rows"]:
        if not (isinstance(r, (list, tuple)) and len(r) == 3):
            err.append(f"rows 每条须为 [编号, 小标题, 说明]：{r!r}"); continue
        if len(str(r[1])) > 5:
            warn.append(f"rows {r[0]} 小标题「{r[1]}」{len(str(r[1]))} 字符（>5 在 150px 列里易换行）")
        dl = len(_plain(r[2]))
        if dl > 30:
            err.append(f"rows {r[0]} 说明 {dl} 字，会溢出（≤30，建议 ≤24）：{_plain(r[2])}")
        elif dl > 24:
            warn.append(f"rows {r[0]} 说明 {dl} 字（建议 ≤24）：{_plain(r[2])}")
    if not (isinstance(C["mini"], list) and len(C["mini"]) == 5):
        err.append("mini 必须 5 条（对应 T01 黄色块）")
    else:
        for m in C["mini"]:
            if not (isinstance(m, (list, tuple)) and len(m) == 3):
                err.append(f"mini 每条须为 [编号, 标签, 要点]：{m!r}")
            elif len(str(m[1])) > 5:
                warn.append(f"mini {m[0]} 标签「{m[1]}」偏长（建议 ≤5 字符）")
    if not (isinstance(C["stats"], list) and len(C["stats"]) == 4):
        err.append("stats 必须 4 条（对应底部 4 个数据）")
    else:
        for st in C["stats"]:
            if not (isinstance(st, (list, tuple)) and len(st) == 3):
                err.append(f"stats 每条须为 [数字, 单位, 说明]：{st!r}"); continue
            if len(str(st[2])) > 10:
                warn.append(f"stats「{st[2]}」{len(str(st[2]))} 字（建议 ≤10，4 列会挤）")
    # 编号一致（kicker / foot 的 0x 与篇号）
    k = re.search(r"(\d+)", C["kicker"]); f = re.search(r"(\d+)", C["foot"])
    if k and f and k.group(1) != f.group(1):
        err.append(f"编号不一致：kicker={C['kicker']!r} vs foot 编号={f.group(1)}")
    if C["brand"] not in C["byline"] or C["brand"] not in C["foot"]:
        err.append("署名/页脚缺少品牌名 brand")
    if C["role"] not in C["foot"]:
        err.append("页脚缺少身份 role")
    if C["qlabel"] != "提示词原文":
        warn.append(f"上区标签是 {C['qlabel']!r}，系列默认「提示词原文」")
    return err, warn


def check_posts(posts_dir=None):
    """批量校验 posts/P*/ ：content.json 是否全量 + check() + 笔记文案.md 正文是否等于原文。"""
    posts_dir = posts_dir or os.path.join(HERE, "posts")
    bad = 0
    dirs = sorted(d for d in os.listdir(posts_dir) if os.path.isdir(os.path.join(posts_dir, d)) and d.startswith("P"))
    if not dirs:
        print("没有找到 posts/P* 目录"); return 1
    for d in dirs:
        base = os.path.join(posts_dir, d)
        jp = os.path.join(base, "content.json"); mp = os.path.join(base, "笔记文案.md")
        errs, warns = [], []
        if not os.path.exists(jp):
            errs.append("缺 content.json"); C = None
        else:
            C = json.load(open(jp, encoding="utf-8"))
            left = [k for k in REQUIRED if k not in C]
            if left:
                errs.append("content.json 非全量，缺: " + ", ".join(left))
            e, w = check(C); errs += e; warns += w
        if not os.path.exists(mp):
            errs.append("缺 笔记文案.md")
        elif C:
            md = open(mp, encoding="utf-8").read()
            p = "".join(t for t, _ in C["prompt"])
            if "可直接复制）" not in md or "#" not in md:
                errs.append("笔记文案.md 结构不完整（需含「可直接复制）…」正文块与话题行）")
            else:
                body = md.split("可直接复制）")[1].split("\n#")[0].strip()
                if body != p:
                    errs.append(f"正文与原文不一致（正文 {len(body)} 字 / 原文 {len(p)} 字）")
            if C["brand"] not in md or C["role"] not in md:
                errs.append("笔记文案.md 缺少「無事不AI · 职场提示词专家」署名行")
            if not any(n in md for n in re.findall(r"\d+", C["kicker"])):
                pass
        flag = "PASS" if not errs else f"FAIL（{len(errs)} 项）"
        print(f"[{flag}] {d}" + (f"  ⚠ {len(warns)} 条提示" if warns else ""))
        for w in warns: print("    ! " + w)
        for e in errs: print("    ✗ " + e)
        bad += 1 if errs else 0
    print(f"posts 校验：{len(dirs) - bad}/{len(dirs)} 通过")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="逗号分隔，如 T04,T07；留空=全部")
    ap.add_argument("--json", default="", help="外部 JSON 覆盖文案（建议全量）")
    ap.add_argument("--out", default=os.path.join(HERE, "preview.html"))
    ap.add_argument("--check", action="store_true", help="只做文案校验，不出 HTML")
    ap.add_argument("--dump", default="", help="把当前文案导出为 JSON（供新帖存档）")
    ap.add_argument("--check-posts", action="store_true", help="批量校验 posts/P*/（content.json + 正文=原文）")
    a = ap.parse_args()
    if a.check_posts:
        raise SystemExit(check_posts())
    C = dict(DEFAULT_CONTENT)
    if a.json:
        with open(a.json, "r", encoding="utf-8") as f:
            ext = json.load(f)
        if isinstance(ext, dict):
            left = [k for k in C if k not in ext]
            if left:
                print("⚠ 外部 JSON 未包含字段（将沿用默认内容，务必确认）: " + ", ".join(left))
            C.update(ext)
    if a.dump:
        with open(a.dump, "w", encoding="utf-8") as f:
            json.dump(C, f, ensure_ascii=False, indent=2)
        print("dumped ->", a.dump)
        return
    err, warn = check(C)
    if a.check:
        for w in warn: print("  ! " + w)
        for e in err: print("  ✗ " + e)
        print("check: " + ("PASS" if not err else f"FAIL（{len(err)} 项）"))
        raise SystemExit(0 if not err else 1)
    if err:
        print("文案校验未通过（先修，或用 --check 看详情）:")
        for e in err: print("  ✗ " + e)
        raise SystemExit(1)
    for w in warn: print("  ! " + w)
    ids = [x.strip() for x in a.only.split(",") if x.strip()] or None
    done = build(ids, C, a.out)
    print("built:", ", ".join(done), "->", a.out)

if __name__ == "__main__":
    main()
