# Prompt Engineering Skill

用于审核想法、改写提示词、准备跨 AI 交接，并用接手结果迭代。

## 安装与使用

把 [`prompt-engineering/`](prompt-engineering/) 整个目录复制到 Agent 的 Skills 目录。Codex 项目级目录可用 `.agents/skills/`，复制后的入口为 `.agents/skills/prompt-engineering/SKILL.md`。启动新会话，调用 `$prompt-engineering` 或直接描述你要审核和交接的任务。

> 用 $prompt-engineering 审一下我的想法。先用已有材料做一个会影响推荐的核查，再给我一份可以交给另一个 AI 的提示词。

Skill 可以直接使用。需要按领域维护规范、偏好和案例时，指定一个独立的本地资料目录。目录的使用和建立由当前请求决定。

- [Skill 入口](prompt-engineering/SKILL.md)
- [通用提示词骨架](prompt-engineering/references/templates.md)
- [评测和复盘](prompt-engineering/references/evaluation.md)

[Codex 项目级 Skills 目录说明](https://developers.openai.com/api/reference/cli)
