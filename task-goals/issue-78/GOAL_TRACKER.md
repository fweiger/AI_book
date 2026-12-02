# GOAL_TRACKER.md — TOPIC-019
## 任务身份
- task_id: AI-BOOK-TOPIC-019-FRONTIER-AI-PACING
- canonical_issue: https://github.com/fweiger/AI_book/issues/78
- protocol_ref: task-center/v1.2.5/ENTRY.md
- protocol_commit: dab9afa4e7008018acaabb4ebf7dca01289411b6
- requirements_revision: 1
- tracker_branch: topic/TOPIC-019/frontier-ai-pacing-20261202
- tracker_path: task-goals/issue-78/GOAL_TRACKER.md
- 所属源仓库: fweiger/AI_book；创建与更新: 2026-12-02；当前阶段: M0。
- 项目入口: [专题 README](../../topics/frontier-ai-pacing/README.md)
- 最新规范 Issue: 2026-12-02 GET 回读；tracker blob 以每次 GET 为准；目标偏差 D0（11项原始来源矩阵直接推进AC01，S12/S13推进AC02/03）；状态一致性 CONSISTENT（合同与证据相容；独立QA未做）。
- Issue同步状态: CLAIMED / 待本轮唯一事件回读结算。

## 1. 批准目标基线
## Goal
以 2026-11-30 Anthropic CEO 与 OpenAI 的降速/能力限制主张为起点，解释为何前沿实验室认为能力增长可能超出人类监督与安全工程的速度；重建技术与治理机制，检验竞争解释，形成开放研究及讨论资料。先整理原始资料，再讨论，不预设降速一定合理。

## Scope
1. 核实两家公司声明、实际延期/暂停与建议性政策的区别；区分训练、内部研发、发布、应用扩散。
2. 研究 Claude Code、Codex 等 coding agents 在 AI R&D 的自主度、研发品位、真实产出、算力与反馈闭环；区分工具辅助、部分递归加速和完整 RSI。
3. 分析能力可测性、log-perplexity、长任务成功率、监控/对齐、代理隔离与失控风险；核查实际事件及独立审查。
4. 比较速度上限、能力闸门、独立评估、跨实验室协调；检验安全、商业壁垒、国家竞争、算力/资本限制等非互斥解释。讨论内部前沿模型与公共模型的差距、社会影响及反例。
5. 首批核心事件以2026年公开资料为主，历史论文按机制补充；资料持续更新须记录事件日、发布日期、来源与阅读深度。

## Non-goals
不把实验室自述当独立验证；不认定2027年必然实现RSI、不把某个loss值当通用IQ或法定阈值；不以公开发布推断内部权重/能力；不开展攻击复现、不获取内部模型或非公开数据、不改变任何生产系统，不预设监管或商业动机。
## Deliverables / AC（执行性细化）
- AC01 原始资料清单和主张对照：逐条定位视频主要技术/政策主张，核实来源时间、定义、阅读范围及证据边界。验证：原始URL及章节/原文主张可回读。
- AC02 研发反馈闭环：定义AL0–5、部分/完全RSI、能力进步与成本；给出可检验机制及瓶颈反例。验证：公开报告口径和独立指标对照。
- AC03 风险与治理：技术事件、监控、安全阈值、速度限制与审计；明确提案/承诺/实测差异。验证：独立调查、官方安全规范及反例。
- AC04 竞争解释与讨论：至少涵盖H1–H6的支持/反证/未知，比较治理选项与贸易壁垒风险，形成开放问题和情景。验证：独立来源族及可反驳条件。
- AC05 结构化交付：专题入口、来源账本、questions/claims、研究记录和唯一GOAL_TRACKER；审核后提交知识库PR，未合并不标正式入库。验证：文件及Issue回读、结构检查、独立审核。
- 初始 AC01 PARTIAL，其余 NOT_RUN/待证据；当前不宣称研究结论成立。

| AC ID | 验证方式 | 当前状态 | 证据 |
|---|---|---|---|
| AC01 | 原文URL、主张与方法对照 | PARTIAL | [R2证据矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md)；11/11原URL关键段落，方法与日期缺口仍在 |
| AC02 | 公开报告与独立评估交叉核验 | PARTIAL | [R2矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md) S04–07、S10、S13 |
| AC03 | 事件/政策/技术门槛核查 | PARTIAL | [R2矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md) S01–03、S08–09、S12 |
| AC04 | 竞争解释与反证审查 | NOT_RUN | 假说见 Issue |
| AC05 | 文件回读、结构检查及独立审核 | PARTIAL | 本文件及专题草稿 |

## 2. 目标贡献
澄清主动放慢前沿能力增长的技术原因、真实风险与竞争约束；为开放讨论提供可审计证据，而非先下结论。

