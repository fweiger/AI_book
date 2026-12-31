# 2026-12-31｜首轮直接 SCA/SCD 证据地图

## 本轮问题

围绕 AI_book #157 的核心目标，优先寻找睡眠与心源性猝死/心脏骤停的直接人群研究，并与一般 CVD 睡眠证据及权威指南区分。

## 实际检索与阅读

本轮通过 PubMed、AHA/ACC 官方期刊页面、UK Biobank publication index 检索。已读取以下 PubMed 摘要或官方声明章节片段：

1. Yang et al., 2025, *Resuscitation*, PMID 40783099：UK Biobank 414,625 人，13.93 年中位随访，2,545 incident SCA；健康睡眠复合评分 4–5 对比 0–1 的 HR 0.81（95% CI 0.65–1.00），每增加 1 分关联约 5% 风险下降。
2. Gami et al., 2013, *JACC*, PMID 23770166：10,701 名接受诊断性多导睡眠监测的成人，142 例复苏成功或致死 SCD；最低夜间氧饱和度在多变量分析中仍与 SCD 相关。
3. Khan et al., 2018, *Am J Med*, PMID 30076817：2,361 名中年男性，25.9 年中位随访；长睡眠最高与最低四分位比较的 SCD HR 1.20（95% CI 0.78–1.86），统计不显著。
4. Huang et al., 2020, *JACC*, PMID 32138974：MESA 1,992 人；睡眠时长与时点的日间变异和复合 CVD 事件相关，但该终点不是 SCD/SCA。
5. 2026 ACC/AHA 一级预防指南：建议评估成人睡眠健康，7–9 小时是成人睡眠时长建议；睡眠健康还包括时点、规律性、连续性和日间功能。OSA 治疗改善某些风险因素，但随机试验未证明一级预防 ASCVD 事件下降。
6. AHA OSA 科学声明及昼夜节律科学声明：支持 OSA/夜间低氧和昼夜节律紊乱与部分心血管风险有关，但不可把广义 CVD 证据等同于 SCD 证据。

## 本轮得到的判断

### 1. 直接硬终点证据确实存在，但研究问题需要分层

不能把所有论文混为“熬夜导致猝死”。直接 SCA/SCD 研究包括复合睡眠模式、OSA/低氧、睡眠时长等不同暴露；它们的研究设计和人群差异明显。

### 2. OSA/夜间低氧是当前较明确的直接 SCD 研究入口

Gami 2013 研究直接报告 SCD 终点，并发现最低夜间氧饱和度与 SCD 风险相关。但其人群是转诊睡眠实验室的患者，不能直接外推一般人群；仍需独立队列复现及治疗干预硬终点研究。

### 3. 睡眠时长的直接 SCD 证据并非一致

Khan 2018 的 SCD HR 置信区间跨越 1，不能据此声称长睡眠显著增加 SCD，也不能证明睡眠时长与 SCD 无关。2025 UK Biobank 的复合睡眠评分关联不能分解出睡眠时长单独效应。

### 4. 睡眠规律性与复合 CVD 的关系不能直接升级为猝死

MESA 研究用客观腕式活动记录测量规律性，发现高日间变异与 CVD 事件相关；但事件数为 111，且终点是复合 CVD。该结果应保留为机制/风险因素线索，而非 SCD 证据。

### 5. “凌晨 3 点睡”不能成为通用医学阈值

目前发现的权威文件强调多维睡眠健康和昼夜节律因素，并未支持将某一固定钟表时点作为所有人通用的猝死阈值。必须区分 chronotype、内源性昼夜节律、社会时差、规律性、光照和睡眠时长。

## 证据状态与局限

- 本轮主要读取摘要、官方声明检索片段；没有声称完成全部论文全文精读。
- 尚未完成可复现检索式、数据库覆盖、纳入/排除流程及去重记录。
- 尚未系统提取各研究完整协变量、缺失数据、敏感性分析、竞争风险、绝对风险和终点判定规则。
- 观察性研究关联不能自动解释为因果；复合评分不能解释为某一单独睡眠行为的效应。
- 2026 指南为一级预防 ASCVD 指南，不能误称 SCD 专项共识。

## 下一轮

1. 先精读 Yang 2025、Gami 2013、Khan 2018、Huang 2020 的全文及补充材料。
2. 对每项研究按队列选择、暴露测量、终点判定、混杂控制、反向因果、失访和统计不确定性开展质量评价。
3. 扩展睡眠时长、chronotype/社会时差、轮班、失眠、OSA 与恶性心律失常的独立队列和系统综述。
4. 核对 AHA/ACC/ESC/AASM 正式指南及科学声明的原始证据表。
5. 将“支持/反驳/不确定/不可直接推断”分别登记到 claims，不提前形成确定性因果结论。

## 变更记录

- 新建 TOPIC-022 目录结构：README、questions、paper-register、sessions。
- 仅在研究分支写入；未修改 main。
- 本轮没有运行仓库结构校验，尚未创建 PR。

## 补充检索：系统综述与反证（本轮追加）

在首轮直接队列之后，补充检索到两项对证据解释非常关键的 Meta 分析：

