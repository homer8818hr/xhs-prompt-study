# 小红书帖子索引（posts/）

| 编号 | 主题 | 系列 | 封面 | 标题（定稿） | 状态 | 发布日 | 曝光 | 收藏 | 评论 |
|---|---|---|---|---|---|---|---|---|---|
| [P03](P03_打破认知盲区/笔记文案.md) | 打破认知盲区（最近发展区 ZPD） | PROMPT STUDY 03 | T02 撕纸二分 | 把这条提示词丢给AI，让它每天逼你进步 | 已成稿·待发布 | — | — | — | — |
| [P04](P04_面试反馈总结/笔记文案.md) | 面试反馈总结（3 位面试官意见合成） | PROMPT STUDY 04 | T10 粗描边对话泡 | 面试官各说各的？让AI合成一份反馈 | 已成稿·待发布 | — | — | — | — |
| [P05](P05_AI版本管家/笔记文案.md) | AI 版本管家（Git/GitHub 自然语言规则） | PROMPT STUDY 05 | T07 便签胶带 | 怕 AI 把东西改崩？让它自己存档 | 已成稿·待发布 | — | — | — | — |
| [P06](P06_GitHub辨真假/笔记文案.md) | GitHub 主页辨真假（07+08 合并中文原创） | PROMPT STUDY 06 | T06 云朵波浪边 | 把这条丢给AI，看穿GitHub水分 | 已成稿·待发布 | — | — | — | — |
| [P07](P07_结构化面试包/笔记文案.md) | 结构化面试包（STAR·追问·评分锚，GitHub hr-skills 中文化优化） | PROMPT STUDY 07 | T08 大圆弧黑盘 | 把这条丢给AI，出一套STAR面试包 | 已成稿·待发布 | — | — | — | — |
| [P08](P08_劳动法合规/笔记文案.md) | 劳动法合规（风险·做法·最坏结果＋3条建议，公众号「HR价值网」） | PROMPT STUDY 08 | T03 不规则气泡 | 劳动纠纷别慌，AI 先算最坏结果 | 已成稿·待发布 | — | — | — | — |
| [P09](P09_离职面谈挖真话/笔记文案.md) | 离职面谈挖真话（不问为什么，tuanducttran/hr-skills＋HRise 中文提炼） | PROMPT STUDY 09 | T05 斜切撞色 | 离职面谈，别问「为什么走」 | 已成稿·待发布 | — | — | — | — |
| [P10](P10_拷问我再动工/笔记文案.md) | 拷问我再动工（决策树一题一问·事实自查决策拍板，GitHub mattpocock/skills grill-me 编译） | PROMPT STUDY 10 | T04 撕纸荧光笔 | 别让AI动笔，先让它拷问你 | 已成稿·待发布 | — | — | — | — |
| [P11](P11_面试录音评价/笔记文案.md) | 面试录音生成评价（证据表＋三维评价＋六档评分＋录用建议，融合定制） | PROMPT STUDY 11 | T02 撕纸二分 | 面试录音，交给AI写评价 | 已成稿·待发布 | — | — | — | — |
| [P12](P12_万能提质后缀/笔记文案.md) | 万能提质后缀（粗稿·自检·子代理挑刺·盲测·披露未验证，全网综合改写） | PROMPT STUDY 12 | T01 拼贴便签 | 别让 AI 一遍交差，逼它改到能见人 | 已成稿·待发布 | — | — | — | — |

> 发布后回填「发布日 / 曝光 / 收藏 / 评论」，用来判断哪种模板 + 哪种标题更好用。

---

## 新建一篇（P05 起）

```bash
cd xiaohongshu/templates_final
# 1) 写全量 content.json（不要只写一半，会继承旧帖数字），先校验
python build.py --json posts/P05_主题/content.json --check
# 2) 出图到该帖目录（可多截 2–3 款对比）
python build.py --json posts/P05_主题/content.json --out posts/P05_主题/build.html
python shot.py --html templates_final/posts/P05_主题/build.html --ids T10,T02 --outdir posts/P05_主题 --overview "" --thumbs 240
# 3) 选一款复制为 封面_Txx.png，写 笔记文案.md（正文 = 原文），删掉其余候选图
# 4) 全部复核 + 回填本表
python build.py --check-posts
```

目录约定：`posts/P<号>_<主题>/` = `content.json` + `封面_Txx.png` + `笔记文案.md`（`build.html` 可留可删，按需重生成即可）。