## 3. 当前执行路径
| 阶段 | 预期结果 | AC | 状态 |
|---|---|---|---|
| M0 原始资料 | 逐条来源及主张证据矩阵、方法限制 | AC01 | PARTIAL |
| M1 研发机制 | 能力—R&D—反馈环；验证瓶颈 | AC02 | PARTIAL（M0交叉核对） |
| M2 风险与治理 | 事件、监控、闸门、规则适用 | AC03 | PARTIAL（M0交叉核对） |
| M3 竞争解释 | 多假说、反证与开放讨论 | AC04 | NOT_RUN |
| M4 审查入库 | 结构化知识草稿、独立审核 | AC05 | PARTIAL |

## 4. 当前检查点
- R2实际完成：[11项原始来源主张—证据矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md)，11/11已访问关键段落；新增S12监测性原研究与S13安全研发原研究线索；[本轮记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-source-audit-r2.md)。未冒称11篇全文/附录精读或独立复现。
- 核心校正：S04脚注5明确既有训练损失加速主要来自长期研发与算力；S07的26%是冻结任务篮子的加权AL4比例；S10独立能力评估的长任务倍增快但公开模型综合指标未显示强整体加速；S12监测性代理可能恶化但非普遍监督失效；S13为安全研发也能加速的反证。
- 阻断：S06/S07首次发布日期、S05折叠方法、S09/S10完整附录、S12独立评估、S13完整原研究与数据复现待核。AC01/02/03/05 PARTIAL，AC04 NOT_RUN。
- D0；仍是原降速技术机制/竞争解释主线，尚无独立QA；不以公司自述或AI一致作独立证据。

## 5. 阻断与未受影响工作
| 问题 | 影响 | 可继续工作 | 决定 |
|---|---|---|---|
| 内部日志/评估集不可独立访问 | AC02/03独立复现 | 公开技术方法、METR、反例与外部审查 | 保留证据级别 |
| 完整方法、首发日期、附录未核 | AC01/02 | 优先S12/S13和S05/S10统计口径 | M0 PARTIAL |
| 公开仓库边界 | 不上传私人转写、攻击细节、内部路径 | 原创短摘要、合法公开链接 | 脱敏 |

## 6. 执行路径调整记录
2026-12-02 R2：增加S12/S13作为直接相关的机制证据/反证，不改变Goal/Scope/AC。保留原M0未完成项，不提前断言降速合理。

## 7. 下一步
**当前唯一下一步：** 完成M0剩余原始方法核查，优先精读S12监测性及S13 AI辅助安全研发原研究（含反例、方法边界、独立评估），结合S05与S10的统计口径，形成可证伪的H2安全/能力增速差机制卡；保留S06/S07首发日期及原始数据不可得的缺口。
对应AC01/02/03，仍以M0原文方法与H2机制为主。验收：原文数据/图表定位、分母、混杂、监测覆盖与有效性区别、反例及独立验证边界形成一张可审查机制卡；缺失数据列UNKNOWN，不无限排障。

## 8. 每次继续前恢复核对
读取原 Issue、唯一 Tracker 及锁定 SHA 的 ENTRY/CONTINUE；核实真实证据与状态；判断目标偏差和一致性；重新决定最高价值动作；按实际权限提交并双回读；未知外部效果不重复写。

## 9. 执行检查点历史
| 日期 | 实际工作 | AC | 证据 | 偏差与限制 | 历史下一步 |
|---|---|---|---|---|---|
| 2026-12-02 / M0-R1 | 完整转写阅读、核心来源注册、初步核对、研究入口 | AC01/05 | [#78](https://github.com/fweiger/AI_book/issues/78) | D0；独立审查未完成 | 逐项原文矩阵 |
| 2026-12-02 / M0-R2 | S01–S11逐项关键原文核对；S12/13新增；更正RSI归因与AL4分母；明确METR反证及监测性限制 | AC01/02/03/05 | [证据矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-source-audit-r2.md) | D0；完整方法/独立复现未完 | 完成M0剩余原始方法核查，优先精读S12监测性及S13 AI辅助安全研发原研究（含反例、方法边界、独立评估），结合S05与S10的统计口径，形成可证伪的H2安全/能力增速差机制卡；保留S06/S07首发日期及原始数据不可得的缺口。 |

## 10. 最近一次状态一致性回读
- active_event_key: TOPIC-019-M0-R2-20261202
- active_digest: evidence_git_blob:5c8b1472d12f6255919db1bbb118a72a16638e1c; session_git_blob:edd63551204ba8089298f55007262895b9c814b8
- writer_owner: web-chat-TOPIC-019-M0-R2-20261202
- writer_epoch: none (original direct channel; no gateway fencing claimed)
- lease_expires_at: none
- write_state: CLAIMED
- last_synced_event_key: none
- issue_event: none
- claim_tracker_blob: 32765bd08f4d482b97aca51cc13a07a2678c88b7
直接原授权GitHub渠道，采用同一Tracker当前SHA/CAS和稳定事件键；未创建新Writer网关分配，不将直接声明冒充服务端租约。回读后单次发布同键Issue事件，实际回执核对后结算并释放。