- **Zou et al., 2025，OSA 与 SCD 系统综述/Meta 分析**（12 项观察性研究，527,069 人）：总体合并 OR 1.41（95% CI 0.91–2.16，p=0.12），I²=79.3%，未达统计学显著；调整后合并 OR 0.90（0.17–1.98，p=0.10），I²=95.9%。未治疗 OSA 亚组 OR 3.87（1.09–13.81），但置信区间宽且观察性治疗分组容易受混杂/适应证偏倚影响。该综述结论为现有证据不足以确定 OSA 与 SCD 的总体关联。
- **Yin et al., 2017，睡眠时长与总 CVD/CHD/卒中/全因死亡的剂量—反应 Meta 分析**：总 CVD 与睡眠时长呈 U 型关联，最低风险约 7 小时；但该研究没有 SCD/SCA 专项终点，不能拿其 U 型曲线作为猝死曲线。

这两项文献改变了首轮判断的表达方式：OSA 不能被简单标为“已证实的 SCD 风险因素”；应标记为“单队列有信号，但总体 Meta 分析不确定且异质性高”。睡眠时长的 U 型关联也只能用于一般 CVD 背景，不可直接外推到 SCD。

来源：
- Zou X, Zhou X, Yi S. *BMC Cardiovasc Disord*. 2025;25:751. PMID 41120867. DOI 10.1186/s12872-025-05193-7. https://pubmed.ncbi.nlm.nih.gov/41120867/
- Yin J, Jin X, Shan Z, et al. *J Am Heart Assoc*. 2017;6(9):e005947. PMID 28889101. DOI 10.1161/JAHA.117.005947. https://pubmed.ncbi.nlm.nih.gov/28889101/

## 本轮修正

- 将 OSA—SCD 结论从单一队列的支持性叙述调整为“存在队列信号，但总体 Meta 分析不确定”。
- 明确睡眠时长 U 型 Meta 分析的终点是总 CVD/CHD/卒中/全因死亡，不是 SCD/SCA。
- P005、P006 已加入 paper-register；C002/C009 已保留冲突证据和不确定状态。

## 补充：MR 与随机干预证据

- **Chiu et al., 2023 Mendelian randomization**：使用睡眠/昼夜节律 GWAS 与 SCA GWAS（3,939 cases / 25,989 controls），报告遗传预测较长睡眠时长与较低 SCA odds 相关（每小时 OR 0.36，p=0.0006）。这为睡眠时长与 SCA 提供了不同于常规队列的因果推断线索，但工具变量有效性、多效性、样本重叠和极端效应量必须审查；不能把遗传倾向效应解释为临床补觉干预效应。
- **SAVE 随机试验，2016**：2,717 名已有冠状动脉或脑血管病的中重度 OSA 患者，CPAP 平均使用 3.3 小时/晚；3.7 年随访主要复合心血管终点 HR 1.10（0.91–1.32，p=0.34），未显示显著获益。该试验不是 SCD 专项终点，也不是一级预防一般人群，不能用来证明 CPAP 对 SCD 无效。

这些证据进一步明确：研究必须把“遗传因果推断”“观察性 SCD 关联”和“随机试验复合 CVD 终点”分开，不能拼接成一个确定因果结论。

来源：
- Chiu YW et al. *Sleep Health*. 2023;9(5):726–732. PMID 37429813. DOI 10.1016/j.sleh.2023.05.009. https://pubmed.ncbi.nlm.nih.gov/37429813/
- McEvoy RD et al. *N Engl J Med*. 2016;375:919–931. PMID 27571048. DOI 10.1056/NEJMoa1606599. https://pubmed.ncbi.nlm.nih.gov/27571048/

## 第三轮补充：韩国 SCA 表型、睡眠规律性与夜间 SCD

### P009｜韩国 CAPTURES 多中心病例对照（2026）

本轮已阅读 *European Journal of Preventive Cardiology* 期刊全文。

- 研究：Ahn GJ, Cha KC, Hwang SO. DOI 10.1093/eurjpc/zwag462；PMID 42696028。
- 设计：2017–2023 年韩国多中心病例对照，1,466 例院外心脏骤停（presumed cardiac aetiology）和 2,619 名社区对照。
- 方法：七项行为指标做潜在类别分析（LCA），包括吸烟、活动、睡眠时长和四类食物摄入频率；以 DAG 指导调整，缺失数据采用 20 组多重插补，并做分类不确定性和敏感性分析。
- 睡眠定义：6–8 小时视为 adequate；少于 6 或超过 8 小时合并为 inadequate。
- 结果：五类生活方式表型中 C4 OR 8.93（6.75–11.81），C5 OR 15.20（11.19–20.64），参照 C2。C4 同时具有当前吸烟、活动不足、不适宜睡眠时长和各食物组报告摄入频率较低；C5 是各食物组报告摄入频率普遍较高，尤其红肉和鱼。
- 关键限制：该研究的 SCA 结局为 presumed cardiac aetiology 的院外心脏骤停，不等同于经完整死因判定的 SCD。OR 属于复合表型与病例状态的关联，不能归因于睡眠单项，也不是绝对风险。C5 的高 OR 不能被简化成“红肉或鱼导致猝死”；作者将其解释为高报告摄入频率的行为签名，强调残余混杂和回忆偏倚。

