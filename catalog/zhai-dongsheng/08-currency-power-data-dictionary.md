# 国际货币权力：指标定义与官方数据入口
2026-12-07；关联 [#80](https://github.com/fweiger/AI_book/issues/80) Q03/Q04/Q06。延续[07历史比较](07-currency-internationalization-history.md)。本文件为文献与数据导航，不是作者原著的指数定义，不下载全量数据、不运行实证、不预测份额。

## 1. 指标字典
| ID | 指标、分子及分母 | 频率/粒度 | 来源及质量约束 |
|---|---|---|---|
| M01 | 官方外汇储备币种份额：某币种外储美元值/同一版本全部外储美元值 | 季度，全球汇总 | [IMF COFER](https://data.imf.org/en/datasets/IMF.STA%3ACOFER)，[FAQ](https://data.imf.org/en/Datasets/COFER/Frequently-Asked-Questions)。不含货币黄金、SDR本身及IMF储备头寸；不能得到保密的单国币种构成；汇率估值与配置变化分开。 |
| M02 | 贸易计价：某币种计价出口额/同一报告国出口额；进口另计 | 年度，国家、方向、币种 | [IMF 2025工作论文](https://www.imf.org/en/publications/wp/issues/2025/09/12/patterns-of-invoicing-currency-in-global-trade-in-a-fragmenting-world-economy-570297)，132国1990–2023，增加人民币覆盖；[2022前版](https://doi.org/10.1016/j.jinteco.2022.103604)。缺失、报告币种分组、样本变化、全球加权及欧元区内部贸易需注明；计价不等于实际结算。 |
| M03 | 支付币种份额：特定网络、报文和地理范围的该币种金额/同口径所有币种金额 | 月度，网络汇总 | [SWIFT RMB Tracker 2025-02](https://www.swift.com/swift_resource/252383)，第3页。客户与机构支付MT103/202及ISO等价报文，按金额；全球支付和排除欧元区内部支付的国际口径分开；非全球全部支付系统。 |
| M04 | 中国货物贸易人民币结算比例：人民币货物贸易跨境收付/报告定义的全部货物贸易跨境收付 | 年/半年等，中国境内相关收付 | [人民银行2025人民币国际化报告](https://www.pbc.gov.cn/huobizhengceersi/214481/3871621/5885243/2025103108544623039.pdf)，摘要第1页。保留原报告统计口径，不改用海关进出口额作分母，不外推为全球人民币份额。 |
| M05 | 外汇成交参与率：涉及币种c的外汇交易额/全部外汇交易额 | 每三年4月日均，币种、交易对、工具 | [BIS三年调查](https://www.bis.org/publications/triennial-central-bank-survey-foreign-exchange-and-over-the-counter-otc-derivatives-markets-2025)，[D11.3](https://data.bis.org/topics/DER/tables-and-dashboards)。双边交易含两币种，合计200%；若按货币腿归一为100%需另命名。区分初值与最终版、净净口径、现货与衍生品，不插值成实测年度数据。 |
| M06 | 跨境银行债权币种份额：币种c跨境债权/同口径全部跨境债权 | 季度，银行所在地、对手方居民地、部门及币种 | [BIS LBS](https://data.bis.org/topics/LBS)，[A1/A6表](https://data.bis.org/topics/LBS/tables-and-dashboards)。非合并含集团内；债权和负债分别计算；变动尽量用断点和汇率调整流量；若CNY未单列则记NA，不把其他币种全当人民币。 |
| M07 | 国际债券存量币种份额：币种c国际债券面值存量/所有币种国际债券面值存量 | 季度，发行主体居民地/国籍、币种 | [BIS IDS](https://data.bis.org/topics/IDS)。国际发行依据发行市场等分类，不等于外币债券；存量、总发行与净发行分开；该库不识别持有人。 |
| M08 | 非居民持有主权国债比例：境外持有同一范围国债/该范围国债总存量 | 月/季，发行地及资产类别 | [美国财政部TIC](https://home.treasury.gov/data/treasury-international-capital-tic-system-home-page/tic-forms-instructions/securities-b-portfolio-holdings-of-us-and-foreign-securities)，[持有估计说明](https://home.treasury.gov/data/treasury-international-capital-tic-system-home-page/help-files/estimating-holdings-of-treasury-securities)，中国候选入口为人民银行报告与托管统计。须核对市场化国债/全部国债、面值/市值及托管地偏差。中国细项序列尚未核实。 |
| M09 | 支付基础设施：CIPS处理金额/笔数、参与者 | 系统/期间，金额、笔数及机构 | [CIPS官方转载报道](https://www.cips.com.cn/kjjqgs/2025-12/01/article_2025120110410822232.shtml)作为线索；不是完整时间序列或全球市场份额；与SWIFT报文及银行代客收付可能交叠，不直接加总。 |
| M10 | 安全资产便利收益：可比非国债收益率减国债收益率，经信用、期限、税及流动性等控制 | 候选日/月，期限及工具 | 参见[06](06-sovereign-debt-and-currency-power.md)及[2012独立研究](https://doi.org/10.1086/666526)。没有直接官方单一序列；模型估计与观察利差分开，不用名义国债收益率替代。 |

## 2. 口径审计的具体例子（非同日横截面）
- COFER从2025Q3起取消未分配类别并回溯至2000Q1，发布估算比例。固定[2026-03-27发布的2025Q4快照](https://data.imf.org/en/news/imf%20data%20brief%20march%2027)：美元56.77%、欧元20.25%、人民币1.95%，外储币种构成估算部分占总额10.75%。估算比例不是人民币份额的误差区间；旧版已分配分母不可直接拼接新版全额分母。
- SWIFT 2025年1月人民币全球支付份额3.79%，国际支付（排除欧元区内）2.73%；同一份报告第3页图已视觉核对，不能混用。
- 人民银行2025报告摘要第1页已视觉核对：2024年银行代客人民币跨境收付64.1万亿元，货物贸易人民币结算比例27.2%；2025上半年后者28.1%。总收付、货物贸易结算比例及全球支付份额为不同指标。
- BIS 2025三年调查初值于2025-09发布，最终值于2026-06发布。本轮确认官方表入口，不填入未经最终表核对的币种份额。

## 3. 既有综合指数的对照
[美联储2025研究及数据](https://www.federalreserve.gov/econres/notes/feds-notes/the-international-role-of-the-u-s-dollar-2025-edition-accessible-20250718.htm)采用储备25%、外汇交易25%、外币债券25%、外币及国际银行债权12.5%、负债12.5%的组合。其历史指标存在回填及不同分母，应视为特定研究定义，不能直接当成所有货币合计100%的份额。其2025报告使用当时COFER口径，不能不加处理地替换为后来修订序列。[ECB 2026报告新闻稿](https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr260602~f941e87516.en.html)采用另一套广义指标；两者都不是翟东升2019原著指数。
保留各维度原始指标，待取得作者指数定义后再考虑对照；暂不设计新综合权重或执行幂律拟合。

## 4. 数据记录规范（候选）
每条记录至少保存 metric_id、currency、reporting_geography、counterparty_geography、instrument、direction、reference_period、publication_date、vintage、value、unit、numerator_scope、denominator_scope、valuation_basis、coverage、revision_flag、missing_reason、source_url。无来源值记NA，不置零。研究时点必须使用当时可得版本，保留修订快照，分别测量规模、使用、市场流动性与资产需求，不直接把多种交易流量及资产存量相加。
本轮仅核对来源与部分已发表快照，未下载完整时间序列、未获取作者原著指数公式，数据采集/回归/幂律检验 NOT_RUN。下一步优先补齐各来源具体表号、可下载字段及版本边界，再决定是否交接给实际数据研究任务。
