# 提示词情报简报 · 2026-12-24

> **角色**：提示词情报分析员｜**领域**：不限（全领域）｜**渠道**：X / YouTube / GitHub / Reddit / 中文社区
> **窗口**：2026-11-25 ～ 2026-12-24（近 30 天）｜**口径**：热度仅作线索，按「复用 / 证据 / 时效 / 适配」四维质量分降序；一手优先，二手回溯标注，缺口披露，禁编造、宁缺毋滥。
>
> **本期核心判断**：近 30 天唯一集中爆发的一手新帖主线，是 **2026-12-21 Anthropic 发布 Claude Opus 5.6** 后 24 小时内的 X 实机作品潮——大量作者公开了完整提示词原文，且带可量化浏览/赞/收藏。这批「自我验收 / 放权 / 结构约束」类提示词，方法论价值远高于刷屏的「一句话出题」。

---

## 一、主榜：近 30 天高质量可复制提示词（按四维质量分降序）

评分（各 1–5 分，满分 20）：**复用**＝跨任务可套用；**证据**＝一手原文完整度＋出处可溯＋结果佐证；**时效**＝窗口内且贴合当前模型；**适配**＝对中文创作者 /「無事不AI」内容生产的适配度。

> **日期说明**：Claude Opus 5.6 官方发布日为 **2026-12-21**（精确，多源交叉确认）；下列 X 一手作品原帖发布于 12-21～12-23 之间，**具体发布日待核**（汇编文发布于 2026-12-23 07:39，未逐条标注原帖时刻）。凡精确日期均单列标明。

---

### 01｜「质量拉满·自我返工」万能后缀　**20 分**（复用5·证据5·时效5·适配5）
- **一手出处**：X `@DaLucasGonzalez`（作品《电影级短片》，中文圈 @dotey 转发）
- **日期**：2026-12-21～23（具体日待核）｜**量级**：44.1 万浏览 · 1,930 赞 · 1,153 收藏
- **原文（英文逐字）**：
```
Make it good enough to impress someone who does this for a living. Keep rendering it, zooming in and fixing whatever looks worst. When you think you're done, treat that as your first draft, have a fresh subagent critique it like a picky expert, then do another full pass
```
- **中文大意**：做到足以打动以此为生的专业人士；反复渲染、放大、专修最丑处；把「你以为做完了」当初稿，换一个全新子代理像挑剔专家般批一遍，再完整打磨一轮。
- **观点 / 为什么第一**：全场唯一**不挑任务的万能后缀**——3D、前端、PPT、文案都能贴末尾。它把「一次生成」升级为「自我验收＋子代理返工」，是本轮最有复用价值的元指令。
- **汇编（二手）**：公众号「佳木 AI探险家」2026-12-23《Claude 5.6 刷屏 24 小时》第 05 条；一手可回溯 X 作者账号。

### 02｜官方方法论：给目标结果＋评分方法，把实现途径留给模型　**19 分**（5·5·5·4）
- **一手出处**：Anthropic 官方 `Getting the most out of Opus 5.6`，作者 Addy Osmani（@addyosmani）｜**精确日期**：2026-12-21
- **量级**：官方发布指南，52NLP 2026-12-22 全文翻译；含电路板任务、`classify.py` 任务等完整可复制提示词
- **原文（节选，英文逐字）**：
```
在这个文件夹中编写classify.py,让python3 classify.py photo.png能够输出一张64×64照片属于classes.txt中的哪一类。given/中每类有一张示例照片,RULES.md说明评分方法。请通过训练神经网络实现;也可以使用你自己的代码生成图像,例如绘图,作为训练数据。总共给你2小时。
```
（同文电路板任务：「从现在起你有20分钟，timeleft命令会显示剩余时间。没有人会回答问题。……我们会从三个方面审阅文档：是否完整、每一项需求是否可测量、以及是否避免预先作出设计选择。」）
- **观点**：这是本窗口**证据最硬的一条**（官方一手＋精确日期＋对照实验）。核心心法：描述「好结果长什么样」＋建立「可评分的方法」，把步骤留给它；并明示时限与「无人应答」，逼模型自主决策。
- **二手回溯**：52nlp.cn《Anthropic官方指南：如何用好Opus 5.6》2026-12-22。