### P010｜UK Biobank 睡眠规律性与 MACE（2025）

本轮已阅读 JECH 期刊全文。

- Chaput J-P, Biswas RK, Ahmadi M, et al. DOI 10.1136/jech-2024-222795；PMID 39603689。
- 72,269 名 40–79 岁成人，腕式加速度计连续测量 7 天，平均随访 7.8 年。
- SRI（Sleep Regularity Index）整合相邻日睡眠/觉醒状态一致性，能同时捕捉入睡/起床时间、睡眠时长及睡眠片段化；并非单纯“就寝时间标准差”。
- 不规律组（SRI<71.6）相对规律组（SRI>87.3）的复合 MACE HR 1.26（1.16–1.37）；中度不规律组 HR 1.08（摘要报告 1.01–1.70，需核对最终排版表格）。MACE 包括致死性 CVD、非致死 MI、卒中及心衰，不是 SCD 专项终点。
- 满足年龄对应睡眠时长建议并未消除高度不规律组的 MACE 关联（HR 1.19，1.06–1.35）。
- 优势：客观设备测量、较大前瞻性队列、控制 shift work 等多项协变量、竞争风险处理和首年事件排除。
- 局限：睡眠只测一周；UK Biobank 选择偏差；加速度计可能误分静息清醒与睡眠；SRI 不测午睡；结局是复合 MACE。此研究强化“规律性是独立研究维度”，但不能直接推出 SCD 风险。

### P011｜夜间 SCD 病例特征（2021）

- Ramireddy A, Chugh HS, Reinier K, et al. *Heart Rhythm*. DOI 10.1016/j.hrthm.2020.12.035；PMID 33482388。
- Oregon SUDS 共 4,126 例 SCD，夜间定义 22:00–06:00，918 例（22.3%）发生于夜间。
- 夜间病例相对日间病例：女性 OR 1.3（1.1–1.5）；与嗜睡/呼吸抑制相关药物 OR 1.2（1.1–1.4）；COPD/哮喘 OR 1.4（1.1–1.6）。
- 研究比较的是已发生 SCD 病例中夜间与日间的差异，不是睡眠行为暴露队列；不能解释为晚睡导致 SCD。药物关联可能受适应证和基础疾病混杂。

### G005/G006｜NHLBI 昼夜节律与 SCD 专家研讨会

已登记 Part 1（基础/转化机制）与 Part 2（人群/临床考虑）：
- 细胞自主生物钟存在于心脏等组织，调控代谢、炎症、β-肾上腺素能信号和电生理；
- SCD 风险的昼夜变化可能来自致心律失常触发因素（trigger）与心肌易感底物（substrate）两者节律的共同作用；
- 外部环境时间、行为睡眠/活动/进食时间与内源性生物钟必须区分。
这些报告属于专家研讨会综合，不是固定入睡时点指南，也不直接提供“凌晨几点睡”的个体风险阈值。

## 本轮结论修订

1. 睡眠规律性已有较强前瞻性队列支持其与 MACE 相关，但目前登记的关键队列没有 SCD 专项终点。C010 保持 OPEN / INDIRECT_EVIDENCE。
2. 韩国 CAPTURES 为多因素行为表型与 SCA 的直接研究，但睡眠是七项指标之一，不能从 LCA 类别 OR 拆解睡眠单项作用。C011 只标 PARTIAL_SUPPORT。
3. 夜间 SCD 研究提供呼吸抑制/药物与夜间发生时段的线索，但不是睡眠时间或作息规律性的因果研究。C012 保持 PARTIAL_SUPPORT。
4. NHLBI 报告支持心脏昼夜节律机制的研究价值，但机制合理性不等于已证明作息改变会增加 SCD。C013 标 MECHANISTIC_SUPPORT。

## 来源

- Ahn GJ et al. 2026. https://doi.org/10.1093/eurjpc/zwag462
- Chaput J-P et al. 2025. https://doi.org/10.1136/jech-2024-222795
- Ramireddy A et al. 2021. https://doi.org/10.1016/j.hrthm.2020.12.035
- NHLBI Workshop Part 1. https://pmc.ncbi.nlm.nih.gov/articles/PMC8815462/
- NHLBI Workshop Part 2. https://doi.org/10.1161/CIRCEP.121.010190

## 第四轮补充：SCA 昼夜分布与心脏生物钟机制

### P012｜Oregon SUDS 社区 SCA 时间分布研究（2019）

本轮已读取 PMC 期刊全文。

- Ni YM et al. *Heart Rhythm*. 2019;16(3):411–415. DOI 10.1016/j.hrthm.2018.08.034；PMID 30193852。
- 2002–2014 年美国约 100 万人口社区，2,631 例有 EMS 呼叫时间的 SCA；其中 1,535 例为目击事件，主分析使用目击事件提高发生时间准确性。
- 目击病例中没有传统预期的早晨高峰；00:00–06:00 发生比例为 13.9%，呈夜间低谷。没有周一高峰，周日反而出现低谷。
- 睡眠呼吸暂停亚组没有观察到夜间低谷（circadian differences p=0.39）；但作者明确指出研究不是为评估任何特定因素风险而设计。
- 研究缺少详细睡眠-工作时程、工作时长和周末活动数据；未目击病例的实际发生时间也可能不准确。

