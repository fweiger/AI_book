# GOAL_TRACKER.md — TOPIC-019
## 任务身份
- task_id: AI-BOOK-TOPIC-019-FRONTIER-AI-PACING
- canonical_issue: https://github.com/fweiger/AI_book/issues/78
- protocol_ref: task-center/v1.2.5/ENTRY.md
- protocol_commit: dab9afa4e7008018acaabb4ebf7dca01289411b6
- requirements_revision: 2
- tracker_branch: topic/TOPIC-019/frontier-ai-pacing-20261202
- tracker_path: task-goals/issue-78/GOAL_TRACKER.md
- 所属源仓库: fweiger/AI_book；创建: 2026-12-02；更新: 2026-12-03；当前阶段: R9 七项根因与Q01–Q06统一综合候选稿完成；待真实独立正反方与证据审查。
- 项目入口: [专题 README](../../topics/frontier-ai-pacing/README.md)
- 最新规范 Issue: 2026-12-03 GET 回读；目标偏差：D0（R9根因、因果边及反证综合，AC01–05，revision 2不变）；状态一致性：CONSISTENT（R9证据和Issue事件已回读，原合同不变）。
- Issue同步状态: SYNCED（R9事件7364429687已回读）。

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

- R6：[Q06与反证](../../topics/frontier-ai-pacing/questions.md)、[历史ECI实算](../../topics/frontier-ai-pacing/r6-eci-growth-20261203.md) 已回读；公开镜像257条、目标73条（46/27）、共同41月。前后12月增量OpenAI 15.99→22.90、Anthropic 18.54→21.62；OpenAI 5–8月阶段性放缓，9–11月反转；固定窗口及不同终点结果，不支持持续减速。官方最新CSV未取回、历史评分会修订；METR独立MCI区间跨1；训练收益递减和真实经济动机仍UNKNOWN，独立Agent审查NOT_RUN。所有AC仍PARTIAL。

- R7：[强化学习边际收益证据矩阵与真实瓶颈](../../topics/frontier-ai-pacing/r7-rl-marginal-returns-20261203.md) 已写入并回读；15项来源定位（含既有同源来源，非15项独立证据），5模型×3数学基准表格重算：普通RLVR pass@1 +4.83pp、pass@256 −0.52pp；额外教师指导的课程RL +9.50/+9.76pp。ScaleRL固定配置条件饱和有支持；ProRL、CoT验证、工具交互等反例限制强命题。GRPO二元奖励混合组概率理论计算；真实公司信号分布UNKNOWN。Anthropic自报2月回退3天、4月生产RL环境变更冻结约1月、超过10%环境被标记有问题，春季审核赶不上环境建设；OpenAI 8-26调查明确训练奖励错配、部分RL暂停与返工。H6a条件支持，不能推出H6b持续整体减速或H6c经济动机；独立复现与独立Agent审查NOT_RUN，AC01–05仍PARTIAL。

- R8：[双公司实际研发中断、能力与经济约束](../../topics/frontier-ai-pacing/r8-event-economics-20261203.md) 已写入并回读。18组来源注册（含既有及同事件资料），按事件/披露/行动/恢复时间区分11项记录。OpenAI官方确认9-20→10-01暂停11天；Anthropic招股书承认历史失败或不达预期训练造成资源损失，10月超过1个月延期与11月最少6周计划是否重叠未知，不累加。Anthropic Q2→Q3收入/算力及基础设施费用2.08→1.72（未舍入值环比−17.31%），SEC归因高价短期算力等；OpenAI收入与能力增量Q3反弹。外部反证METR Anthropic AECI1.9倍、OpenAI固定留出集损失下降斜率4–10倍；AISI 12-01同一受控任务两代模型推理估计成本下降60.84%。真实局部工程约束有据，经济动机及私有同预算效率UNKNOWN，独立Agent审查未完成。AC01–05 PARTIAL。

- R9：[七项根因、六项用户研究问题、证据与反证综合候选稿](../../topics/frontier-ai-pacing/r9-integrated-causes-20261203.md) 已写入并回读；关键来源J01–13按事实/立场/机制/未知及同源关系分级。METR 11-20任务全生命周期成本估计：控制人类任务时长，高成本组平均2.9倍、50%时间跨度约为低成本组1/2.9，增长倍增期相近，R²残差关系约0.14；非公司实际训练成本。外部评估J11：11周、2.5 FTE，存在访问审批、删节与算力分配核验取消，但保留方法和结论独立权；不能推出外审无效或逃责动机。研发自动化、实际环境/验证积压及中断有证据；完整RSI、普遍不可预测、内部同预算RL效率、真实商业动机仍未知；持续整体能力减速未获支持。完成README/来源账本/Q01–06/原三方任务书更新；5个本轮修改文件逐一回读，51处仓内相对链接指向15个唯一文件，15/15可读，7/7根因、6/6问题、13/13来源组ID覆盖，5/5在原PR #79。结构核验PASS；综合PASS_WITH_LIMITS，独立投稿NOT_RUN、未核所有外链或全部全文、未合并PR，AC01–05整体仍PARTIAL。

## 5. 阻断与未受影响工作
| 问题 | 影响 | 继续工作 | 决定 |
|---|---|---|---|
| 内部日志、数据及部分方法不可得 | AC01/02/03独立复现 | 原始公开原因、技术案例和反证 | 保留缺口 |
| 实际安全时间序列不可得 | AC04因果及时间余量量化 | 证据分层与可证伪机制 | 不拟合、不虚报 |
| 用户排除方案研究 | 不再研究政策、冷却期等 | 仅WHY和实际问题 | 原R3动作撤销 |
| 公开仓库边界 | 私人资料、攻击细节不得公开 | 原创分析与公开链接 | 脱敏 |

