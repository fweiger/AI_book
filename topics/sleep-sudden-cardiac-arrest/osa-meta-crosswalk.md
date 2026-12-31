# TOPIC-022｜OSA 与猝死两篇 Meta 的逐篇对账

> 状态：PARTIAL_CROSSWALK_COMPLETED  
> 日期：2026-12-31  
> 范围：Heilbrunn et al. 2021 与 Zou et al. 2025。本文只对公开论文及补充材料中明确列出的研究进行交叉核对，不替代重新提取所有原始研究的效应量。

## 1. 先把两篇 Meta 的研究问题分开

| 维度 | Heilbrunn 2021 | Zou 2025 |
|---|---|---|
| 主标题所称结局 | sudden death | sudden cardiac death (SCD) |
| 实际主要终点 | **all-cause sudden death** | **SCD / presumed or confirmed cardiac sudden death** |
| 次要终点 | cardiovascular mortality | 无同等定义的 CVD mortality 主合并 |
| 检索数据库 | MEDLINE | PubMed、Scopus、Web of Science、Google Scholar（前 200 条） |
| 检索截止 | 2020-01-01 | 2025-01-17 |
| 初始检索量 | 4,613 条 | 2,592 条 |
| 去重后 | 文中报告按流程筛选；补充材料记录 22 项纳入 | 2,157 条 |
| 纳入/汇总数量 | 22 项观察性研究，42,099 人 | 正文表 1 列出 14 项；森林图实际纳入 12 项；摘要写“12 studies”但总样本数 527,069 与表 1 的 14 项总样本口径对应 |
| 主合并效应 | all-cause sudden death RR 1.74（1.44–2.10），I²=72% | SCD OR 1.41（0.91–2.16），p=0.12，I²=79.34% |
| 发表偏倚 | Egger p<0.0001；trim-and-fill 后 RR 1.23（1.02–1.50） | funnel 轻度不对称；Egger p=0.192；Galbraith plot 提示异质性/潜在离群点 |
| 方案注册 | PROSPERO CRD42020164941 | 未在 PROSPERO 注册，作者称存在相关注册方案 |
| 主要限制 | 结局口径较宽；合并调整与未调整估计；明显小研究/发表偏倚 | 原始研究质量普遍有限；SCD 定义不统一；异质性高；调整后仅 3 项研究 |

**第一结论：两篇 Meta 不是同一个临床终点的直接重复。** Heilbrunn 的主要终点是 all-cause sudden death，且另行合并 cardiovascular mortality；Zou 的目标是严格一些的 cardiac sudden death。不能将 RR 1.74 与 OR 1.41 当作同一估计量直接比较，也不能简单称为两篇论文结论冲突。

## 2. 2025 Meta 的“12 vs 14”数量口径

逐项核对 Zou 2025 正文：

- 摘要：12 studies，527,069 participants。
- 正文筛选流程：14 studies met inclusion criteria。
- Table 1：列出 14 个研究条目。
- Figure 2 主森林图：列出 12 个研究条目。
- 其中 Noheria (2013) 与 Sweed (2019) 出现在 Table 1，但未出现在 Figure 2 主合并森林图。
- 14 项 Table 1 样本数合计与摘要所报 527,069 大致对应；Figure 2 的 12 项才是实际主合并的效应估计集合。

因此目前最稳妥的解释是：**14 项进入研究特征/定性登记，12 项进入主定量森林图；摘要把 12 项研究与 14 项登记样本量合写，造成表述不一致。** 在未取得作者数据表或更正前，保留为论文内部报告不一致，不自行替作者修正。

## 3. 两篇 Meta 的原始研究交叉清单

### 3.1 Heilbrunn 2021 补充材料列出的 22 项

Kerns 2018；Gami 2013；Szentkiralyi 2011；Shah 2009；Sahlin 2008；Yaggi 2005；Gami 2005；Tiwari 2019；Butler 2019；Fan 2019；Shantha 2018；Lee 2013；Yeboah 2011；Anandam 2013；Marshall 2008；Choi 2017；Korostovtseva 2011；Wang 2007；Young 2008；Martínez-García 2012；Murajo-Murro 2013；Uchôa 2015。