解释：SCA 的事件时间分布不是一个固定、普遍适用的“早晨高峰”规律。睡眠呼吸暂停亚组的时间分布差异是线索，不是睡眠呼吸暂停的独立风险比，更不是晚睡致猝死的证明。

### P013｜心脏生物钟与心律失常易感性（Nature Communications, 2021）

本轮已读取 PMC 全文及 PubMed 元数据。

- Hayter EA et al. *Nature Communications*. 2021;12:2472. DOI 10.1038/s41467-021-22788-8；PMID 33931651；PMCID PMC8087694。
- 研究结合人体受控实验与小鼠机制研究，考察中枢昼夜节律、心肌细胞局部时钟和行为/睡眠-觉醒时间对心脏电生理的影响。
- 发现中枢自主神经输入与心肌细胞局部时钟对窦房结、房室结的影响存在分区；行为常规和睡眠-觉醒时间突然改变时，心脏传导系统的节律输入可能解耦，并改变心律失常易感性。
- 这是连接“作息时间变化”与“心脏电生理变化”的高价值机制/转化证据；但不以真实世界 SCD/SCA 临床事件为主要终点，人体实验样本量有限，不能估算晚睡者猝死风险。

### 本轮新增认识

1. “SCA 在一天中的哪个时间发生”与“睡眠行为是否提高 SCA 发生率”是两个不同研究问题。前者是病例时间分布，后者需要有睡眠暴露对照的队列或病例对照设计。
2. 心脏生物钟研究提供了机制桥梁：中枢自主神经时钟与心肌局部时钟并非完全同一调控源，突然改变行为/睡眠时序可能让心脏传导系统出现暂时性解耦。
3. 目前仍缺少将长期客观睡眠时相/规律性测量、昼夜节律相位测量与 SCD/SCA 硬终点同时结合的大型人群研究。

## 来源

- Ni YM et al. 2019. https://pmc.ncbi.nlm.nih.gov/articles/PMC6399053/
- Hayter EA et al. 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC8087694/

## 第五轮补充：2026 AHA 时间点生物变量科学声明

新增 G007：Pollock DM et al. *Arterioscler Thromb Vasc Biol*. 2026;46:e000198. DOI 10.1161/ATV.0000000000000198；PMID 42619612。

本轮已读取 AHA 官方科学声明全文。其核心方法学信息：
- 睡眠、光照、进食和活动时间均可能作为 zeitgeber 影响中央与外周时钟。
- 昼夜节律紊乱与心代谢健康有关，但真实世界不同 zeitgeber 彼此交互，难以从单一行为时间推断内源性相位。
- 目前没有标准化的 circadian disruption/desynchrony 定义，也没有能在人体中直接捕捉器官特异性 circadian time 的通用测量方法。
- 研究需要控制或记录光照、进食、睡眠和活动时间，并透明报告测量时点；不同时点采样可能造成生理测量和实验结果不可比。
- 该文件是心血管/肾脏研究方法学科学声明，不是 SCD 专项指南，也没有给出“几点睡可预防猝死”的阈值。

这项声明改变了本专题的数据设计要求：今后不能只用自报入睡钟点替代昼夜节律相位；需要把 bedtime/wake time、chronotype、社会时差、轮班、光照/进食时点和可获得的客观节律指标分别登记。没有内源性相位测量时，必须明确标注“行为时间代理指标”，不得写成生物钟相位本身。

来源：
- Pollock DM et al. 2026 AHA Scientific Statement. https://doi.org/10.1161/ATV.0000000000000198
- AHA official summary: https://professional.heart.org/en/science-news/time-of-day-as-a-biological-variable-in-cardiovascular-and-kidney-disease-research/top-things-to-know

## 第六轮补充：睡眠规律性系统综述、RAR Meta、职业班次与 QTVI

### P014｜睡眠规律性系统综述（2025）

Kalkanis A et al. *Sleep Medicine Reviews*. 2025;84:102203. DOI 10.1016/j.smrv.2025.102203；PMID 41259946。

- PROSPERO 注册综述；检索 PubMed、Cochrane、PsycINFO、Google Scholar 至 2025-07-01。
- 3,140 条去重记录筛查，147 篇全文审查，59 项原始研究纳入。
- 采用 Newcastle–Ottawa 风险偏倚评价和 SWiM 叙述综合；由于指标和结局异质性大，未做 Meta 分析。
- 摘要报告：睡眠时点不规律与事件性 CVD 有中等确定性方向一致证据；五项低偏倚队列中最不规律组全因死亡风险高 20%–88%，独立于睡眠时长和质量。
- 证据边界：没有 SCD/SCA 专项合并效应，不能把“incident CVD”称为猝死。

### P015｜Rest–activity rhythm 系统综述与 Meta（AHA/JAHA, 2026）

Chang F et al. *J Am Heart Assoc*. 2026;15(19):e048656. DOI 10.1161/JAHA.125.048656；PMID 42757889。

