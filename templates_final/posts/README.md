# 小红书帖子索引（posts/）

| 编号 | 主题 | 系列 | 封面 | 标题（定稿） | 状态 | 发布日 | 曝光 | 收藏 | 评论 |
|---|---|---|---|---|---|---|---|---|---|
| [P03](P03_打破认知盲区/笔记文案.md) | 打破认知盲区（最近发展区 ZPD） | PROMPT STUDY 03 | T02 撕纸二分 | 把这条提示词丢给AI，让它每天逼你进步 | 已成稿·待发布 | — | — | — | — |
| [P04](P04_面试反馈总结/笔记文案.md) | 面试反馈总结（3 位面试官意见合成） | PROMPT STUDY 04 | T10 粗描边对话泡 | 面试官各说各的？让AI合成一份反馈 | 已成稿·待发布 | — | — | — | — |
| [P05](P05_AI版本管家/笔记文案.md) | AI 版本管家（Git/GitHub 自然语言规则） | PROMPT STUDY 05 | T07 便签胶带 | 怕 AI 把东西改崩？让它自己存档 | 已成稿·待发布 | — | — | — | — |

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