### 3.2 Zou 2025 Table 1 的 14 项

Gami 2005；Jung 2023；Noheria 2013；Pandat 2020；Pham 2024；Sridharan 2022；Sweed 2019；Arora 2024；Gami 2013；Kerns 2018；Korostovtseva 2011；Wang 2007；Mooe 2001；Martínez-García 2012。

### 3.3 可直接确认的重叠

| 原始研究 | Heilbrunn 2021 | Zou 2025 | 说明 |
|---|---|---|---|
| Gami 2005 | 是 | 是 | 夜间事件/死亡时间模式及小样本 SCD 事件 |
| Gami 2013 | 是 | 是 | 10,701 人睡眠监测队列；是 2025 Meta 的高影响研究 |
| Kerns 2018 | 是 | 是 | 透析人群队列；SCD 操作性定义与一般人群不同 |
| Korostovtseva 2011 | 是 | 是 | 小样本队列，事件数少，效应估计不稳定 |
| Wang 2007 | 是 | 是 | 小样本队列，AHI>15 |
| Martínez-García 2012 | 是 | 是 | OSA 高风险队列；2025 Meta 表中非 OSA 比较组为 0，需核对其 2×2 数据处理 |

目前可确认 **6 项重叠研究**。其余研究在两篇综述中的纳入差异，需要结合原始论文和两篇综述的排除理由进一步核对，不能只根据标题相似认定为同一队列。

## 4. 关键方法学差异

### 4.1 结局口径是最大差异

Heilbrunn 2021 的主要终点写为 all-cause sudden death；其纳入研究横跨透析、肾移植、心衰、一般社区等多类人群，补充材料中部分研究的死亡结局为研究人群的“underlying cause of reported mortality”，不全是严格 adjudicated SCD。

Zou 2025 在全文中明确将 SCD 作为目标结局，并在全文筛选阶段排除 13 篇“未清楚定义 SCD 或未归因于心源性死亡”的文章。其 Table 1 仍保留少数 SCD 定义较宽、探索性或只报告底层死亡原因的研究，显示严格程度并非完全一致。

### 4.2 2021 Meta 的偏倚信号

Heilbrunn 2021：
- 22 项研究的 sudden-death RR 点估计范围 0.80–9.20。
- I²=72%。
- Egger 检验 p<0.0001。
- Trim-and-fill 后 RR 降至 1.23（1.02–1.50）。
- 作者承认混合调整后与未调整 RR，且残余混杂可能存在。
- 年龄和发表年份可解释部分异质性。

因此 RR 1.74 不宜被当成精确、稳健的“OSA 使猝死风险增加 74%”的因果结论。

### 4.3 2025 Meta 的结果受个别研究影响

Zou 2025：
- 主分析 OR 1.41（0.91–2.16），不显著，I²=79.34%。
- 12 项森林图中 Gami 2013 的 OR 为 0.63（0.44–0.90），权重 12.91%，方向与多数其他研究不同。
- 排除 Gami 2013 后，作者报告合并结果达到边缘统计显著（p=0.042）。
- 调整后 Meta 仅 3 项研究，aOR 0.90（0.17–1.98），I²=95.95%。
- CPAP 治疗亚组只有 2 项研究；正文报告 OR 1.55（0.07–32.47），但 Fig.4 表格报告 pooled OR 3.87（0.42–35.81）；未治疗组正文 OR 3.87（1.09–13.81），Fig.4 表格 pooled OR 3.31（1.09–10.08）。治疗状态亚组差异检验 p=0.90。正文与图表的 pooled 数字存在内部不一致，需并列记录。

所以不能说“CPAP 已被证明预防 SCD”。未治疗亚组的显著结果也不能单独确立治疗因果效果。

### 4.4 小样本与零事件问题

2025 主森林图包含多项小样本研究和极少事件研究，例如 Korostovtseva、Wang、Martínez-García；部分研究出现零事件或比较组为零。连续性校正、事件定义、稀疏数据方法会显著影响 OR。

Martínez-García 在 Table 1 中非 OSA 对照组为 0，但 Figure 2 仍出现可计算 OR，需要回到原始论文与补充数据核对其比较组及连续性校正，不能仅凭表格推断数据处理正确或错误。