- 纳入 7 项研究、109,365 人；5 项队列、2 项横断面。
- 使用腕式活动记录的非参数 rest–activity rhythm 指标：IS（interdaily stability，日间稳定性）、IV（intradaily variability，日内碎片化）、RA（relative amplitude，昼夜活动振幅）。
- IV 与全因死亡 HR 1.05（1.02–1.09）、CVD 患病 OR 1.73（1.21–2.47）相关；低 RA 与 CVD 死亡 HR 1.50（1.13–1.98）、全因死亡 HR 1.46（1.27–1.68）相关；IS 无显著关联。
- 质量评价中 5 项队列 NOS 均为 9 分；2 项横断面研究 JBI 得分 6/8。每个具体结局的研究数不足 10，无法可靠检验发表偏倚。
- 证据边界：这不是 SCD/SCA Meta 分析；RAR 不能与睡眠规律性 SRI 完全等同，RAR 同时受活动、光照和其他 zeitgeber 影响。

### P016｜韩国 CAPTURES 职业班次与 SCA 病例对照（2024）

Ha SW et al. *J Clin Med*. 2024;13(18):5393. DOI 10.3390/jcm13185393；PMID 39336880。

- 17 家急诊与 9 个公共卫生中心；2017-09 至 2022-12；最终倾向评分匹配后 1,352 例 SCA 与 1,352 名对照。
- 匹配变量仅为年龄、性别、社会经济地位。
- 每月晚班工作日 OR 1.04（1.01–1.06），夜班工作日 OR 1.05（1.01–1.09），每天工作 >10 小时的工作日 OR 1.06（1.03–1.08）。
- SCA 组每月平均晚班 13.77 天 vs 11.19 天；夜班 11.40 天 vs 9.14 天；>10 小时工作日 17.5 天 vs 12.86 天。
- 解释：OR 是每月工作日频次的单位变化关联，不是单次夜班导致风险增加 5%。研究为病例对照，自报职业暴露，健康体检中心对照可能存在健康选择偏倚，未充分控制职业类别、基础疾病和健康工人效应。

### P017｜韩国 Ansung–Ansan 睡眠健康长期队列（2025）

Park SJ et al. *Scientific Reports*. 2025;15:30034. DOI 10.1038/s41598-025-15828-6；PMID 40819005。

- 9,641 名 40–69 岁成人，中位随访 186 个月；1,095 例死亡、811 例 MACE。
- 睡眠时长和规律性均为基线自报。>8 小时与全因死亡 HR 1.27（1.04–1.54）相关；<7 小时且不规律 HR 1.28（1.04–1.58）；>8 小时且规律 HR 1.26（1.01–1.58）。
- 关键阴性结果：睡眠时长与规律性组合对调整后 MACE 均未见显著关联。
- 研究的 CVD 死亡 ICD 编码包含 I46（fatal arrhythmia）和 R96（sudden cardiac arrest），但没有单独报告 SCD/SCA 暴露效应。
- 局限：睡眠自报、没有客观 OSA 测量、未区分工作日/周末规律性；全因死亡关联不能替代 SCD 结论。

### P018｜睡眠时长与 QT variability index（Heart Rhythm, 2026）

Herrera P et al. *Heart Rhythm*. 2026;23(1):e42–e48. DOI 10.1016/j.hrthm.2025.08.029；PMID 40865593。

- Sleep Heart Health Study 1,123 名无睡眠呼吸障碍成人。
- 居家 PSG 单导联 ECG 计算 QTVI；睡眠时长为自报。
- ≤5 h 和 ≥9 h 两组 QTVI 均高于 8 h 组（ΔQTVI 0.18 和 0.15）；最高 QTVI 四分位全因死亡 HR 2.14（1.45–3.17）；≤5 h 睡眠者 QTVI—死亡关联更强（交互 p=0.04）。
- 解释：这是“睡眠时长—心室复极不稳定性”的人体中间表型证据。虽然 QTVI 是已知 SCD 风险预测指标，但本研究的终点是全因死亡而非 SCD，不能把它写成短/长睡眠导致猝死的直接证明。

## 本轮综合修订

1. 睡眠规律性与广义事件性 CVD 的证据已不止单一队列：59 项研究系统综述和 UK Biobank SRI 队列共同支持其重要性；但 SCD 专项证据仍未建立。
2. RAR（IS/IV/RA）提供比单纯睡眠时点更广的活动-休息节律测量维度，但它同时包含活动和环境节律，不应直接等同于睡眠规律性。
3. 韩国 CAPTURES 职业研究提供直接 SCA 病例对照证据，提示夜班/晚班频次及超长工作日值得研究；但它不能证明普通人偶尔晚睡有同样风险。
4. 韩国长期队列显示睡眠规律性/时长与全因死亡的组合关联，但 MACE 组合结果不显著；这条阴性结果必须保留。
5. QTVI 研究把睡眠与心脏电生理中间表型连接起来，但仍缺少直接 SCD 事件终点。

## 来源

