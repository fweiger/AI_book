# GOAL_TRACKER.md — TOPIC-019
## 任务身份
- task_id: AI-BOOK-TOPIC-019-FRONTIER-AI-PACING
- canonical_issue: https://github.com/fweiger/AI_book/issues/78
- protocol_ref: task-center/v1.2.5/ENTRY.md
- protocol_commit: dab9afa4e7008018acaabb4ebf7dca01289411b6
- requirements_revision: 1
- tracker_branch: topic/TOPIC-019/frontier-ai-pacing-20261202
- tracker_path: task-goals/issue-78/GOAL_TRACKER.md
- 所属源仓库: fweiger/AI_book；创建与更新: 2026-12-02；当前阶段: M0-R3完成关键方法与H2卡；M0剩余缺口保留PARTIAL，推进M2/M3。
- 项目入口: [专题 README](../../topics/frontier-ai-pacing/README.md)
- 最新规范 Issue: 2026-12-02 GET 回读；tracker blob 以每次 GET 为准；目标偏差 D0（H2机制卡推进AC01/02/03；原目标不变）；状态一致性 CONSISTENT（原R2事件已核，R3证据已回读；独立QA未做）。
- Issue同步状态: CLAIMED / 待R3唯一事件回读结算。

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
| AC02 | 公开报告与独立评估交叉核验 | PARTIAL | [H2机制卡](../../topics/frontier-ai-pacing/h2-safety-capability-gap-20261202.md)；S13独立盲测/生产迁移边界、S05/S10方法 |
| AC03 | 事件/政策/技术门槛核查 | PARTIAL | [H2机制卡](../../topics/frontier-ai-pacing/h2-safety-capability-gap-20261202.md)；S12代理反例、S14–S16外部证据 |
| AC04 | 竞争解释与反证审查 | NOT_RUN | 假说见 Issue |
| AC05 | 文件回读、结构检查及独立审核 | PARTIAL | 本文件及专题草稿 |

## 2. 目标贡献
澄清主动放慢前沿能力增长的技术原因、真实风险与竞争约束；为开放讨论提供可审计证据，而非先下结论。

## 3. 当前执行路径
| 阶段 | 预期结果 | AC | 状态 |
|---|---|---|---|
| M0 原始资料 | 逐条来源及主张证据矩阵、方法限制 | AC01 | PARTIAL |
| M1 研发机制 | 能力—R&D—反馈环；验证瓶颈 | AC02 | PARTIAL（M0交叉核对） |
| M2 风险与治理 | 事件、监控、闸门、规则适用 | AC03 | PARTIAL（H2机制卡已形成，待政策映射） |
| M3 竞争解释 | 多假说、反证与开放讨论 | AC04 | NOT_RUN |
| M4 审查入库 | 结构化知识草稿、独立审核 | AC05 | PARTIAL |

## 4. 当前检查点
- R3实际完成：[H2机制卡](../../topics/frontier-ai-pacing/h2-safety-capability-gap-20261202.md)及[研究记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-r3-safety-gap.md)，S12/S13方法及反例、S05正文和S10稳健性审查；新增S14 UK AISI系统卡外部评估、S15 11月30日技术综述、S16 11月23日独立监测试验。累计16项来源，阅读深度各异。
- S13 PGR0.23→0.97是特定实验结果，评分反复反馈不构成真正盲测，生产迁移+0.5分噪声内；S12 Fig7–8同能力对照否定单代理普适；S14同系审核相关失效；S16单配置测试漏检率0.2%–23%，不外推生产概率。
- 建立T_gen、T_assure、时间余量M、有效验收吞吐/积压、观测—检测—干预条件链、独立迁移质量等可证伪定义；未拟合或复现，不宣称安全必然落后。
- AC01/02/03/05 PARTIAL，AC04 NOT_RUN；M0仍有S05折叠方法、S06/S07/S13首发日期、S09日志/附录、S12图表精确数据及独立复现缺口。D0：证据直接推进原Goal，原合同不变；独立QA、结构验证未做。

## 5. 阻断与未受影响工作
| 问题 | 影响 | 可继续工作 | 决定 |
|---|---|---|---|
| 内部数据、部分方法与发布日期不可得 | AC01/02/03完整复现与日期核对 | 政策机制、外部资料、反证 | 记录缺口，不重复阻断主线 |
| 实际安全和能力时间序列不可得 | 无法拟合时间差和真实事故概率 | 可证伪指标与公开证据矩阵 | 模型仍候选 |
| 公共仓库边界 | 不公开私人转写和攻击细节 | 原创分析、公开来源链接 | 不改变权限 |

