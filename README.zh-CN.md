# Research Skills · 科研技能库

[English](README.md) · **简体中文** · [安装指南](docs/installation.md) · [版本下载](https://github.com/mercedes-cykt/Research-Skills/releases) · [MIT](LICENSE)

这是 [mercedes-cykt](https://github.com/mercedes-cykt) 维护的个人科研 [Agent Skills](https://agentskills.io/specification) 集合。每项技能独立存放，可以按需安装。

## 技能目录

| 技能 | 用途 | 版本 |
| --- | --- | --- |
| [research-handoff · 科研工作交接](skills/research-handoff/SKILL.md) | 换对话、设备或 AI 工具时，保留研究决策的依据、最后核实的结果和接下来要做的检查。 | [1.0.0](https://github.com/mercedes-cykt/Research-Skills/releases/tag/v1.0.0) |
| [literature-review · 文献精读](skills/literature-review/SKILL.md) | 逐篇核对图表、补充材料与关键数字，辨析结论边界，形成结构化笔记。 | 0.1.0 预览版 |
| [literature-manager · 文献库管理](skills/literature-manager/SKILL.md) | 检索文献库，按需查重入库、维护主题与时间双索引、整合专题及研究切入点。 | 0.1.0 预览版 |

## 从精读一篇论文到整理专题

从源码的 `skills/` 目录按[安装指南](docs/installation.md)复制所需技能，可分别使用。两项预览技能不包含在 v1.0.0 交接包内。日常使用无需数据库，可选的只读检查器使用 Python 3.10 及以上版本的标准库。

> 先读这篇论文，看看图表能否支持作者的结论，只在对话里讲。

> 把刚才这篇收进文献库，放在两个相关主题下，再看看对原有专题的判断有什么影响。

精读端提供证据，管理端查重后保存一份笔记并同步主题入口和阅读日期。需要修订旧专题时再明确提出。[查看两项技能的协作示例](examples/literature-workflow.md)。

## 第一次交接

假设一项计算作业正常退出，结果表却只产出了预期 120 条中的 118 条。交接文档会同时保留这两个事实，区分已知现象和原因假设，并告诉接手者在重跑前要先查什么。[查看完整示例](examples/research-handoff.md)。

1. **选择使用方式。** 支持导入的客户端可用[标准技能包](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff.zip)。换设备建议带上[完整便携包](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff-v1.0.0-portable.zip)。普通聊天工具可以直接使用[单文件 Markdown](https://github.com/mercedes-cykt/Research-Skills/releases/download/v1.0.0/research-handoff.md)。
2. **在原对话里生成交接。** 趁关键记录仍然可见，发送下面这段话。

   > 用 research-handoff 做一份跨设备交接。保留改变过的研究决定及原因、最后验证的结果和第一步检查，最后给我一段新窗口启动词。

3. **在新窗口继续。** 附上生成的 `HANDOFF.md`，粘贴启动词即可。接手方可以直接阅读交接文档，无需安装同一技能。

技能说明采用中文，输出默认跟随用户语言。支持中途快照、增量更新、跨工具深度交接和恢复工作。没有文件写入权限时，会直接输出可复制的 Markdown。

## 研究资料与隐私

技能只能使用当前可见的对话和已获准访问的材料。缺失的早期聊天记录无法凭空恢复，远程访问权限也不会随交接文档一起转移。分享前请检查未发表结果、可识别个人的路径和数据授权范围。具体项目的交接文档请留在项目自己的工作区。

## 后续维护

每项技能在 `skills/` 下使用独立目录。目录名与 `SKILL.md` 中的 `name` 保持一致，配套文件使用相对链接。新增技能时同步更新两份目录，补充模拟示例，并记入[更新记录](CHANGELOG.md)。发布标签对应整个技能库的快照，各技能在目录中单独标明版本。

[MIT 许可证](LICENSE) · 版权所有 © 2026 mercedes-cykt