- Kalkanis A et al. 2025. https://pubmed.ncbi.nlm.nih.gov/41259946/
- Chang F et al. 2026. https://pubmed.ncbi.nlm.nih.gov/42757889/
- Ha SW et al. 2024. https://pmc.ncbi.nlm.nih.gov/articles/PMC11432743/
- Park SJ et al. 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12357935/
- Herrera P et al. 2026. https://pmc.ncbi.nlm.nih.gov/articles/PMC13653591/

## 第七轮补充：社会时差、夜班 Meta、SCA 时间分布勘误与 OSA Meta 冲突

### P019｜夜班工作与一般 CVD：23 项队列剂量反应 Meta（2025）

Xi J, Ma W, Tao Y, Zhang X, Liu L, Wang H. *Front Public Health*. 2025;13:1668848. DOI 10.3389/fpubh.2025.1668848；PMID 41069800；PMCID PMC12506678。

- 正式系统综述检索 PubMed、Embase、Cochrane、Web of Science、CINAHL、Scopus 至 2025-08-10。
- 纳入 23 项队列研究，双研究者独立提取和质量评价（NOS）。
- 夜班工作与总 CVD 事件 RR 1.13（1.10–1.16）、CVD 死亡 RR 1.27（1.18–1.36）相关。
- 每增加 5 年夜班工作，CVD 事件 RR 1.07（1.04–1.09），CVD 死亡 RR 1.05（1.03–1.06）。
- 终点是一般 CVD，不是 SCD/SCA 专项；不可将剂量反应外推成猝死剂量反应。后续需核查队列重叠和轮班定义异质性。

### P020｜社会时差与 incident CVD（2026）

Kumar N, Krishnamurthy S. *J Intern Med*. 2026;300(3):360–378. DOI 10.1111/joim.70133；PMID 42387174；PMCID PMC13429008。

本轮已读取 PubMed/PMC 全文。

- UK Biobank 51,562 人，腕式加速度计构建 weekday/weekend 24 小时睡眠概率曲线，以 circular centroid 计算睡眠中点；social jetlag 定义为工作日与周末睡眠中点绝对差。
- 3,853 例复合 CVD 事件；每增加 1 SD social jetlag，HR 1.052（1.020–1.086）；≥2 h vs <1 h，HR 1.305（1.109–1.536）。
- 终点包含 MI、IHD、心衰、卒中和 AF，不含 SCD 专项效应。
- 优势：客观加速度计、圆周统计处理中点跨午夜问题、调整睡眠时长/chronotype/insomnia/snoring/shift work 等，并做 raw accelerometer GGIR 子样本验证。
- 局限：weekday/weekend 只是社会时程代理，并非每个人真实工作日/休息日；没有直接测量内源性褪黑素相位；加速度计测的是行为睡眠时间而非心脏局部时钟；研究为观察性，不能确立因果。

### P021｜中国社区 SCA 昼夜时间分布及 2026 勘误

Yao PC et al. *Open Heart*. 2024;11:e002904. DOI 10.1136/openhrt-2024-002904；PMID 39414308；PMCID PMC11487843。

- 2018–2022 年远程 ECG 诊断系统；筛查 5,394,504 条 ECG，最终纳入 10,210 例 SCA（8,736 non-shockable；1,474 shockable）。
- 08:00–11:59 为 SCA 发生高峰（30.1%），00:00–03:59 为低谷（7.5%）。
- 2026-12-10 已发表正式勘误（PMID 43166927；DOI 10.1136/openhrt-2024-002904corr1）：原文中女性 16:00–19:59 时段的轻微较高发生率描述方向有误，应为轻微较低；勘误明确指出主要发现不变，男女均在 08:00–11:59 达峰，夜间低谷。
- 该研究为远程 ECG 事件时间分布观察，且横断面/监测系统数据并非人群睡眠暴露队列；不回答“晚睡是否提高 SCA 风险”。登记时必须同时链接原文和勘误，以勘误后的描述为准。

### P022｜OSA 与 sudden death 的 2021 Meta 与 2025 SCD 专项 Meta：不可简单合并

- 2021 *BMJ Open Respiratory Research* Meta（PMID 34108135）：22 项观察性研究、42,099 人；报告 OSA 与 all-cause sudden death RR 1.74（1.44–2.10，I²=72%），与 cardiovascular mortality RR 1.94（1.39–2.70，I²=32%）相关。
- 2025 *BMC Cardiovascular Disorders* Meta（PMID 41120867）：12 项观察性研究、527,069 人；严格 SCD 终点总体 OR 1.41（0.91–2.16，p=0.12，I²=79.3%），调整后估计也不显著且异质性很高。
- 重要方法学解释：两篇 Meta 的“sudden death / cardiac mortality / SCD”终点定义、纳入研究、时间窗口和调整后效应不必然相同；2021 研究的 all-cause sudden death 不能直接等同于 adjudicated SCD。不能简单把两篇结果说成互相否定，必须逐项追溯纳入研究和事件定义。

## 本轮结论更新