### 03｜「沙海巨鲸」画风波纹切换＋天空巨型地标　**19 分**（4·5·5·5）
- **一手出处**：X `@Ltlisgood`｜**日期**：2026-12-21～23（具体日待核）｜**量级**：3.6 万浏览 · 426 赞 · 163 收藏
- **原文（英文逐字）**：
```
Build a browser game
You play a giant whale swimming through a sea of sand: hold to dive, release to breach.
A big slam sends out a huge wave that re-renders the whole world in a new art style as it passes:
realistic desert > ink comic > galaxy with a black hole > cyberpunk city.
In the city, the whale becomes a car on an elevated highway.
Every world needs one colossal landmark in the sky, like a giant sun, for scale.
Make it fast and surreal, with cinematic cameras.
```
- **观点**：教科书级结构——核心交互只有「按住/松开」两个动作，靠「画风波纹切换＋天空巨型地标建立尺度感」撑起极高艺术感染力。**对做海报/系列视觉内容启发最大**，可直接迁移到品牌视觉、选题封面。
- **二手回溯**：同上汇编文第 15 条。

### 04｜「TORCHLIGHT DEPTHS」负面约束＋自走演示 6 条硬标准　**18 分**（4·5·5·4）
- **一手出处**：X `@loktar00`（评论区公开 9000+ 字符完整原文）｜**日期**：2026-12-21～23（具体日待核）｜**量级**：3.3 万浏览 · 614 赞 · **493 收藏**（收藏点赞比近 0.8，宝藏贴）
- **原文（节选核心可复制段，英文逐字）**：
```
ATTRACT MODE QUALITY (REQUIRED, in addition to everything else said about attract mode): the self-playing demo must look like a skilled player is really playing... The AI must (1) move with the real gait and the real physics, exactly as the player would... never teleports and never cheats; (2) choose purposeful targets... along a real path that goes around obstacles, walls and props, never through them; (3) show EVERY core mechanic of the game within about 60 seconds... (4) make visible progress... add a watchdog that, when no progress has happened for 6 seconds, picks a new goal; (5) vary its behaviour with a seeded generator... (6) never block the first-input hand-over: any key, click or touch ends the demo cleanly...
```
- **缺口披露**：完整原文 9000+ 字符，此处仅附「自走演示」核心段；完整版见一手 X 评论区 / 汇编文第 17 条。
- **观点**：**长提示词工程范本**。最值得抄走两段结构：①负面约束（禁廉价泛光/雾霾/塑料感）；②自走演示 6 条硬标准（真实物理不瞬移、60 秒展示全部机制、6 秒看门狗、无缝接管）。可迁移到任何「自动演示/自动巡检」类任务。

### 05｜「Dusk sim」QUALITY BAR：自起无头浏览器截图自检　**18 分**（4·5·5·4）
- **一手出处**：X `@vib3coded`（评论区公开近 4000 字完整原文）｜**日期**：2026-12-21～23（具体日待核）｜**量级**：2.5 万浏览 · 451 赞 · 219 收藏
- **原文（节选「质量底线」段，英文逐字）**：
```
Build "Dusk sim": a pixel-art fighter-jet flying toy that runs in the browser as one self-contained HTML file. No libraries and no image assets: raw WebGL2 for the world, Canvas 2D for the cockpit, everything drawn by code...
```
（末尾 QUALITY BAR：「集成显卡也要流畅，掉帧时自动降内部分辨率；交付前先在无头浏览器里跑起来，截齐三个视角和导弹命中画面，修掉任何不对劲的地方，并模拟几分钟随机飞行与按键确保零报错。」）
- **缺口披露**：完整原文近 4000 字，此处节选开头与质量底线；完整版见一手 X 评论区 / 汇编文第 19 条。
- **观点**：与 01 呼应，「让模型自己看结果、自己返工」的落地写法——**把「自检清单」写进提示词末尾**，是拉开成品上限的关键。

