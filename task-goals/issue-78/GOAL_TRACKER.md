# GOAL_TRACKER.md — TOPIC-019
## 任务身份
- task_id: AI-BOOK-TOPIC-019-FRONTIER-AI-PACING
- canonical_issue: https://github.com/fweiger/AI_book/issues/78
- protocol_ref: task-center/v1.2.5/ENTRY.md
- protocol_commit: dab9afa4e7008018acaabb4ebf7dca01289411b6
- requirements_revision: 2
- tracker_branch: topic/TOPIC-019/frontier-ai-pacing-20261202
- tracker_path: task-goals/issue-78/GOAL_TRACKER.md
- 所属源仓库: fweiger/AI_book；创建与更新: 2026-12-02；当前阶段: R5五项用户观点登记与三方讨论框架；待真实独立讨论。
- 项目入口: [专题 README](../../topics/frontier-ai-pacing/README.md)
- 最新规范 Issue: 2026-12-02 GET 回读；tracker blob 以每次 GET 为准；目标偏差：D0（用户要求把WHY相关五项观点写入专题，组织正反方及独立审查；原revision 2不变）。状态一致性：CONSISTENT（原合同、R5证据和唯一事件已回读）。
- Issue同步状态: SYNCED（R5唯一事件7336664571已回读）。

## 1. 批准目标基线
## Goal
依据用户2026-12-02本轮明确纠偏：只研究为什么前沿AI实验室认为必须降速，具体遇到了什么技术、认知及工程问题，为什么这些问题需要更多时间才可能解决。以公开声明、论文、实际事件和独立评估为证据，形成根因综合、因果机制及反证；不研究如何降速。

## Scope
1. 核对Anthropic与OpenAI公开陈述的直接原因、实际遇到的困难和触发事件，区分已观察事实、机构判断、未来风险预测。
2. 分析AI研发自动化与递归加速、能力跃迁的不可预测性、对齐、可监测性、可解释性、评价与科研验证、安全工程及模型权重保护等根因。
3. 对每项原因说明具体问题、证据、严重性/适用边界、为什么能力增长速度会放大问题及额外研究时间可能有什么作用；保留AI辅助安全研究和更强模型行为改善等反证。
4. 竞争/资源因素仅作为解释为何提出降速的背景及待核替代原因，不展开治理措施或壁垒方案。以2026年原始公开资料为主，补充直接相关文献；记录事件与发布日期及阅读深度。

## Non-goals
不研究或比较降速方案、冷却期、能力上限、监管制度及其实施，不设计政策或验收闸门；不预设降速必要或有效；不把机构自述当独立验证，不把预测当事实，不认定完整RSI已实现，不将loss当通用IQ或危险阈值。不开展攻击复现、不获取内部模型/私有数据、不改变生产系统。

## Deliverables / AC（revision 2）
- AC01 原始资料与主张证据矩阵：原始链接、日期、阅读深度及证据边界可回读。
- AC02 研发加速与能力不可预测：区分辅助/部分递归/完全RSI，核对增长事实、归因、瓶颈及反证。
- AC03 技术问题与真实事件：核对对齐、监测、解释、科研验证、安全工程问题及其时间相关机制；区分已发生、预测及未知。
- AC04 原因综合：回答为什么现在降速、具体遇到什么问题、为何更多时间可能有用；说明两公司直接公开理由、共同原因、替代解释与证据强弱，不比较降速方案。
- AC05 结构化交付：来源账本、原因综合、研究记录、专题入口及唯一Tracker；独立审核和结构检查，未合并不称正式入库。
- 各AC以Tracker动态区为准；原因综合首稿完成，完整独立核查仍PARTIAL。

