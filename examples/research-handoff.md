# A finished job with missing rows · 作业结束后少了两条记录

**Synthetic example.** All identifiers and counts below are fictional.
**模拟示例。** 以下编号与数据均为虚构。

## Original conversation · 原对话

> Job 4712 exited with status 0. A quick check counted 118 rows in the output, against 120 expected. The log mentions ref_9 and ref_48. We suspect deduplication. We also changed our primary evaluation from a random split to a database holdout. Please hand this off for another computer.

> 作业 4712 的退出码是 0。初查结果只有 118 行，预期 120 行。日志提到了 ref_9 和 ref_48，怀疑跟去重有关。我们决定把主要评估从随机拆分改为按数据库留出。准备换电脑，帮我交接。

## HANDOFF.md

### Goal · 研究目标

Evaluate generalization to an unseen database. A random split can place entries from the same database on both sides, so retain it as a historical comparison. No holdout score has been measured.

评估模型对未见数据库的泛化能力。随机拆分可能使同一数据库的条目同时进入训练集和测试集，因此只作历史对照。目前没有分组留出的评估结果。

### Last known state · 最近状态

| Evidence | Interpretation | 证据与判断 |
| --- | --- | --- |
| Job 4712 returned 0 | The process exited normally. | 作业正常退出。 |
| Reported output count was 118 of 120 | Completeness remains unresolved. | 结果少了两行，完整性尚未通过验证。 |
| The log mentions `ref_9` and `ref_48` | Their actual counts and the cause remain unknown. | 尚未核对这两个 ID 的出现次数。去重只是候选原因。 |

### First check · 首步核查

Compare the original manifest and output table from the same run. Count each ID in each file, including blanks, duplicates, and unexpected IDs. If only those two IDs are each short by one, trace them to the first processing step where they disappeared. Otherwise, check the input version and counting rules before investigating the suspected cause.

使用同一批次的原始清单和结果表，逐 ID 比较出现次数，同时检查空值、重复和额外 ID。若仅上述两个 ID 各缺一条，继续定位它们首次消失的处理步骤。若与预期不符，先确认输入版本和计数口径。

### What to bring · 换机材料

The original manifest, the matching result table, and the ID column definition are still on the original device. Until those inputs are available, prepare the comparison table without claiming that any counts have been verified.

原始清单、对应的结果表和 ID 列定义仍在原设备。拿到材料之前，可以先准备核对表，所有待核实的计数留空。

## Paste into the next session · 新窗口启动词

> Read the attached handoff and continue the completeness check. Tell me which files are available. Compare ID counts if possible. Keep the existing output intact and do not resubmit the job.

> 请阅读交接文档，继续核查完整性。先确认能读到哪些文件。材料齐全时逐 ID 核对，保留现有结果，暂不重新提交作业。
