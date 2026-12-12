# Prompt Engineering Skill

给 Codex 的想法审核与提示词工具。先用手头材料检查关键假设，再按需要交付判断、修订建议或一段能直接发给其他 AI 的话。

> 我想把推广预算都给甲渠道。小试时，甲花 60 元带来 3 次咨询，乙花 80 元带来 8 次咨询。这样做靠谱吗？

它会核算每次咨询的成本，甲为 20 元，乙为 10 元。若目标是成交，还要比较咨询后的成交率。继续说“帮我把这个问题发给另一个 AI 看”，它会把必要数字、已做的判断和待查问题整理为可复制的正文。

## 安装到当前用户的所有 Codex 项目

下载仓库 ZIP 并解压，或克隆仓库。在包含 [install.py](install.py) 的目录打开终端。脚本只使用 Python 3 标准库，无需联网。

**Windows**

```powershell
py -3 install.py --with-routing
```

**macOS 和 Linux**

```bash
python3 install.py --with-routing
```

- 脚本将技能的四个文件装到 `~/.agents/skills/prompt-engineering/`。同一用户在这台设备上打开不同项目的新会话，都可以用 `$prompt-engineering` 调用。它不会为每条消息强制生成提示词。
- `--with-routing` 会在用户级 Codex 指令末尾追加一段可识别的调用规则，帮助识别“靠谱吗”“怎么回另一个 AI”这类请求。规则写入 `$CODEX_HOME/AGENTS.md`，默认目录为 `~/.codex`。已有非空的 `AGENTS.override.md` 时写入该文件。原有内容保留。如果技能列表暂时没有显示，规则会指引 Codex 直接读取用户目录下的技能入口。
- 只想安装技能就省略 `--with-routing`。Codex 仍可按任务匹配技能，自动选择受客户端和当前指令影响。你也可以手动将整个 [prompt-engineering](prompt-engineering/) 文件夹放入主目录的 `.agents/skills/`。
- 脚本遇到内容不同的同名安装会停止。更换版本前先检查并移走旧副本，避免同时启用项目级和用户级同名技能。

## 验证

重新打开 Codex 会话，在两个不同项目分别试用。技能列表未刷新时重启 Codex。

1. 输入 `$prompt-engineering 帮我检查一个方案。我想用一周的销量预测全年需求。`
2. 再开新对话，直接说“另一个 AI 建议我把测试集也用来选模型，你看靠谱吗？”
3. 接着说“帮我整理成一段能直接回给它的话。” 查看交接里是否带上了理由和可验证的改法。

## 资料和隐私

无需建库即可使用。全局安装只让各项目都能调用技能，不会自动共享聊天历史。需要长期复用时，指定独立的本地目录、适用范围和记录权限。请将个人资料、项目附件、偏好和复盘放在公开仓库之外。

## 卸载

移除用户目录下的 `.agents/skills/prompt-engineering/`。启用过口语调用规则时，在脚本输出的指令文件里只移除 `<!-- prompt-engineering:start -->` 到 `<!-- prompt-engineering:end -->` 之间的内容和这两个标记。重新打开会话。

[技能入口](prompt-engineering/SKILL.md) · [提示词骨架](prompt-engineering/references/templates.md) · [评测方法](prompt-engineering/references/evaluation.md) · [Codex 技能目录](https://learn.chatgpt.com/docs/build-skills) · [用户级指令](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
