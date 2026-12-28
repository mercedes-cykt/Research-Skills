# Installing a skill · 安装指南

[English overview](../README.md) · [中文首页](../README.zh-CN.md) · [v1.0.0](https://github.com/mercedes-cykt/Research-Skills/releases/tag/v1.0.0)

## Pick a format · 选择格式

| File | When to use it | 适用场景 |
| --- | --- | --- |
| [research-handoff.zip](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff.zip) | Import this ZIP if your client accepts a packaged skill, or extract it and copy the skill folder. | 用于支持 ZIP 导入的客户端，也可解压后复制技能目录。 |
| [research-handoff-v1.0.0-portable.zip](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff-v1.0.0-portable.zip) | Take this bundle to another device. Extract it and open `START-HERE.txt`. | 换设备时携带这个包，解压后先读 `START-HERE.txt`。 |
| [research-handoff.md](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff.md) | Attach or paste the instructions in a chat that accepts text. | 在原对话上传或粘贴完整规则，适用于未安装技能的工具。 |

## Install a folder · 复制技能目录

From a repository checkout, copy `skills/research-handoff/`. From a ZIP, copy the extracted `research-handoff/` folder. Choose **one** location. Keep `SKILL.md`, `agents/`, `references/` and `assets/` together.

从源码安装时，复制 `skills/research-handoff/`。从压缩包安装时，复制解压后的 `research-handoff/`。请选择一个位置，保留整个目录结构。更新前请备份本地改动。

| Client | Windows | macOS / Linux | Invoke |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `%USERPROFILE%\.agents\skills\` | `~/.agents/skills/` | `$research-handoff` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `%USERPROFILE%\.claude\skills\` | `~/.claude/skills/` | `/research-handoff` |

The result should be `…/skills/research-handoff/SKILL.md`. If the skill is missing, check for an extra folder level and reopen the client. For project-only use, put the same folder under `.agents/skills/` or `.claude/skills/` at the project root.

安装完成后应能直接找到 `…/skills/research-handoff/SKILL.md`。如果未显示，检查是否多嵌套了一层目录，再重新打开客户端。如仅用于一个项目，可复制到项目根目录的 `.agents/skills/` 或 `.claude/skills/`。

## Check the workflow · 测试交接

In a disposable chat, try the following request. The response should preserve the test scope, flag the full run as unverified, and include a prompt for the next session.

> I checked column names on eight rows. I have not run the full analysis. Make a quick handoff in English and return only Markdown in chat.

在临时对话里试试下面的请求。交接应保留验证范围，标明全量分析尚未执行，并附上新窗口启动词。

> 我只用 8 行数据检查过列名，全量分析还没跑。做个快速交接，只在对话里返回 Markdown。

## Resume elsewhere · 换设备继续

Bring the generated `HANDOFF.md` and the minimal authorized inputs listed inside it. A receiving assistant can read the handoff directly. On a device without file access, paste the text. You can ask for a summary before allowing any work to continue.

携带生成的 `HANDOFF.md` 和其中列出的必要材料。接手方直接阅读交接文档即可，不能读文件时可粘贴正文。只想了解进度时，明确要求仅恢复上下文，暂不执行操作。