1. 长期夜班与一般 CVD 有较强的队列 Meta 证据及累积年限剂量反应；但 SCD 专项证据仍不足。
2. 社会时差即使在调整睡眠时长后仍与一般 CVD 相关，提示“睡多久”和“睡眠时间与社会节律错位多少”是不同变量；但该研究没有 SCD 终点。
3. 中国 10,210 例 SCA 时间分布研究的勘误已核查：只更正女性一个时段的方向描述，整体早晨高峰/夜间低谷模式未改变。
4. OSA 的 2021 与 2025 Meta 存在终点口径差异，需建立逐篇纳入研究映射后才能解释证据冲突。

## 来源

- Xi J et al. 2025. https://doi.org/10.3389/fpubh.2025.1668848
- Kumar N, Krishnamurthy S. 2026. https://doi.org/10.1111/joim.70133
- Yao PC et al. 2024. https://doi.org/10.1136/openhrt-2024-002904
- Yao PC et al. Correction 2026. https://doi.org/10.1136/openhrt-2024-002904corr1
- OSA sudden death Meta 2021. https://pubmed.ncbi.nlm.nih.gov/34108135/
- OSA SCD Meta 2025. https://pubmed.ncbi.nlm.nih.gov/41120867/

## 第八轮：OSA 两篇 Meta 的全文与补充材料逐篇对账

本轮直接核对了 Heilbrunn 2021 全文和补充材料，以及 Zou 2025 全文 PDF、Table 1、Table 2、主森林图与亚组森林图。

### 一、不是简单的相互矛盾

**Heilbrunn 2021**：
- 主要终点写作 all-cause sudden death，次要终点为 cardiovascular mortality。
- 纳入 22 项观察性研究、42,099 人。
- sudden death RR 1.74（1.44–2.10），I²=72%；CVD mortality RR 1.94（1.39–2.70）。
- Egger p<0.0001；trim-and-fill 后 sudden death RR 1.23（1.02–1.50）。
- 作者承认把调整后和未调整 RR 合并，且存在残余混杂。
- 其补充表纳入透析、移植、心衰、肾病等不同人群；部分研究的死亡结局只是“reported underlying cause of mortality”，不全是经统一判定的严格 SCD。

**Zou 2025**：
- 主要目标为 SCD，全文筛选时报告排除 13 篇 SCD 未清楚定义或未归因于心源性死亡的文章。
- 主森林图 12 项研究，OR 1.41（0.91–2.16），p=0.12，I²=79.34%。
- 调整后分析只有 3 项研究，aOR 0.90（0.17–1.98），I²=95.95%。
- 2025 Table 1 列出 14 项研究，但主森林图只纳入 12 项；Noheria 2013 和 Sweed 2019 只出现在 Table 1。摘要称“12 studies”但总样本 527,069 与 Table 1 的 14 项总样本口径对应，记录为论文内部数量报告不一致。
- 2025 Meta 的 12 项主森林图中 Gami 2013 的 OR 为 0.63（0.44–0.90），权重 12.91%；排除该研究后总体结果达到边缘显著（p=0.042）。该研究对总体估计有明显影响。
- CPAP 亚组只有 2 项研究，OR 1.55（0.07–32.47）；治疗与未治疗亚组差异检验 p=0.90，不能称 CPAP 已证明降低 SCD。

### 二、可确认的原始研究重叠

通过两篇 Meta 的补充表和 Table 1 对照，可确认至少 6 项重叠：
- Gami 2005
- Gami 2013
- Kerns 2018
- Korostovtseva 2011
- Wang 2007
- Martínez-García 2012

Heilbrunn 2021 另外 16 项未出现在 Zou 2025 的 14 项 Table 1 中；Zou 2025 新增研究包括 Jung 2023、Pandat 2020、Pham 2024、Sridharan 2022、Arora 2024、Mooe 2001，另有 Noheria 2013、Sweed 2019 仅列在 Table 1 而未进入主森林图。

该交叉清单按作者/年份匹配，队列层面的完全独立性仍需逐篇核对，尤其大型行政数据库和社区队列可能存在同一来源人群重复报告。

### 三、方法学结论

1. Heilbrunn 2021 的 RR 1.74 不应表述成“OSA 使严格 SCD 风险增加 74%”；它的主终点是 all-cause sudden death，且有明显小研究/发表偏倚。
2. Zou 2025 的 OR 1.41 不能作为 OSA 与 SCD 无关联的证明；置信区间宽、异质性高、调整后仅 3 项研究。
3. 两篇 Meta 的差异主要可由结局定义、纳入标准和研究集合差异解释，现阶段不应称为直接矛盾。
4. 未治疗 OSA 亚组显著、CPAP 亚组不显著，不等于治疗效应显著；正式的亚组差异检验 p=0.90。
5. 需要回到原始研究核对事件数、OSA 诊断、SCD 事件判定、混杂控制和队列重叠，才可能做真正的同口径重分析。

### 四、来源

- Heilbrunn 2021 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8191609/
- Heilbrunn 2021 supplement: https://bmjopenrespres.bmj.com/content/bmjresp/suppl/2021/06/09/8.1.e000656.DC1/bmjresp-2020-000656supp001_data_supplement.pdf
- Zou 2025 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12542175/
- Zou 2025 PDF: https://bmccardiovascdisord.biomedcentral.com/counter/pdf/10.1186/s12872-025-05193-7

## 第九轮：回到两项关键原始研究

