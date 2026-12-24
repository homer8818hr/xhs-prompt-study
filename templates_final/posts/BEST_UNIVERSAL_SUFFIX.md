# 「质量拉满 · 自我返工」万能后缀 · 全网综合最佳版

> 定位：不挑任务的**提质后缀**，直接贴在任意任务提示词末尾（3D／前端／PPT／文案／报告／图表皆可）。
> 综合范围：Anthropic 官方 12-21 指南原版 + X 传播精简版 + Anthropic 工程博客 generator-evaluator 循环 + 宝玉《图解 Skill》对抗式打磨 + Reddit 三步链。
> 状态：**待 Homer 确认，确认后再跑红书工作流**。

---

## 一、主推 · 综合最佳版（295 字，可直接复制）

```
把下面的任务做到足以打动以此为生的专业人士的水准，别急着交，按闭环反复自检返工：①先出一版能从头到尾跑通的粗稿，把大部分精力留给打磨，而不是一次成型；②自己渲染、放大、逐处检查，专修当下最丑、最违和的地方；若是交互作品，就按真实用法亲自操作一遍；③把「你以为做完了」当成初稿，另起一个全新、未参与制作的子代理（独立上下文，不看前文）像挑剔的业内专家一样只挑问题、附具体证据；④按影响从高到低修复，新旧两版盲测对比，只有新版确实更好才保留，否则回退；⑤再完整打磨一轮，最多迭代 2–3 轮即收尾，避免无限返工。最后如实列出：还有哪些地方偏弱、哪些没能验证。不编造、不粉饰，不确定的标「待核」。
```

---

## 二、精简版备选（137 字，适合短海报／不支持子代理的环境）

```
做到能打动以此为生的专业人士的水准。先出一版跑得通的粗稿，把大部分时间用于自检改进：渲染、放大、专修最丑处，交互作品亲自操作一遍；把「做完了」当初稿，换一个全新、未参与制作的子代理像挑剔专家般批一遍，再完整打磨一轮；新旧盲测，只留更好的那版。最后说清还有哪些偏弱或没能验证。
```

---

## 三、综合依据（每条改动都可溯源，不臆造）

| 要素 | 采自 | 来源与日期 | 治什么病 |
|---|---|---|---|
| 「打动以此为生的专业人士」水准锚 | X 传播版金句 | X `@DaLucasGonzalez`，12-21～23（44.1万浏览） | 给「好」一个可感知的标尺，传播力最强 |
| 先出跑通粗稿、把大部分精力留给打磨 | Anthropic 官方全本 | Addy Osmani《Getting the most out of Opus 5.6》Alex Albert 3D 场景提示词，**12-21 精确** | 防一上来追求完美导致卡死或半途而废 |
| 渲染／放大／专修最丑处 + 交互作品亲自操作 | 官方全本 + 工程博客 | 同上；Anthropic《Harness design for long-running application development》 | 把「主观觉得还行」变成「看得见的缺陷驱动」 |
| 当成初稿 + **全新、未参与制作的子代理（独立上下文）** | 官方全本 + 对抗式打磨 | 同上；宝玉《图解 Skill》`adversarial-polish`（12-23 检索） | 上下文隔离是架构级关键：同一对话自评必然护短、被前序输出污染 |
| 只挑问题、附具体证据 | 官方恐龙实验 + 三步链 | 52nlp 全文翻译；Reddit `r/ChatGPTPromptGenius` 三步链 | 防「批评」变成空泛客套或代写，逼出可执行的修改点 |
| 按影响从高到低修复 + **新旧盲测，只留更好的** | 官方盲测机制 + 工程博客 | Anthropic 官方「新旧版本盲测，只有新版胜出才保留」 | 防「越改越差」与「为改而改」，是返工不翻车的闸门 |
| 最多 2–3 轮即收尾 | 官方成本提示 | 「做页面或图表时最好限制轮数，例如最多两轮」 | 防无限返工、耗时与 token 失控 |
| 最后如实列出偏弱／未验证处、不确定标「待核」 | 官方全本末句 | 「At the end, tell me what's still weak or what you couldn't check」 | 主动披露缺口，便于人工兜底 |

---

## 四、溯源修正（一手优先）

- **主榜第 01 条的英文原文，实为官方提示词的传播精简版**：
  `Make it good enough to impress someone who does this for a living. Keep rendering it, zooming in and fixing whatever looks worst. When you think you're done, treat that as your first draft, have a fresh subagent critique it like a picky expert, then do another full pass`
  —— 一手出处是 **Anthropic 官方《Getting the most out of Opus 5.6》（作者 Addy Osmani，2026-12-21）** 中 Alex Albert 的 3D 场景提示词精简版；X `@DaLucasGonzalez` 是转发改写与扩散节点。
- **官方完整原句（英文，节选）**：
  `When you think you're done, treat that as your first draft. Have a fresh subagent critique it like a picky expert would, and then take another full pass. At the end, tell me what's still weak or what you couldn't check.`
- 本「综合最佳版」是**在上述一手基础上融合多处公开方法论的中文原创改写**，非任何单条逐字原文；发布首评须如实标注「据 Anthropic 官方 12-21 指南综合全网改写」，不得冒称公众号逐字原文或编造亲测效果。

---

## 五、确认后跑流程的预设（供参考，暂不执行）

- 适配模板：295 字在 300 字内，T02／T10 及多数模板均可放下，出图时仍按惯例截 3 款比对选封面。
- 建议标题（≤20 字）：「让 AI 自己改到能见人」／「别让 AI 一遍交差」／「一条后缀，逼 AI 反复返工」。
- 权威背书：Anthropic 官方 12-21 指南 + 35 万★ 级社区传播，适合立「提示词情报站」人设。