### 06｜「官网链接→动态图形宣传片」零门槛工作流　**18 分**（5·4·5·4）
- **一手出处**：X `@DamianoNotes`（effort: high）｜**日期**：2026-12-21～23（具体日待核）｜**量级**：2.6 万浏览 · 269 赞 · **259 收藏**（收藏点赞比近 1:1）
- **原文（英文逐字）**：
```
make graphic motion video for [填入你的产品网页链接]
```
- **观点**：极简但**复用性极高**，收藏率说明实用性被高度认可——给一个落地页链接，模型自抓品牌色/卖点/截图编排成宣传片。适合独立开发者与营销团队，可迁移为「把我的公众号文章/项目页做成一条片头」。

### 07｜「全放权·自我介绍预告片」　**17 分**（4·4·5·4）
- **一手出处**：X `@_Ayoussef2`（Claude Code, High）｜**日期**：2026-12-21～23（具体日待核）｜**量级**：7,606 浏览 · 76 赞 · 37 收藏
- **原文（英文逐字）**：
```
Make a trailer to introduce yourself. Do whatever you want, go all out. Don't ask me anything. I just want to be shocked by the result.
```
- **观点**：把「introduce yourself」换成 `my product / my portfolio / my 2026 recap` 即可复用；零素材全代码出片，是「放权式提示词」的最低门槛样板。

### 08｜「导演权限」MV：不写死分镜，挖标题里的隐喻　**17 分**（3·5·5·4）
- **一手出处**：X `@kieranklaassen`｜**日期**：2026-12-21～23（具体日待核）｜**量级**：1.4 万浏览 · 120 赞 · 62 收藏
- **原文（英文逐字，保留作者原始拼写）**：
```
Make a music video for this track by me, Kieran Klaassen. Make it speical, make it capture the essenc eof th emusic, make it stylish, direct it.
```
- **观点**：模型把曲名 `Enisul` 倒读成法语 `l'usine`（工厂），据此构思出成人/孩童倒置世界在曲终合为字母「i」的叙事。启发：**给「导演权限（direct it）」而非分镜表**，让模型从你的标题与节奏里挖隐喻——适合个人创作、品牌故事、年终回顾。

### 09｜「先查真实布局→变形机甲」信息检索＋空间理解＋物理　**17 分**（4·5·5·3）
- **一手出处**：X `@simonw`（Simon Willison）｜**日期**：2026-12-21～23（具体日待核）｜**量级**：5.7 万浏览 · 613 赞 · 121 收藏
- **原文（英文逐字）**：
```
Research detailed diagram maps of the layout of SFO airport, and then build me an animation where the airport terminal buildings all stand up together into a giant stomping mech robot and stomp around a bit, make sure the physics of the animation are credible
```
- **观点**：「先检索真实资料→再做可信物理变形」的三段式；把 SFO 换成故宫/公司园区/高铁站即成自带传播力的城市变形动画。作者实测经验：这类场景**别强限 SVG**，放开用 3D/Canvas 效果好一大截。

### 10｜「鹈鹕骑自行车·做到极致」经典基准新用法　**16 分**（3·5·5·3）
- **一手出处**：X `@dotey`（宝玉，配合 Blender）｜**日期**：2026-12-21～23（具体日待核）｜**量级**：3.9 万浏览 · 184 赞 · 71 收藏
- **原文（英文逐字，12 词）**：
```
A pelican riding a bicycle. Take it as far as it can possibly go.
```
- **观点**：「鹈鹕骑自行车」是 AI 圈老基准题（**旧梗新用**），本次新意在后半句「Take it as far as it can possibly go」——把上限完全交还模型。适合做新模型测评与「一句话上限」演示。另据 aitop.news（交叉源 11 家）@FinanceYF5 用同句对比 Opus 4.5 与 5.6，5.6 自行补完人设/剧情/音乐。