| 官方12-02 CSV及私有训练成本/奖励日志未取得 | AC01/02/04的最新全量及单位投入因果验证 | 固定镜像实算、独立论文与同基础模型固定预算证据 | 明确版本，不补造数据 |

## 6. 执行路径调整记录
2026-12-02 R2：新增S12/S13，保留原合同。
2026-12-02 R3：H2机制卡及S14–16，曾提出政策机制比较。
2026-12-02 R4：用户明确纠偏，revision 2，停止方案研究；保留全部历史研究证据；原R3下一步仅历史，不再有效。任务协议pin不变。

2026-12-02 R5：按用户要求将五项观点及正反方/独立审查框架作为原因证据收敛方法；原Goal/Scope/AC与等级不变。先保存观点，执行型Codex调用不必要，已停止该路径。

2026-12-03 R6：据用户新增视角完成Q06公开能力增长检验；原三方审查继续，优先补上尚未可证的强化学习边际收益机制；不改变Goal/Scope/AC。

2026-12-03 R7：固定配置RL收益证据与反例已核对、表格与理论计算完成；回到WHY-only主线，将奖励设计、验证吞吐、实际返工与公开降速行动的时间链整合，避免只围绕RL局部扩展。原合同不变。

2026-12-03 R8：核对原始公司披露、独立调查与SEC财务，完成实际事件与季度公开能力/经济时间对齐；将H6局部研究收敛至原WHY-only综合，保留强反证与缺失字段，原合同不变。

2026-12-03 R9：原R4–R8证据按原WHY-only合同收敛成候选综合，补充任务验证成本与外部审查边界，扩展原三角色任务书至Q06（3×6=18个审查单元而非18个Agent），同步专题索引并完成有界结构检查。研究合同不变，不继续无边界搜集。

## 7. 下一步
**当前唯一下一步：** 依原Round 01任务书收集真正独立的A/B/C对Q01–Q06逐项证据与反证投稿，以R9统一稿为候选、C先独立重建证据再核A/B；只针对实质异议补缺，不假造角色或回执。没有真实独立投稿时保留NOT_RUN，AC05不验收，不研究降速方案、不启动远程/Codex Exec、不擅自合并PR。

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

| 2026-12-03 / R6 | Q06登记；73条模型记录月末公开前沿、3/6/12月窗口、8–11月端点敏感性；METR交叉核验 | AC01/02/04/05 | [R6](../../topics/frontier-ai-pacing/r6-eci-growth-20261203.md) | D0；描述性PASS_WITH_LIMITS，官方新CSV及真实成本未取得，独立QA未做 | 固定预算RLVR边际收益原始证据审查 |

| 2026-12-03 / R7 | RL边际收益原始证据及反例；15格重算；二元奖励信号概率；真实RL训练验证/返工瓶颈 | AC01–05 | [R7](../../topics/frontier-ai-pacing/r7-rl-marginal-returns-20261203.md) | D0；描述性PASS_WITH_LIMITS；未训练/未独立复现，私有成本/奖励分布UNKNOWN | 双公司真实事件与原因时间线综合审查 |

| 2026-12-03 / R8 | 双公司实际研发中断、季度能力与财务对齐；SEC与外部反证核查 | AC01–05 | [R8](../../topics/frontier-ai-pacing/r8-event-economics-20261203.md) | D0；描述性PASS_WITH_LIMITS；私有成本、真实动机及独立审查未知 | 七根因/Q01–06统一候选原因证据矩阵与专题入口结构审计 |

| 2026-12-03 / R9 | 七根因及六问题综合候选矩阵；13组来源分级及同源映射；专题入口、来源索引和三方任务书；5文件、51相对链接/15唯一目标结构核验 | AC01–05 | [R9](../../topics/frontier-ai-pacing/r9-integrated-causes-20261203.md) | D0；结构PASS；综合PASS_WITH_LIMITS；独立角色NOT_RUN、内部数据/完整复现仍缺 | 原三方真实独立审查与有界异议处理 |

## 10. 最近一次状态一致性回读
- active_event_key: none
- active_digest: none
- writer_owner: none
- writer_epoch: none
- lease_expires_at: none
- write_state: SYNCED
- last_synced_event_key: TOPIC-019-R9-INTEGRATED-CAUSES-20261203
- issue_event: https://github.com/fweiger/AI_book/issues/78#issuecomment-7364429687
- claim_tracker_blob: 25fbb7a6f80de9193e336fda759b7c2e62f32495
原通道CAS声明；未声称网关租约或外部fencing。R9综合证据blob 9a8b608a70ad29c51069aaff21f91bb32417cf63；README 614ac3e4b2aa970b24364c19ed5e09b4f1657f4f；sources 829f7037799b1294dd7daee11cea7fdf672866f0；questions 9de2cdb75039ed5b08acb41e89ae25d2a6064319；Round 01 a02e3385fc0cb53c065c12ffd1c39ba914272ac3。R8结算保留在§9及历史快照。

R9结算回执：评论7364429687，正文SHA256 b77bd1aa96d9e2671463e103b496cd71322920f01a04cfcf2d2a7a8c81192e96；评论写入后已验证，按原CAS声明结算并释放本轮owner。
