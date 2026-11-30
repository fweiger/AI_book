# WP8｜五国海权—财政—产业转化反例 V0.8
2026-11-30｜#76 / Draft PR #77｜AC02/05/06/07 PARTIAL。复用#30真实已存资料，原任务只读；PR #77当前基线f291790cdd0211bd8fff06260349e5e8f2301d74独立review及评论均0，不冒称独立审查。
## 1. 实际新计算：同源两种财政能力指标的相对比较
复用#30 [Costa2024 Table2](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/fiscal_costa2024_table2_baskets.csv) blob ecb84ff0f19ce634817f5b68e058753916c053a9（[出版表](https://academic.oup.com/view-large/493054754)本轮核公开表L25–32），[Table3](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/fiscal_costa2024_table3_gdp.csv) blob fc327c2f4265f76fd6dbed4927dcff193bbd3447（[出版表](https://academic.oup.com/view-large/493054757)）。1500–1849七个50年窗，按同表同窗英格兰为分母复算每个比较国的比值和原百分点差；葡萄牙含/不含帝国分别保留，荷兰Table3未覆盖不造值。新[63行长表](wp8-five-country-fiscal-relative-anchors-20261130.csv) commit 655aaa40bc19a26b24a13ba1c9835a76a1e20640，blob a8c06187ea5286c03126e7712da5de9e08c4b310，63唯一、60完整、3缺失；无插值。两表是历史重建50年分段指标（Table2中位数），非独立观测/年度面板，不能把葡萄牙两口径当两个国家，不做显著性。1750后是结果期，不能用于预测1760年代发明。
|时段/国家|人均财政/年生活篮子%（英为基准）|中央财政/GDP%（英为基准）|识别边界|
|---|---|---|---|
|1600–49 荷兰|17.8 vs 3.3（5.394倍）|未报告|贸易金融与机械化先发非充分|
|1600–49 西班牙|6.8 vs 3.3（2.061倍）|5.1 vs 1.5（3.400倍）|殖民白银/财政能力非工业充分|
|1700–49 荷兰|38.4 vs 16.9（2.272倍）|未报告|最强前期反例，非财政完全无关|
|1700–49 葡萄牙含帝国|10.7 vs 16.9（0.633倍）|5.2 vs 5.7（0.912倍）|不同资源配置|
|1750–99 法国|9.5 vs 20.0（0.475倍）|7.0 vs 6.6（1.061倍）|财政强弱排序随分母反转；包含工业化发生后|
葡萄牙1700–49 GDP比重含帝国5.2、不含4.1，差1.1个百分点；不是海外净利润。1750–99含4.7、不含3.6，仍差1.1；绝不能将差值全部当可投工业资本。荷兰1750–99生活篮子40.3 vs 20.0（2.015倍），但事后期。由两种指标可确认“英国在所有财政指标与时期均领先”不成立，不能识别财政促进工业的独立弹性。
## 2. 分国机制及结果边界（不是统一回归）
引用#30 [M4综合](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/TOPIC010_M4_STAGE_SYNTHESIS_AND_REVIEW_HANDOFF_20261114.md) blob ccb43f7f9f6bfe4f3d098f8f51fc81ad86499ef7、[四国五轨](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/TOPIC010_FOUR_EMPIRES_COLONIAL_PATHS_AE_STAGE_CAPSTONE_20261114.md)、[35格矩阵](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/five_country_H1_H7_industrialization_competing_hypotheses_matrix_m3.csv) blob 9282da3af0cbb3ffe5097a3b413846dc8ca12506（35行五国七假说，均非独立复现的同估计量）。#30 H1–H7是产业假说，不与#76 H01–H07混号。
|国家|前置禀赋及转化条件|观察/研究证据|对#76假说|
|---|---|---|---|
|英国|岛国防御与海运；财政税基；部分煤区低能源成本；市场和机械工匠|#76 S07 54.009%间接税增量；#30工业产出四期增速0.58/1.04/2.01/2.97%/年（实际产出非生产率）|H04贸易税基部分成立，后续产业中介不能自动成立|
|荷兰|非岛国，海运与金融发达，风力机械锯木，泥炭便宜|#30[英荷比较](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/TOPIC010_UK_NLD_TECH_ADOPTION_WAGES_ENERGY_1600_1765_20261114.md)：Allen2011 Fig5伦敦煤5.1–5.3、阿姆斯特丹泥炭4.8–5.0、纽卡斯尔煤0.6–0.8克银/百万BTU，图读区间不是国家均值或可直接替换的能源服务；VOC公司账非财政|海权、机械技术、金融和一般廉价燃料均非先发充分条件；地理是否必要未知|
|葡萄牙|海洋贸易、黄金和公财政；可贸易产业相对价格冲击|Costa/Palma/Reis2015 [摘要](https://doi.org/10.1093/ereh/heu019)估计跨洲贸易正贡献；Kedrosky/Palma2025 [正式全文相关段落](https://doi.org/10.1017/S0022050725100764)报告18世纪实际汇率约升30%、1800人均GDP较无巴西黄金反事实低约40%；其反事实未复跑，非实际跌幅|H04转化条件/负路径，H05早期亦有负反馈；两论文估计对象不同，不能相加|
|西班牙|白银流入、财政征调、王朝与多战线防务|#32报告1780–89新西班牙汇卡斯蒂利亚年均1.655605m名义银比索、其他殖民地situados 6.170565m（占两类78.85%）；资源并非全进入本土国库；1808入侵与殖民政治|H05军事与治理成本候选、非已识别殖民净ROI；H07王朝与当地能动性|
|法国|大陆地理、科学和工匠、海军及种植园贸易|Juhász2018 [AER摘要](https://doi.org/10.1257/aer.20151730)在1803–15法国帝国地区封锁差异研究发现保护程度提高与机械棉纺采用增加相联系（作者准实验）；#30英法机器投资复算|战争可能改变后发进入窗口；非英国先发的反事实，岛国不是所有后发工业化必要条件|
## 3. 企业层桥：为什么财富不一定转化为机器投资
#30 [Crafts 12格IRR表](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/jenny_crafts_2010_4x3_irr_published_vs_replication_m3c.csv) blob 75478432cac3a2b98457de826932eae0145687ff；源[2011正式论文入口](https://doi.org/10.1017/S1361491610000201)，本轮读表格存档与发表页摘要，不冒称独立原表复现。固定250天×0.4劳动、产量倍率3、寿命10年、维护10%机器价：工资6.25便士/天、机器840便士IRR38.025%；工资相同机器1450则13.415%；工资4.66机器1450则2.499%；工资4.66机器840则23.791%。同一工资下机器价变动大幅改变IRR；在假设15%门槛时，低工资低机器价可通过、高工资高机器价不通过。条件模拟非真实企业利润、非统一历史利率。市场需求影响利用率和可售产量；技术技能影响机器价格、可靠性和维护；能源服务价格影响运行成本，不能按燃料热值简单替换。机械采用并非发明；产业增长也非国家生产率。
英国工业产出增速源#30 [4期CSV](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/uk_industry_gdp_real_growth_macro_anchor_m3.csv) blob b250e5b1c19ac2695ceb619dac53d7cf32b80049；与同表GDP增速差本轮复算−0.03、+0.21、+0.39、+1.12个百分点；只是结果时序。
## 4. 修订模型与判决
海权/贸易 → 国家财政路径（税收、信用、保护）与企业路径（需求、投入价格、知识和资本配置）并行，产业技术采用取决于预期风险调整净现值；国家财富不自动成为私人投资。贸易/资源可通过实际汇率、军事承诺、治理和强制劳动形成负路径。地理×威胁×资源×制度条件决定政策工具；不声称地理是英国先发必要条件，更不以结果选择国家进行回归。H02/H06保留政策目标与手段区分；H04强化互补机制及非充分性反例；H05早期负路径与后期外汇约束并存，反转年份仍UNKNOWN；H07多主体。煤田位置与城市增长的历史时变关系见[Fernihough/O'Rourke2021](https://doi.org/10.1093/ej/ueaa117)公开正文，1750前后作用不同，非岛国地理因果。
AC02/05/06/07 PARTIAL。此次新增63行派生数据、分国反例和产业转化链；未补齐连续同口径战争损失、海军成本、地区生产率或殖民净收益；独立审查NOT_RUN，不改#30/#20。下一步：先检查真实独立评审；若无，利用#30现成1689–1850英国财政窗口和现有S07年表，冻结重叠窗口比较战时与和平期贸易税基及财政压力，明确会计边界与同期共因；直接检验“战争促进早期英国财政/贸易”是否可由已有证据支持，非无限扩展跨国资料，不把相关当因果，不重复自审刷进度。