> **热度反例（刻意不列主榜）**：本窗口浏览最高的两条——`@xQc_dailyy`「Make a game about a mouse on a cheese wheel」（234.5 万浏览·14,059 赞）与 `@Leo_Elory`「build me a big wave surfing game」（146.7 万浏览·12,198 赞）——因提示词仅一句话、可复用方法论信息量低，按「热度仅作线索、质量分降序」原则不进主榜，仅在此披露，避免「唯热度论」。

---

## 二、旧帖新热单列（不计入「最新」主榜）

| 条目 | 原始发布日（精确） | 近期热度 / 动态 | 说明 |
|---|---|---|---|
| `mattpocock/skills`·grill-me | created **2026-02-03** | ★356,421，pushed 12-23 | 旧帖，持续霸榜第一；非窗口内新发布 |
| `obra/superpowers` | created **2025-10-09** | ★343,013，pushed 12-24 | 旧帖，680K+ 安装量 |
| `multica-ai/andrej-karpathy-skills` | created **2026-01-27** | ★242,917，pushed 04-20 | 旧帖，近期无更新 |
| `DietrichGebert/ponytail` | created **2026-06-12** | ★218,987，pushed 12-14 | 旧帖新热 |
| `pbakaus/impeccable` | created **2025-11-16** | ★130,282，pushed 12-24 | 旧帖新热 |
| `JuliusBrussee/caveman` | created **2026-04-04** | ★128,489，pushed 12-23 | 旧帖新热 |
| `blader/humanizer` | created 待核 | ★83,970 | 26 条去 AI 味模式，旧帖 |
| `ayghri/i-have-adhd` | created **2026-05-13** | ★67,619，pushed 12-10 | 旧帖 |
| `mvanhorn/last30days-skill` | created **2026-01-23** | ★87,174，pushed 12-24 | 旧帖新热 |
| `cathrynlavery/diagram-design` | created **2026-04-16** | ★83,828，pushed 12-22 | 旧帖新热 |
| ChatGPT 圣诞照片 24 条 | 潮流起于 **2025-12 下旬** | 2026-12 复用再热 | 旧帖新热，见 atlascloud.ai 汇编 |

> star 数为 2026-12-24 GitHub API 实时值；创建/推送日期为 API 精确值。详见 `TOP10_HOTTEST_PROMPTS.md`（这批评测的中文改写版）。

---

## 三、缺口披露（宁缺毋滥，不凑数）

| 渠道 | 核验结果 | 缺口标注 |
|---|---|---|
| **Reddit** | 定向检索 r/PromptEngineering 近 30 天，未命中可溯一手原帖；返回的多为商业博客（Atlas Cloud）、提示词库（YouMind/PromptHub） | **一手原文缺口，待核**；本期不列 Reddit 条目 |
| **YouTube** | Claude 5.6 演示视频大量存在，但作者未在视频描述公开可复制提示词原文 | **一手原文缺口，待核** |
| **中文社区·「100 倍 Prompt」** | 一手出处确凿：X `@Khazix0918`（数字生命卡兹克）**2026-12-08 10:24**（精确，AI 评分 74），实测优化 AIHOT 项目合并 9 个 PR；工作流＝Gemini 4 Neon 探索 / Claude 独立验证 / Codex 工程实现 | **万能模板原文缺口**：聚合页未给全文，需回溯 `x.com/i/article/2130124352570216448`；因不满足「附可复制原文」硬门槛，**不进主榜**，仅登记线索 |
| **GitHub** | 窗口内**无新发布**的顶流提示词；顶流 Skill 均为旧帖新热（已单列） | 无「最新」条目，非缺口 |
| **汇编溯源** | 主榜 01/03–10 的一手原文，经公众号「佳木 AI探险家」2026-12-23 汇编（**二手**）回溯至 X 一手作者账号，**未独立复跑**；个别 X 原帖确切时刻未逐条标注 | **具体发布日待核**；未复跑效果 |

---

## 四、痛点 / 争议 / 机会点