## 5. 当前综合判断

| 命题 | 当前结论 |
|---|---|
| OSA 与广义 all-cause sudden death 有关联 | 2021 Meta 显示关联，但异质性和发表偏倚明显，结局不等同于严格 SCD |
| OSA 与严格 SCD 有确定总体关联 | 2025 Meta 未建立；主分析不显著、异质性高 |
| 未治疗 OSA 增加 SCD 风险 | 有探索性亚组信号，但样本有限、区间宽，不能作因果结论 |
| CPAP 能降低 SCD | 证据不足；现有 CPAP 亚组估计极不精确 |
| 两篇 Meta 相互矛盾 | 不成立；主要终点和纳入标准不同，且存在部分原始研究重叠 |
| OSA 可能通过低氧、自主神经及心律失常机制影响 SCD | 有生物学合理性及部分临床观察支持，但机制不能替代临床硬终点证据 |

## 6. 下一步原始研究对账

优先逐篇回到以下原始研究：

1. Gami 2005：OSA 患者死亡时间昼夜分布；核实其在两篇 Meta 中被归类为 sudden death 的具体终点。
2. Gami 2013：10,701 人睡眠监测队列；核实 2025 Meta 的反向 OR、OSA 组/对照组定义与事件数。
3. Kerns 2018：透析人群 SCD；核实“24 小时/透析期间稳定”定义和 OSA 识别方式。
4. Korostovtseva 2011、Wang 2007、Martínez-García 2012：核实小样本、零事件、死亡编码及比较组。
5. Jung 2023、Pandat 2020、Pham 2024、Sridharan 2022、Arora 2024：核实 2025 Meta 新增研究的病例定义、OSA 测量与独立性。

逐篇提取统一字段：队列来源、样本量、OSA 定义、SCD/SCA 定义、事件数、随访、调整变量、效应量、置信区间、偏倚风险、是否与其他队列重叠。

## 7. 原始来源

- Heilbrunn 2021 全文：https://pmc.ncbi.nlm.nih.gov/articles/PMC8191609/
- Heilbrunn 2021 补充材料：https://bmjopenrespres.bmj.com/content/bmjresp/suppl/2021/06/09/8.1.e000656.DC1/bmjresp-2020-000656supp001_data_supplement.pdf
- Zou 2025 全文：https://pmc.ncbi.nlm.nih.gov/articles/PMC12542175/
- Zou 2025 PDF：https://bmccardiovascdisord.biomedcentral.com/counter/pdf/10.1186/s12872-025-05193-7

## 8. 两项高价值重叠原始研究的单独解读

### Gami 2005｜夜间事件分布，不是发病率队列

- 112 名有 PSG 记录且之后发生心源性猝死的明尼苏达居民。
- OSA 病例中 46% 的心源性猝死发生在 00:00–06:00；无 OSA 病例为 21%，一般人群为 16%。
- OSA 患者夜间心源性猝死相对风险 2.57（1.87–3.52）。
- 这是“已发生心源性猝死病例的时间分布”分析，不能将 46% 解释为 OSA 人群的绝对猝死发生率，也不能证明晚睡或睡眠时间变化造成猝死。
- 该研究同时被 Heilbrunn 2021 和 Zou 2025 纳入。

### Kerns 2018｜血液透析人群的直接 SCD 队列

- 558 名新入组血液透析患者，OSA 66 人；平均随访 23.2 个月，1,080 人年，16 例 SCD。
- 调整年龄、性别和族裔后 OSA 与 SCD HR 3.28（1.12–9.57）；加入 Charlson 共病指数 HR 3.00（1.01–8.86）。
- 但 SCD 事件总数仅 16 例；OSA 组肥胖、糖尿病、冠心病和心室质量负荷更高。OSA 是通过病历记录识别，不是所有患者统一 PSG 诊断。
- BMI 调整模型 HR 12.12（2.70–54.40），比其他模型大幅增加，提示估计对协变量模型敏感，不能挑选最大的 HR 作为结论。
- 该结果只适用于 ESRD/新入组透析人群，不能直接外推普通人群。

