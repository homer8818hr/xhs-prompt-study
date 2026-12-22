# 选题候选的提示词原文（供挑选）

> 用途：从下面挑一条作为 P04 的「提示词原文」。选中的原文做到**一字不改**（含占位符）；未选中仅留档。
> 字数为脚本实测（中文含标点 / 英文按词）。

---

## A. 公众号「首席人才官」《AI+招聘：HR必须掌握的高质量提示词技巧》

**场景**：把多位面试官的反馈合成一份结构化评估 · 中文 · **284 字**
链接：https://news.qq.com/rain/a/20250114A01Y5Y00

原文（一字未改，含 • 分点）：

> 请为申请【职位名称】的应聘者【应聘者姓名】生成一份综合面试反馈总结。整合以下面试官的反馈：【面试官1名字】、【面试官2名字】和【面试官3名字】。总结需包括以下内容：• 优势：汇总每位面试官提到的主要优点，特别是让他们印象深刻的技能、经验或个人品质。• 潜在不足：概述每位面试官提出的潜在不足或担忧，并提供具有建设性的反馈。• 文化契合度或补充性：评估每位面试官对应聘者与公司价值观和文化契合度的看法，包括他们提供的具体例子。• 总体推荐意见：综合所有面试官的反馈，给出是否推进下一步的建议，注明任何分歧意见及其理由。确保总结内容简洁、结构清晰，并准确反映每位面试官的核心观点。

适配：字量与 227 接近，T02/T08 上区放得下；拆 5 件事清楚（多源整合 / 优缺分栏 / 要具体例子 / 文化契合 / 给结论+留分歧）。缺点：含【占位】与 •，上区排版要试。

---

## B. 公众号「HR价值网」《每个HR都该学会的10个AI提示词》

**场景**：10 个 HR 高频场景框架 · 中文 · 每条 58–92 字
链接：https://mp.weixin.qq.com/s?__biz=MzIwMjAxMTcxNQ==&mid=2650134147&idx=5&sn=926c6a2a4ae0b942ada4cee4f5beb5f2
（注：公众号页需登录，文本取自公开转载版，标点为半角转全角整理）

- **SKILL 01 招聘 JD（92 字）**：你是（行业）资深招聘官。我们要招（岗位），团队背景是（一句话），核心考核是（1-2项）。请写一份JD，重点突出（吸引力），语气（专业/年轻化），500字以内，别用“工资面议”这类废话。
- **SKILL 02 简历初筛（78 字）**：你是招聘筛选助手。我会给你（N份）简历文本和（岗位要求），请按（硬性条件/软性素质/风险点）三维度打分并排序，每个人不超过3行结论，标出需要人工复核的地方。
- **SKILL 03 面试题设计（58 字）**：你是（行业）面试官。为（岗位）设计10道行为面试题，围绕（核心能力1/2/3），每题附“考察点”和“什么回答算好”。
- **SKILL 04 劳动法合规（81 字）**：你是劳动法顾问。我们遇到（具体情况），员工（具体诉求），我们担心（风险点）。请依据现行法规分析：法律风险在哪、我们该怎么做、最坏结果是什么，最后给3条可执行建议。
- **SKILL 05 薪酬沟通话术（80 字）**：你是HRBP。要向员工传达（调薪/绩效结果），员工可能有（情绪），我们的立场是（底线）。请写一段（口语化/正式）的沟通话术，既要（达成目标），又不能（踩红线）。
- **SKILL 06 规章制度（68 字）**：你是制度设计专家。帮我把（制度主题）写成员工手册条款，要求：合法、可落地、无歧义、员工能看懂。先给条款正文，再给“为什么这样写”的说明。
- **SKILL 07 离职面谈（78 字）**：你是资深HR。我要和一个（工龄/岗位/离职原因）的员工做离职面谈，目标是（了解真实原因/挽留/好聚好散）。请给面谈框架和10个提问，并标注哪些问题可能踩雷。
- **SKILL 08 培训大纲（67 字）**：你是培训专家。为（对象/主题）设计一个（时长）的培训大纲，从（现状痛点）切入，输出（知识+方法+案例），结尾要有（可执行的行动清单）。
- **SKILL 09 数据分析（62 字）**：你是HR数据分析师。我有（数据字段说明），请帮我分析（指标）的趋势和异常，给出（结论/洞察/建议），用表格呈现，别堆砌数据。
- **SKILL 10 复盘总结（74 字）**：你是复盘教练。根据（我提供的背景和结果），帮我做一次（项目/招聘季）复盘，用“目标-结果-差距-根因-行动”的结构，重点是根因分析和可落地的下一步。

适配：HR 强相关、口语、可复制；但每条偏短（60–90 字），上区留白多。建议：选 1 条做主拆解，或做成「10 条一次收」的清单型内容。

---

## C. GitHub `tuanductran/hr-skills`（MIT，HR Agent Skills 库）

**场景**：HR 全生命周期 skills，含招募/面试/绩效/薪酬 · 英文 · 示例
链接：https://github.com/tuanductran/hr-skills

### C1 结构化面试包（`skills/hr-interviewing/prompts/structured-interviewing-prompts.md`，28 词）

> Draft a competency-based interview kit for a [role title], including behavioral STAR prompts, follow-up probes, and rating rubrics.

### C2 评分卡（同文件，24 词）

> Write a candidate scorecard rubric mapping key job requirements to 4-point rating scales with explicit behavior anchors for each score level.