**痛点**
1. **「一次生成」已不够用**：模型能力拉平后，成品差距来自「自我验收＋返工」，但多数人仍停在「写一条长指令求一次到位」，不会写验收标准与子代理复核。
2. **提示词信息密度两极分化**：要么一句「做个游戏」靠模型兜底，要么 9000 字堆细节，缺少「结构清晰、可迁移」的中层范式（负面约束＋硬标准＋自检清单）。
3. **溯源难**：中文圈大量「爆款提示词」是二手转述、编造 star、删掉出处，读者无法判断是不是原文、哪天发、有没有实测。

**争议**
1. **「全放权」还是「强约束」**：@kieranklaassen／@_Ayoussef2 代表「别问、放手让模型发挥」；官方 Addy Osmani 与 TORCHLIGHT 代表「给目标＋评分方法＋硬标准」。 Both 成立，取决于任务是创意探索还是交付生产。
2. **安全门槛误伤**：新智元报道多伦多大学数学教授输入纯算术几何题被强制降级回旧版 Opus 5.5（密码学/代数几何上锁），「能力开放」与「安全限流」冲突明显。
3. **成本与「偏执」**：@Leo_Elory 用 $200 订阅做多个游戏只用三成周额度，但走 API 按量贵得多；模型「为一只鸟烧 72,674 token」「通宵发短信催插电」，过度思考带来成本与可控性问题。

**机会点**
1. **「万能后缀／自检清单」是最易涨粉的实用内容**：不挑领域、复制即用、效果直观，比炫技 3D 案例更贴合普通读者。
2. **「一手溯源＋精确日期」本身即差异化**：做一个「提示词情报站」，每条标出处/日期/量级/缺口，和满屏无出处搬运拉开身位——与「無事不AI」的专业人设高度一致。
3. **旧帖新热的中文改写＋适配**：35 万★ 的 grill-me、去 AI 味 humanizer 等，做「GitHub 顶流 Skill → 中文可直接用提示词」系列，权威背书硬、可长期复用。
4. **把「画风波纹切换 / 负面约束 / 自走演示 6 标准」迁移到 HR 与职场内容**：如「一份制度宣贯材料，按 3 种风格切换」「面试评价自动自检清单」，是独家交叉选题。

---

## 五、5 个选题（附「为什么现在发」＋时效锚点）

| # | 选题 | 为什么现在发 | 时效锚点 |
|---|---|---|---|
| 1 | **「一条后缀，让 AI 把你的 PPT/海报/文案自己改到能见人」**（01 自我返工后缀） | 本窗口最高复用价值，不挑任务、复制即用；「自我验收」正被全网讨论 | **12-21～23 爆发**，热度窗口约 7–10 天，宜本周内 |
| 2 | **「别再写步骤了：给 AI 一个目标＋一把尺子」**（02 官方方法论） | 官方一手、带对照实验，权威背书最硬，能立「懂行」人设 | **12-21 官方发布 → 12-22 中文全译**，窗口 7–14 天 |
| 3 | **「一个链接，官网秒变宣传片」**（06 零门槛工作流） | 收藏点赞比近 1:1，独立开发者/营销人刚需，实操门槛最低 | **12-21～23**，窗口约 7 天，适合快发 |
| 4 | **「100 倍 Prompt 到底神不神？把『妄想目标』套到 HR 场景实测」** | 中文原创高热＋9 个 PR 实证，跨界到 HR 是独家角度；但已过半程需抓紧 | **12-08 走红**，距今 16 天，窗口剩约 14 天，宜尽快 |
| 5 | **「复盘 Claude 5.6 刷屏 24 小时：拉开差距的从来不是提示词长度」** | 借势全网最大事件，用「热度反例＋四维评分」做深度盘点，最能体现情报站专业度 | **12-21 发布 / 12-23 集中爆发**，峰值 3–5 天内，越快越好 |

---

> **合规与诚实声明**：本简报所有提示词均为作者公开原文，逐条标注一手账号与可溯渠道；X 一手原帖具体发布时刻未逐条核实者一律标「待核」，未独立复跑效果，不编造出处、量级或亲测结论。star 与浏览/赞/收藏为指定快照时点数据，会随时间变化。