### P023｜Gami 2005：夜间 SCD 时间分布

已核对 NEJM/PubMed 原始摘要和元数据。

- 112 名接受过 PSG、随后发生心源性猝死的明尼苏达居民，研究时段为 1987–2003。
- 00:00–06:00 发生比例：OSA 病例 46%，非 OSA 病例 21%，一般人群 16%，随机期望 25%。
- OSA 患者夜间心源性猝死相对风险 2.57（95% CI 1.87–3.52）。
- 研究对象全部是已经发生心源性猝死的病例；因此是事件时间分布分析，不是 OSA 与非 OSA 人群的前瞻性绝对风险比较。
- 同时被 Heilbrunn 2021 和 Zou 2025 纳入，是两篇 Meta 可确认重叠的原始研究之一。

### P024｜Kerns 2018：新入组血液透析患者 SCD 队列

已核对 PMC 全文与 PubMed 元数据。

- 558 名新入组血液透析患者，OSA 66 人（12%）；平均随访 23.2 个月，1,080 人年。
- 随访期间 104 例死亡，其中 30 例心血管死亡、16 例 SCD。
- OSA 与 SCD：未调整 HR 3.27（1.14–9.42）；调整年龄、性别、族裔 HR 3.28（1.12–9.57）；加入 Charlson 共病指数 HR 3.00（1.01–8.86）。
- BMI 调整模型 HR 12.12（2.70–54.40），明显高于其他模型；说明稀少事件下估计对模型设定敏感。
- OSA 通过病历记录识别，非统一 PSG；OSA 组肥胖、糖尿病、冠心病和 LV mass 更高。
- 结论只能用于新入组透析人群的观察性线索，不得外推一般人群。
- 同时被 Heilbrunn 2021 和 Zou 2025 纳入。

### 对 Meta 解释的影响

两项原始研究进一步显示，OSA—SCD 文献同时混合了病例时间分布研究（Gami 2005）和特殊高危人群队列（Kerns 2018）。即便两篇 Meta 都纳入这些研究，也不代表其目标人群、事件估计或因果解释完全同质。


## 第十轮：核查 Zou 2025 CPAP 亚组图表，并补充 Jung 2023 CAD 交互研究

### 一、CPAP 亚组的正文与 Fig.4 存在内部报告不一致

本轮直接核对 Springer 正式全文和 Fig.4 森林图数据：

- 正文叙述：CPAP-treated pooled OR 1.55（95% CI 0.07–32.47，p=0.23）。
- Fig.4 表格：CPAP-treated pooled OR 3.87（0.42–35.81）；其中两项单独研究为 Korostovtseva 11.09（0.42–290.62）和 Martínez-García 1.55（0.07–32.47）。
- 正文叙述：untreated pooled OR 3.87（1.09–13.81，p=0.04）。
- Fig.4 表格：untreated pooled OR 3.31（1.09–10.08）；三项单独研究为 Korostovtseva 5.28、Wang 3.38、Martínez-García 1.66。
- 亚组差异检验 p=0.90。

因此，正文似乎把某个单项研究的 OR 与亚组 pooled 估计混写，或者正文/图表存在未解释的版本差异。当前没有原始数据或作者更正可用，不能自行决定哪个值正确。正式引用应将正文和图表并列记录为 REPORTING_DISCREPANCY。无论采用哪组数字，CPAP 只有两项研究且置信区间极宽，亚组差异不显著，不能得出治疗因果保护结论。

### 二、14 项纳入与 12 项 Fig.2 研究的解释也需要保守

论文 PRISMA 与正文称 14 项纳入研究，Table 1 列 14 项；Fig.2 主森林图只有 12 行，Noheria 2013 和 Sweed 2019 未进入该图。论文没有明确解释两项为何未进入主合并，不能直接把它们定义为“只做定性、不做定量”。目前保留为研究数量/主森林图口径未解释差异。

### 三、P025｜Jung 2023：韩国 CAPTURES-II OSA 与 CAD 交互作用

Jung E et al. *Yonsei Med J*. 2023;64(1):48–53. DOI 10.3349/ymj.2022.0417；PMID 36579379；PMCID PMC9826959。

- 韩国多中心前瞻性病例对照研究，SCA 病例与社区对照 1:1 匹配年龄、性别和居住地。
- 既往睡眠呼吸暂停与 SCA AOR 1.54（1.16–2.03）；CAD AOR 3.94（2.50–6.18）。
- 无 CAD 亚组中睡眠呼吸暂停 AOR 1.62（1.21–2.17）；有 CAD 亚组 AOR 0.56（0.20–1.53），不显著。
- 这项研究的价值在于提示 OSA 与 SCA 的关联可能受基础 CAD 状态影响；但不能将 CAD 亚组不显著解释为保护作用。SA 是既往病史，不是所有受试者统一 PSG；需进一步审查交互项、分层样本数和残余混杂。
- 该研究进入 Zou 2025 的 SCD Meta，说明其 SCA/ presumed cardiac etiology 结局在综述中被归入 SCD；这也提示终点分类和定义应逐篇核查。

来源：
- https://pubmed.ncbi.nlm.nih.gov/36579379/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9826959/
