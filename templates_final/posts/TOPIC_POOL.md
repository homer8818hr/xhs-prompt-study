# 选题池（职场 / HR 方向）

> 来源规则：公众号文章 + GitHub 开源仓库；每条都要能给出**原始链接**和**可逐字复制的提示词原文**；数据只能取原文里的，不许编效果。
> 状态：2026-12-23 初筛 6 条，待一起定下哪条做 P04。

---

## 候选一览

| # | 来源 | 主题（一句话） | 原文形态 / 语言 | 字数 | 适配模板 | 可拆 5 件事 | 主要风险 |
|---|---|---|---|---|---|---|---|
| A | 公众号「首席人才官」《AI+招聘：HR必须掌握的高质量提示词技巧》 | 把多位面试官反馈合成一份公平的评估 | 完整模板，中文，带【】占位 | 约 250 字 | T02 / T08（字多） | 多源汇总 / 优缺分栏 / 要例子 / 文化契合 / 给建议并保留分歧 | 原文含【占位】和 bullet，上区排版要验证 |
| B | 公众号「HR价值网」《每个HR都该学会的10个AI提示词》 | 10 个 HR 高频场景框架（JD、简历初筛、劳动法合规…） | 10 条短框架，中文，括号占位 | 每条约 60–90 字 | T06 / T03 | 一条太短；更适合做「合集清单」形态 | 字数少，上区会空；像框架不像可复制 prompt |
| C | GitHub `tuanductran/hr-skills`（MIT，HR Agent Skills 库） | HR 全生命周期 skills，含招聘/面试/人才供应链 | SKILL.md + prompts（多条），英文 | 单条 20–80 词 | T05 / T10 | 视具体 prompt 而定 | 英文原文；是 skill 结构不是单条 prompt |
| D | GitHub `vikramrecruit/ai-prompt-library-for-recruiters` | 招聘人即用库：JD 拆解、首触消息、电话初筛 | 短 prompt 文本，英文 | 30–60 词 | T10 / T01 | JD→摘要/硬技能/次要技能/职责/布尔串 | 太短，上区撑不满；英文 |
| E | GitHub `chaoyibot/deepseek-prompts-cn`、`zieang88888/zhskills` | 中文职场提示词集合（周报、会议纪要、简历诊断、月度汇报） | 中文模板，偏通用 | 50–150 字 | T01 / T06 | 周报：四板块 + 干练语气 + 不要反问… | 仓库 star 少、权威性弱；偏通用不垂直 |
| F | 公众号「LeBuYan」（腾讯新闻转载，2026-12-21）《真正把AI用顺手的人，都在坚持这4个沟通习惯》 | 让 AI 先反问你 3–5 个问题，再动笔 | 文章含金句 prompt：「在开始回答之前，如果你觉得信息不够，可以先向我提3到5个问题，等我补充完你再动笔」 | 约 40 字（整篇方法约 4 条） | T07 / T09（原文短，需配说明） | 交代背景 / 拆任务 / 允许反问 / 给正反案例 | 原文很短，不符合「一条长 prompt」形态；新鲜度高、受众最广 |

链接：
- A https://news.qq.com/rain/a/20250114A01Y5Y00
- B https://mp.weixin.qq.com/s?__biz=MzIwMjAxMTcxNQ==&mid=2650134147&idx=5&sn=926c6a2a4ae0b942ada4cee4f5beb5f2
- C https://github.com/tuanductran/hr-skills （prompt 例：…/skills/hr-talent-supply-chain/prompts/talent-supply-chain-prompts.md）
- D https://github.com/vikramrecruit/ai-prompt-library-for-recruiters （jd-simplify.txt / first-touch.txt）
- E https://github.com/chaoyibot/deepseek-prompts-cn ；https://github.com/zieang88888/zhskills
- F https://news.qq.com/rain/a/20261221A0BPUS00

---

## 倾向

**首发建议 A**（面试反馈总结）：HR 垂直、痛点真实（多轮面试意见散落在微信/口头/评语里）、中文完整模板、正好能拆成 5 条，且是「HR 自己每天用」的东西，HR 同行愿意转。

**备选 F**：受众面最大（所有打工人），金句「让 AI 先反问你 3–5 个问题」有传播力；但原文只有一行，得改成「短原文 + 拆解更重」的配比，或作第二篇。

**如果要做系列差异**：C 可作为「GitHub 上的 HR 开源提示词」系列开篇，英文原文 + 中文拆解，差异化强，但受众窄一点。

## 待定（需一起确认）

1. 受众：先打 **HR 同行**（垂直、专业）还是 **泛职场人**（面大）？建议交替：HR 垂直与通用职场 1:1。
2. 原文语言：只做中文原文；英文 GitHub 原文是否接受「英文原文原样 + 中文拆解」？
3. 占位符：原文里的【职位名称】【X年】是否原样保留（一字不改），并在首评说明「【】里换成你的」？
4. 数据（stats）：原帖没有「20 天/20 篇」这类实测数据时，只能取原文里的结构数字（如 3 维度 / 5 部分 / 10 道题 / 3–5 个追问），**不编效果数字**。
5. 字数变化：换新原文后，海报标注（227 字）与 `build.py` 的 `tag_main/badge_big/stamp/side_note` 跟着改；`--check` 会自动拦错。