revision 1原合同保留于[历史快照](https://github.com/fweiger/AI_book/blob/0559b0e60e032ab99930e862b57dce96d8848d7f/task-goals/issue-78/GOAL_TRACKER.md)；revision 2由用户明确要求收窄至WHY。

| AC ID | 验证方式 | 当前状态 | 证据 |
|---|---|---|---|
| AC01 | 原始URL、日期、阅读深度 | PARTIAL | [R2矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md)；[R4综合](../../topics/frontier-ai-pacing/why-frontier-ai-pacing-20261202.md)；17项来源不同深度 |
| AC02 | 研发反馈、归因、反证 | PARTIAL | [H2机制卡](../../topics/frontier-ai-pacing/h2-safety-capability-gap-20261202.md)及R4 |
| AC03 | 技术缺陷、事件、时间相关机制 | PARTIAL | [R4综合](../../topics/frontier-ai-pacing/why-frontier-ai-pacing-20261202.md)；新增S17 |
| AC04 | 直接原因、共同机制及反证 | PARTIAL | [七项原因首稿](../../topics/frontier-ai-pacing/why-frontier-ai-pacing-20261202.md)，独立审查未做 |
| AC05 | 文件回读、结构与独立审核 | PARTIAL | 原Draft PR #79；本轮新增报告与记录 |

## 2. 目标贡献
解释为什么当前前沿AI实验室认为需要降速，具体技术、认知及工程困难是什么、为什么这些问题与发展速度相关。不是政策或方案设计。

## 3. 当前执行路径（revision 2）
| 阶段 | 预期结果 | AC | 状态 |
|---|---|---|---|
| M0 原始资料 | 主张与证据矩阵 | AC01 | PARTIAL |
| M1 研发机制 | 能力增长、研发反馈和不可预测性 | AC02 | PARTIAL |
| M2 技术根因 | 对齐、监测、解释、验证、工程、真实事件 | AC03 | PARTIAL |
| M3 原因综合 | 为什么现在、为何需时间、证据强弱与反例 | AC04 | PARTIAL（首稿完成） |
| M4 审查入库 | 独立审查及结构检查 | AC05 | PARTIAL |

## 4. 当前检查点
- 用户2026-12-02明确只研究为什么降速，排除降速方案。R3历史下一步撤销，需求revision 1→2，原任务/协议不变。
- R4新增[原因综合](../../topics/frontier-ai-pacing/why-frontier-ai-pacing-20261202.md)、[研究记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-r4-why-pacing.md)、S17 Anthropic 2026-07-30事件调查；累计17项来源，按实际阅读深度。
- Anthropic CEO明确两项促因（研发正反馈、实际事件）及权重安全/对齐未达提高后的标准；自报18,000+内部安全问题修复、正再转移100+人员至安全工作。OpenAI直接关注超出人类理解后的控制与监测性。七项根因与时间相关因果链已整理，非独立复现或完整因果识别。
- AC01–05 PARTIAL。内部数据、部分方法/首发日期、实际安全时间差、独立QA仍未验证。不得声称降速唯一必要、完整RSI实现或所有模型更不安全。
- R5实际完成：[Q01–Q05用户观点与可证伪假说](../../topics/frontier-ai-pacing/questions.md)、[三方任务书](../../topics/frontier-ai-pacing/debates/round-01.md)、[R5讨论记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-r5-user-hypotheses.md)；新增S18外部评估证据线索。正方、反方、独立证据审查为三类讨论角色，覆盖五项问题；独立Agent实际讨论NOT_RUN。未把责任动机写成事实；不调用Codex Exec或远程电脑继续本任务。

## 5. 阻断与未受影响工作
| 问题 | 影响 | 继续工作 | 决定 |
|---|---|---|---|
| 内部日志、数据及部分方法不可得 | AC01/02/03独立复现 | 原始公开原因、技术案例和反证 | 保留缺口 |
| 实际安全时间序列不可得 | AC04因果及时间余量量化 | 证据分层与可证伪机制 | 不拟合、不虚报 |
| 用户排除方案研究 | 不再研究政策、冷却期等 | 仅WHY和实际问题 | 原R3动作撤销 |
| 公开仓库边界 | 私人资料、攻击细节不得公开 | 原创分析与公开链接 | 脱敏 |

## 6. 执行路径调整记录
2026-12-02 R2：新增S12/S13，保留原合同。
2026-12-02 R3：H2机制卡及S14–16，曾提出政策机制比较。
2026-12-02 R4：用户明确纠偏，revision 2，停止方案研究；保留全部历史研究证据；原R3下一步仅历史，不再有效。任务协议pin不变。

2026-12-02 R5：按用户要求将五项观点及正反方/独立审查框架作为原因证据收敛方法；原Goal/Scope/AC与等级不变。先保存观点，执行型Codex调用不必要，已停止该路径。

## 7. 下一步
**当前唯一下一步：** 围绕Q01–Q05开展正方、反方和独立证据审查的开放讨论，按Round 01任务书分别收集原始证据、反证和否证条件；真实独立AI投稿尚未收到时记NOT_RUN，不把单模型模拟辩论当独立验证。继续WHY-only，不启动Codex Exec或远程执行。
对应AC02/03/04/05；验收：每项原始定位、支持与反证、独立证据边界、可证伪条件；按角色保存真实来源与独立性。既有七项根因作为证据底座，不转向方案研究，不擅自启动执行型工具。

## 8. 每次继续前恢复核对
读取原 Issue、唯一 Tracker 及锁定 SHA 的 ENTRY/CONTINUE；核实真实证据与状态；判断目标偏差和一致性；重新决定最高价值动作；按实际权限提交并双回读；未知外部效果不重复写。

## 9. 执行检查点历史
| 日期 | 实际工作 | AC | 证据 | 偏差与限制 | 历史下一步 |
|---|---|---|---|---|---|
| 2026-12-02 / M0-R1 | 完整转写阅读、核心来源注册、初步核对、研究入口 | AC01/05 | [#78](https://github.com/fweiger/AI_book/issues/78) | D0；独立审查未完成 | 逐项原文矩阵 |
| 2026-12-02 / M0-R2 | S01–S11逐项关键原文核对；S12/13新增；更正RSI归因与AL4分母；明确METR反证及监测性限制 | AC01/02/03/05 | [证据矩阵](../../topics/frontier-ai-pacing/evidence-matrix-20261202.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-source-audit-r2.md) | D0；完整方法/独立复现未完 | 完成M0剩余原始方法核查，优先精读S12监测性及S13 AI辅助安全研发原研究（含反例、方法边界、独立评估），结合S05与S10的统计口径，形成可证伪的H2安全/能力增速差机制卡；保留S06/S07首发日期及原始数据不可得的缺口。 |
| 2026-12-02 / M0-R3 | S12/S13方法及反例、S05/S10补核；S14–16外部来源；H2可证伪机制卡、时间余量和有效监督指标 | AC01/02/03/05 | [机制卡](../../topics/frontier-ai-pacing/h2-safety-capability-gap-20261202.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-m0-r3-safety-gap.md) | D0；未拟合、独立QA未做 | 进入M2/M3的首轮政策机制审查：逐项核对原声明S01–S03与S15，建立措施—作用对象—H2机制—安全验收指标—竞争性反证矩阵，区分自愿承诺、实际行动和立法建议，比较减速、冷却期、能力闸门、限制内部使用、独立评估；保留M0剩余日期/折叠方法/原始数据缺口而不反复停滞。 |
| 2026-12-02 / R4 | 用户纠偏WHY-only；revision 2；S17与七项原因综合；直接触发因素、实际技术缺陷及反证 | AC01–05 | [原因综合](../../topics/frontier-ai-pacing/why-frontier-ai-pacing-20261202.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-r4-why-pacing.md) | 旧下一步撤销；新动作D0；独立QA未做 | 围绕七项根因进行证据收敛：优先核查对齐、监测、解释、评价与验证为何跟不上能力增长，补充直接触发降速的已发生技术案例及反证，形成原因—问题—证据—为什么时间相关—未知矩阵的独立审查版；不进入任何降速方案研究。 |
| 2026-12-02 / R5 | 用户五项观点与反假说登记；三方任务书；S18证据线索 | AC01–05 | [问题](../../topics/frontier-ai-pacing/questions.md) · [讨论任务书](../../topics/frontier-ai-pacing/debates/round-01.md) · [记录](../../topics/frontier-ai-pacing/sessions/2026-12-02-r5-user-hypotheses.md) | D0；独立角色实际运行NOT_RUN | 围绕Q01–Q05开展正方、反方和独立证据审查的开放讨论，按Round 01任务书分别收集原始证据、反证和否证条件；真实独立AI投稿尚未收到时记NOT_RUN，不把单模型模拟辩论当独立验证。继续WHY-only，不启动Codex Exec或远程执行。 |

## 10. 最近一次状态一致性回读
- active_event_key: none
- active_digest: none
- writer_owner: none
- writer_epoch: none
- lease_expires_at: none
- write_state: SYNCED
- last_synced_event_key: TOPIC-019-R5-USER-HYPOTHESES-20261202
- issue_event: https://github.com/fweiger/AI_book/issues/78#issuecomment-7336664571
- claim_tracker_blob: none
原revision 2不变；CAS声明32c447b1425706b90b521808e5142e8dc6b9d489、R5唯一评论7336664571已完整回读；questions blob caf2d373cae67ad439de8d44c968d63fa412f39b，debate blob 4f34ffbf48d3c1d84f683dca83d9d9933fde70d4；评论正文SHA256 022def49675a4c19e657a10a0839f7ba252294e8525b0cfd5d35c725d9e5f9cb。仅释放本轮自己的声明，不声称网关租约或外部fencing。独立Agent实际讨论NOT_RUN。