## 6. 执行路径调整记录
2026-12-02 R2：增加S12/S13作为直接相关的机制证据/反证，不改变Goal/Scope/AC。
2026-12-02 R3：H2机制卡完成候选版，新增S14–S16；M0剩余缺口保留PARTIAL，下一步从重复资料核查转向政策机制与竞争性反证审查，仍在原Scope，不降低验收。

## 7. 下一步
**当前唯一下一步：** 进入M2/M3的首轮政策机制审查：逐项核对原声明S01–S03与S15，建立措施—作用对象—H2机制—安全验收指标—竞争性反证矩阵，区分自愿承诺、实际行动和立法建议，比较减速、冷却期、能力闸门、限制内部使用、独立评估；保留M0剩余日期/折叠方法/原始数据缺口而不反复停滞。
对应AC03/04（AC01余项保留）；验收：逐项原文定位、实施日期/范围、措施实际或建议状态、风险边与可衡量反证；不能从机构政策推出其唯一真实动机。优先级：已具备关键H2证据，政策映射比重复追索不可得的内部日志更能推进未完成AC。

## 8. 每次继续前恢复核对
读取原 Issue、唯一 Tracker 及锁定 SHA 的 ENTRY/CONTINUE；核实真实证据与状态；判断目标偏差和一致性；重新决定最高价值动作；按实际权限提交并双回读；未知外部效果不重复写。

## 9. 执行检查点历史
| 日期 | 实际工作 | AC | 证据 | 偏差与限制 | 历史下一步 |
|---|---|---|---|---|---|
| 2026-12-02 / M0-R1 | 完整转写阅读、核心来源注册、初步核对、研究入口 | AC01/05 | [#78](https://github.com/fweiger/AI_book/issues/78) | D0；独立审查未完成 | 逐项原文矩阵 |
| 2026-12-02 / M0-R2 | S01–S11逐项关键原文核对；S12/13新增；更正RSI归因与AL4分母；明确METR反证及监测性限制 | AC01/02/03/05 | [证据矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-source-audit-r2.md) | D0；完整方法/独立复现未完 | 完成M0剩余原始方法核查，优先精读S12监测性及S13 AI辅助安全研发原研究（含反例、方法边界、独立评估），结合S05与S10的统计口径，形成可证伪的H2安全/能力增速差机制卡；保留S06/S07首发日期及原始数据不可得的缺口。 |
| 2026-12-02 / M0-R3 | S12/S13方法及反例、S05/S10补核；S14–16外部来源；H2可证伪机制卡、时间余量和有效监督指标 | AC01/02/03/05 | [机制卡](../../topics/frontier-ai-pacing/h2-safety-capability-gap-20261202.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-r3-safety-gap.md) | D0；未拟合、独立QA未做 | 进入M2/M3的首轮政策机制审查：逐项核对原声明S01–S03与S15，建立措施—作用对象—H2机制—安全验收指标—竞争性反证矩阵，区分自愿承诺、实际行动和立法建议，比较减速、冷却期、能力闸门、限制内部使用、独立评估；保留M0剩余日期/折叠方法/原始数据缺口而不反复停滞。 |

## 10. 最近一次状态一致性回读
- active_event_key: TOPIC-019-M0-R3-20261202
- active_digest: evidence_git_blob:ed6b5f08c0f7df766eb0c7233dd38ded01eb6893; session_git_blob:1eeb4e2f386ff713e0b59fd7cdb3142e54fb3b8d
- writer_owner: web-chat-TOPIC-019-M0-R3-20261202
- writer_epoch: none (original direct channel)
- lease_expires_at: none
- write_state: CLAIMED
- last_synced_event_key: TOPIC-019-M0-R2-20261202
- issue_event: https://github.com/fweiger/AI_book/issues/78#issuecomment-7335313610
- claim_tracker_blob: e0e70923e1514f1d90193662e2614095a0ba9ac6
原授权直接通道；原R2唯一事件和空闲声明已核，不声称网关外部fencing。CAS声明回读后单次发R3事件，回读后结算并释放本轮声明。