这两项原始研究说明：OSA—SCD 文献中既有“病例发生时间”研究，也有特殊高危临床队列。若把它们与一般人群队列混在一个总体效应中，临床可解释性会下降。


## 9. 重要更正：2025 Meta 的 CPAP 亚组正文与 Fig.4 不一致

此前摘要只转录了正文叙述的数字，没有并列核对 Fig.4 森林图表格。进一步核对 Springer 正式全文与 PMC PDF 后，发现论文内部存在实质性报告不一致：

| 项目 | 正文叙述 | Fig.4 表格 |
|---|---:|---:|
| CPAP-treated pooled OR | 1.55（0.07–32.47），p=0.23 | 3.87（0.42–35.81）；图表中两项研究分别为 Korostovtseva 11.09（0.42–290.62）与 Martínez-García 1.55（0.07–32.47） |
| Untreated pooled OR | 3.87（1.09–13.81），p=0.04 | 3.31（1.09–10.08）；图表三项研究分别为 Korostovtseva 5.28、Wang 3.38、Martínez-García 1.66 |
| 亚组差异 | Qb=0.02，p=0.90 | Fig.4 表格同样为 Qb=0.02，p=0.90 |

因此，1.55（0.07–32.47）实际也是 Fig.4 中 Martínez-García 的单项估计；正文把它写成 CPAP 合并估计，而 Fig.4 表格给出另一个 pooled OR。未治疗组的正文合并估计也与 Fig.4 表格不同。

**处理原则：**
- 不自行猜测哪一组 pooled OR 是作者的真实计算结果。
- 正文与 Fig.4 分别登记为不同报告值，并标记 REPORTING_DISCREPANCY。
- CPAP 亚组只有两项研究，置信区间极宽；即使采用任一报告值，也不能推断 CPAP 有因果保护作用。
- 亚组差异检验 p=0.90，不能认为治疗与未治疗亚组效应存在统计学差异。
- 正式引用该 Meta 的治疗亚组时，应注明原文内部数字不一致，并等待作者更正或原始数据复算。

## 10. 14 项纳入研究与 12 项主森林图的口径

进一步核对正式全文：
- PRISMA 流程与正文称 14 项研究纳入综述，并称纳入 qualitative and quantitative synthesis。
- Table 1 列 14 项研究。
- Fig.2 主森林图实际列出 12 项研究。
- Noheria 2013 与 Sweed 2019 在 Table 1，但不在 Fig.2 主森林图。
- 论文没有明确解释这两项为何未进入 Fig.2 主合并。

所以不能把此前“14 项定性、12 项定量”的推断当作论文明确说明。当前应登记为**研究纳入数量与主森林图研究数存在未解释差异**。

## 11. 新增 Jung 2023：OSA 与 CAD 的交互作用

Jung E, Ryu HH, Ro YS, Cha KC, Shin SD, Hwang SO. Interactions between Sleep Apnea and Coronary Artery Disease on the Incidence of Sudden Cardiac Arrest: A Multi-Center Case-Control Study. *Yonsei Med J*. 2023;64(1):48–53. DOI: 10.3349/ymj.2022.0417. PMID: 36579379. PMCID: PMC9826959.

- 韩国 CAPTURES-II 前瞻性多中心病例对照研究；SCA 病例与社区对照 1:1 匹配年龄、性别和居住地。
- 睡眠呼吸暂停总体与 SCA：AOR 1.54（1.16–2.03）。
- CAD 与 SCA：AOR 3.94（2.50–6.18）。
- 无 CAD 人群中睡眠呼吸暂停 AOR 1.62（1.21–2.17）。
- 有 CAD 人群中 AOR 0.56（0.20–1.53），不显著。
- 这是交互/分层分析的观察性病例对照结果。不能将 CAD 亚组不显著解释为 CAD 对 OSA 有保护作用；需核查交互项、OSA 定义（既往病史而非统一 PSG）、病例对照抽样和残余混杂。
- 该研究是 SCA（可复苏或未复苏的心脏骤停相关病例）证据，不应与仅死亡的 SCD 终点混为一谈。

来源：
- PubMed: https://pubmed.ncbi.nlm.nih.gov/36579379/
- PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC9826959/
- DOI: https://doi.org/10.3349/ymj.2022.0417