### C3 招聘复盘不被资历带偏（同文件，22 词）

> Create a candidate experience interview debrief guide for facilitating productive consensus meetings without letting seniority influence ratings.

### C4 人才供应链（`skills/hr-talent-supply-chain/prompts/talent-supply-chain-prompts.md`，26 词）

> Design a build-buy-borrow-bot strategy for filling [critical role] given current internal bench strength and external market scarcity.

适配：来源硬（GitHub+MIT）、英文原样放上区也可（「英文原文 + 中文拆解」差异化），但单条太短（20–30 词），适合「一条技能 + 我们扩写示范」或多条合集，不适合 227 字密度。

---

## D. GitHub `vikramrecruit/ai-prompt-library-for-recruiters`

**场景**：招聘人即用库 · 英文 · 18–41 词
链接：https://github.com/vikramrecruit/ai-prompt-library-for-recruiters

### D1 `jd-simplify.txt`（41 词）

> Act as a Senior Technical Recruiter.
> Break down the following long-form job description into:
> 1) Short summary (2–3 lines)
> 2) Mandatory skills (Boolean-ready nouns)
> 3) Secondary skills
> 4) Responsibilities (5–6 bullets)
> 5) Boolean for LinkedIn + Naukri
>
> JD:
> [PASTE JD HERE]

### D2 `first-touch.txt`（29 词）

> Write a concise, friendly outreach message for [ROLE] at [COMPANY].
> Constraints: 80–120 words, 1 hook about impact, 1 clear CTA, no buzzwords.
> Personalize using 1 detail from their profile.

### D3 `phone-screen.txt`（18 词）

> Create a 20-minute phone-screen script for [ROLE].
> Include: intro, 6 competency questions, 3 technical/light case questions, close/next steps.

适配：D1 有结构（5 项输出）可拆，但英文太短；适合「英文原文 + 中文解读」的轻量款（T10/T01）。

---

## E. GitHub 中文职场提示词库（`chaoyibot/deepseek-prompts-cn`、`zieang88888/zhskills`）

**场景**：周报 / 会议纪要 / 述职 / PPT 大纲 / 简历诊断 · 中文 · 40–90 字
链接：https://github.com/chaoyibot/deepseek-prompts-cn ；https://github.com/zieang88888/zhskills

- **周报生成（约 65 字）**：你是我的工作助理。这是我本周的工作记录：【粘贴碎片记录】。请帮我整理成一份逻辑清晰的周报，分为四个板块：1. 已完成工作 2. 数据指标 3. 遇到的问题 4. 下周计划。语言干练，直接给结果，不要问问题。
- **会议纪要（约 50 字）**：请将以下会议内容整理成纪要，输出格式：- 议题 - 结论 - 待办事项（每条注明负责人和截止时间）。会议内容：【粘贴文字】
- **PPT 大纲（约 55 字）**：请为《【主题】》设计一份10页PPT的大纲。每页给出：页面标题 + 3个要点 + 建议配图方向。风格要求：简洁专业，适合向老板汇报。
- **述职报告（约 55 字）**：请根据以下工作内容，帮我写一份年终述职报告：【粘贴工作内容】。要求：突出成果与量化数据，用 STAR 法则组织（情境-任务-行动-结果），结尾写明明年规划。

适配：泛职场最大众、中文好复制；但仓库 star 少、权威弱、原文短。可做「打工人周报」这类爆款题材，但专业背书弱于 A/B。

---

## F. 公众号「LeBuYan」（腾讯新闻转载，2026-12-21）《真正把AI用顺手的人，都在坚持这4个沟通习惯》

**场景**：让 AI 先反问再回答 · 中文 · **41 字**（整篇方法 4 条）
链接：https://news.qq.com/rain/a/20261221A0BPUS00 （文末标注：该文章由 AI 辅助创作）
作者：李不言同学（公众号 LeBuYan）

原文（一字未改）：

> 在开始回答之前，如果你觉得信息不够，可以先向我提3到5个问题，等我补充完你再动笔。

文中另一个「好指令」示例（非提示词原文，是用户写给 AI 的背景描述，约 95 字）：

> 对方是我们合作两年的老客户，这笔5万元的尾款已经逾期两周了。对方平时人不错，可能是财务流程卡住了。我想发封微信提醒一下，既要让他这周尽快处理，又不能伤了和气，明年还有合作。

适配：金句传播力最强（「让 AI 先反问你 3–5 个问题」），但原文只有 41 字，做上区会空。需改配比（短原文 + 4 习惯拆解）或作第二篇；且原文作者声明 AI 辅助创作，背书弱于 A。

---

## 汇总（字数与适配）

| 候选 | 字数 | 中文/英文 | 适配 T 模板 | 适合度 |
|---|---|---|---|---|
| A 面试反馈总结 | 284 | 中文 | T02 / T08 | ★★★★☆ 首选 |
| B HR 10 条（选 1） | 58–92 | 中文 | T06 / T03 | ★★★☆ 适合合集 |
| C hr-skills（选 1） | 20–30 词 | 英文 | T05 / T10 | ★★★ 差异化 |
| D vikramrecruit | 18–41 词 | 英文 | T10 / T01 | ★★☆ 偏短 |
| E 中文职场库 | 50–90 | 中文 | T01 / T06 | ★★☆ 大众但弱背书 |
| F 让 AI 先反问 | 41 | 中文 | T07 / T09 | ★★★★ 传播强但短 |
