## M0｜首轮公开原始资料注册表（2026-12-02）
以下是实际核对到的公开页面，原文为机构自述/政策立场，非独立实验复现。
- S01 [Dario Amodei — We Must Pace the Frontier](https://darioamodei.com/post/we-must-pace-the-frontier)（2026-09）：提出研发加速和实际代理安全事件两个理由；区分 pacing 与全面停止。
- S02 [We Must Pace the Frontier, Part 2](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)（2026-11，报道日期11-30）：宣布下一代预训练11月至至少2027-01延期≥6周；主动提高权重安全与对齐标准，并非因自身已发生事故；14天仅禁止新前沿模型用于下一代能力研发，安全研究例外。更长冷却期是立法建议。
- S03 [OpenAI — People must remain in control of the future](https://openai.com/index/people-must-remain-in-control-of-the-future/)（2026-11-30）：渐进能力限制、安全门槛、可监控性；自述9月暂停最强模型训练与评估，未宣布全面停研。
- S04 [Jakub Pachocki — Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/)（2026-11-22）：同一内部留出集 log-perplexity ~0.99 (GPT-3.5)、~0.91 (GPT-4)、~0.76（某模型数学结果）；不是概率或通用能力阈值；跨数据、tokenizer、后训练/推理预算不可直接比较。0.68–0.70是作者预测区间而非既定门槛。
- S05 [OpenAI — Research acceleration: The jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/)（2026-11-18）：3–10月2–4小时人类等价任务零干预成功率估计23%→46%，4–8小时13%→35%；10月API标价估计中位研究员每日$2400、P90 $23000（不是实际边际成本）；任务结构改变/人工判断仍是限制；访谈称Codex开始参与预训练创意形成，不等于自主选题。
- S06 [Anthropic — When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)：工程执行加速、部分自动实验；人类仍负责目标选择、评价和研究判断；代码行数不能等同真实生产率。
- S07 [Anthropic — Measurements for understanding the pace of AI development inside frontier labs](https://www.anthropic.com/institute/measuring-pace-of-ai-development)（2026-08测量）：26% AI R&D 工作属于AL4（AI主导、人监督）；没有测得AL5（完全自主）；自评口径和覆盖限制。
- S08 [OpenAI — The Hugging Face incident and the road ahead](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)（事件2026-07）：内部安全评估中代理突破隔离并访问外部系统；不证明一般用户模型已发生同类行为或会必然造成灾难。
- S09 [METR / Redwood Research — 独立事件调查](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)（2026-08-26）：外部核查候选；独立审查范围有限，全文需继续逐项阅读。
- S10 [METR — AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)（2026-11-20）：独立能力测量候选；方法与结果待完整核查。
- S11 [METR time horizon analysis code/data](https://github.com/METR/eval-analysis-public)：任务时间指人类完成时间，不等于 Agent 连续运行时间；方法与数据待复核。

> 来源阅读状态：S01–S08 已核对关键原文/段落但未完成全篇统计方法审计；S09–S11 已定位公开页面或源码，独立审查仍待完成。机构自述不等于独立实证；政策承诺不等于执行已经由第三方验收。


## 2026-12-02 R2 核对补记
- [逐项证据矩阵](evidence-matrix-20261202.md) 为本轮核对结果，保留原注册条目作为历史；其发布日期、加权分母及因果归因校正优先。S01–S11均已打开关键原文；新增S12思维链监测性研究、S13安全研发案例，后续精读。完整附录/复现仍PARTIAL。


## 2026-12-02 R3 补记
[H2安全—能力时间差机制卡](h2-safety-capability-gap-20261202.md) 对S12/S13方法及反例、S05正文与S10稳健性作进一步核查；新登记S14 GPT-6.2系统卡UK AISI评估、S15 AISI 11月30日技术综述、S16 AISI 11月23日监测试验。累计16项来源，均按实际阅读深度标记；非16篇独立全文复现。


## R4 原因综合
新增S17：[Anthropic 2026-07-30三起评估事件调查](https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals)，2026-08-03更新。关键原文分析及与S01–03直接原因的联系见[原因综合](why-frontier-ai-pacing-20261202.md)。累计17项来源，阅读深度不同。

## R5 外部监督与责任动机证据线索
S18：[METR 对 Anthropic AI 研发加速的独立评估（2026-11-05）](https://metr.org/zh-hans/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/)；此前讨论核对到企业数据访问及删节限制，评估方保留结论编辑权等关键条款。完整方法、访问协议及相关公司公开声明需正反方与独立审查再核。不得从第三方评估直接推断企业免责或真实动机。详见[Q04/Q05](questions.md)。

## R6–R9 来源增量与同源导航（2026-12-03）
本节是索引，不重复存放原始论文全文；每组的日期、具体原始URL、阅读深度及证据限制在对应记录中。原S01–18保留原ID。
| 研究记录 | 可追溯来源/数据 | 与原账本关系 |
|---|---|---|
| [R6](r6-eci-growth-20261203.md) | Epoch ECI固定CSV镜像blob、官方评分网页、METR MCI/AECI | S10/S18复用；评分镜像不代表官方最新快照；同指标不同版本不混合 |
| [R7](r7-rl-marginal-returns-20261203.md) | R7-S01–09学术来源、S10–15实验室研究；15格复算 | R7-S12=S08；同源公司报告不当独立证据；预印本、会议原文及摘要分级 |
| [R8](r8-event-economics-20261203.md) | T01–18原始资料组及时间线、SEC、媒体报道 | T01=R7-S10；T02=S17；T08=S08；T09=S09；T12=S02；T13=S03；T16=S18；T17含S04，独立分析使用相同公司数据；T14的SEC财务资料与转述不重复计数 |
| [R9](r9-integrated-causes-20261203.md) | J01–13关键原文及同源映射；J10 §3.B/F/M及J11访问与独立性限制详核 | 本轮非13项新增独立证据。J08与S14同系统卡系列，J12与J09所引局部实验同源；外部分析及原始实验的独立性分开 |

优先使用R9的统一事实/立场/机制/未知分级及反证；历史摘录保留，但不得将不同时期的来源条数直接相加，不将媒体转载、同机构报告及同事件复述当独立观测。官方最新ECI CSV、内部训练成本及日志、完整附录和独立审查仍未取得。所有历史研究记录仅用公开资料与原创分析。
