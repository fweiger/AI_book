# WP3 海军、GDP与安全困境补证 V0.1
2026-11-30｜[#76](https://github.com/fweiger/AI_book/issues/76) AC03 PARTIAL，H02/H03/H06/H07；保留前一轮COW面板、原#20/#30不改。
## 1. 原始议会财政数据
[Hansard 1911-03-21 Written Answers, German Naval Expenditure](https://hansard.parliament.uk/Commons/1911-03-21/debates/a9018f5b-01fa-43d0-a183-1a8c6f7dbf1e/WrittenAnswers)，德国总海军支出（£名义），非全部可比项；[Hansard 1914-02-26 Navy Votes](https://api.parliament.uk/historic-hansard/written-answers/1914/feb/26/navy-votes)，英国Navy Votes年度实际支出（1913/14估计）。分别逐年转录，UK早期缺值留空，不直接把两列比例称为同口径真实负担。
|财政年|德国议会报告总额 £|英国Navy Votes年度支出 £|状态|
|---|---:|---:|---|
|1890/91|3878869||DE报告值|
|1891/92|4210436||DE报告值|
|1892/93|4943775||DE报告值|
|1893/94|3989845||DE报告值|
|1894/95|3696148||DE报告值|
|1895/96|4083967||DE报告值|
|1896/97|4312995||DE报告值|
|1897/98|5876275||DE报告值|
|1898/99|6083874||DE报告值|
|1899/00|6672788||DE报告值|
|1900/01|7648781||DE报告值|
|1901/02|9530000||DE报告值|
|1902/03|10045000||DE报告值|
|1903/04|10400000||DE报告值|
|1904/05|10105000|36859681|UK实际；DE报告值|
|1905/06|11300000|33151841|UK实际；DE报告值|
|1906/07|12005000|31472087|UK实际；DE报告值|
|1907/08|14225000|31251156|UK实际；DE报告值|
|1908/09|16490000|32181309|UK实际；DE报告值|
|1909/10|19702685|35734015|UK实际；DE报告值|
|1910/11|21235090|40419336|UK实际；DE报告值|
|1911/12|22029635|42414257|DE预算/决算待分|
|1912/13||44933169|UK实际；DE缺|
|1913/14||48809300|UK估计；DE缺|
德国1890/91至1911/12末值/初值=5.6794（预算/决算状态未完全确认）；1900/01至1910/11=2.7763倍。注意1908年和1911年议会德国数字对1907/08、1908/09不同，[1908-11-18表](https://hansard.parliament.uk/%E2%80%8CCommons/1908-11-18/debates/25344f69-f308-49c3-995b-a05974edc88c/NavalExpenditureOfGreatBritainFranceGermanyAndRussia)，不混拼版本。英国1904/05至1912/13实际支出增幅21.90%。
### 可比性修正锚点
- [1912-03-28 German Navy Estimates](https://api.parliament.uk/historic-hansard/written-answers/1912/mar/28/german-navy-estimates-1911-12)：英国海军大臣说明两国项目差异（养老金、海岸警卫、工程债务、征募制度等），估算1911/12可比预算英国£36.25m、德国£21.5m，德国/英国59.31%；近似修正而非实际决算，也未考虑英国海外驻地额外成本。不可将该值和上表未经修正比值当统一序列。
- [1911-03-13 British and German Naval Expenditure](https://hansard.parliament.uk/commons/1911-03-13/debates/67abfba7-b722-463e-b9b5-1a1861baf9cf/BritishAndGermanNavalExpenditure)：1908/09–1910/11新舰建设含军备累计英国£34.531m、德国£29.365m，比例85.04%；1906与1908修法将1908–17年均预计开支£11.3m提高至£20.4m；预计值非实付。议会答复否认问句所称1913年21艘确定可用，不能引用问句为事实。
- [1913-01-08 Personnel](https://api.parliament.uk/historic-hansard/commons/1913/jan/08/personnel-british-and-german-navies)：1904/05英国131100、德国38128；1912/13英国137500、德国66783。德国增幅75.15%，英国4.88%；德/英29.08%→48.57%。获批人员数非实员、非舰队战力。
- [1913-01-08 Royal Navy](https://hansard.parliament.uk/Commons/1913-01-08/debates/17ef65c8-de4d-4405-889a-a405efc75895/RoyalNavy)：限定15年以内旧式装甲舰统计英62、德26（不是全部主力舰，排除特定舰，未来1920为预测且文本有疑似错字）；不推导总战力或战略胜率。全舰队同类吨位、全球部署仍UNKNOWN。
## 2. GDP锚点：旧版Maddison原出版物，与MPD2023分开
Angus Maddison (2001), The World Economy: A Millennial Perspective, OECD Development Centre Studies，[原出版物PDF](https://docenti-deps.unisi.it/wp-content/uploads/sites/26/2020/09/Maddison.pdf)，表A1-b p184及B-18 p261截图逐行复核，单位百万1990国际元。表A1-a p183亦核对人口。GDP总额比同年英国，不拿COW人口拼接；1820 Germany为历史回溯地区（非统一国家），Austria不等奥匈，Former USSR为回溯区域不等俄罗斯帝国，UK 1820–1913表中爱尔兰未分列；完整疆界桥接未完成，绝不并入COW政体面板。
|地区原表标签|1820 GDP|1870 GDP|1913 GDP|1820/UK|1870/UK|1913/UK|
|---|---:|---:|---:|---:|---:|---:|
|UK|36232|100179|224618|1.000|1.000|1.000|
|France|38434|72100|144489|1.061|0.720|0.643|
|Germany|26349|71429|237332|0.727|0.713|1.057|
|Austria|4104|8419|23451|0.113|0.084|0.104|
|Former_USSR|37710|83646|232351|1.041|0.835|1.034|
|USA|12548|98374|517383|0.346|0.982|2.303|
|World|694442|1101369|2704782|19.167|10.994|12.042|
UK世界GDP份额 1820: 5.22%；1870: 9.10%；1913: 8.30%；1913英国相对全球份额虽较1870下降，绝对GDP仍增长。美国1913 GDP/英2.303，德国1.057。不把CINC或钢铁等同GDP。仅3个锚点不识别超越年份。
MPD 2023官方入口 [GGDC](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023?lang=en)，[DOI](https://doi.org/10.34894/INZBF2)；本轮另定位公开[HF原表镜像及manifest](https://huggingface.co/datasets/yuiseki/maddison-project/blob/main/provenance.yaml)，镜像声明2023原xlsx及校验，但本轮未取得二进制/各国Sources表，未验证字节，不能声称MPD2023数据已取得或已引用各国原论文。COW v7官方文件仍未复核。以2001原书补充独立历史口径，保持最新版本缺口，不继续同类下载排障。
## 3. 竞争性机制：胁迫、威慑、安全困境与降级
- 德国1900年舰队风险理论（见上一轮）及1906/08修法是政策证据；不能直接推断德国预谋入侵英国。英国主动将自身海军/财政优势用于成本竞争：Oxford Academic [The Anglo-German Naval Race, 1898–1914](https://academic.oup.com/book/8562/chapter-abstract/154449735) 搜索摘要提出英国政策设计有意施加成本压力（正文打开失败，B级摘要，非已精读）。这比单纯“被动反制”更复杂。
- 1912 Haldane任务及中立条件谈判失败：[Historical Journal 1971 The Naval Question in Anglo-German Relations, 1912–1914](https://www.cambridge.org/core/journals/historical-journal/article/abs/vii-the-naval-question-in-anglogerman-relations-19121914/35CA5499C175BBE225B9F99D65E6C394) 摘要/可见摘录；[Cambridge Documents from 1912](https://www.cambridge.org/core/books/abs/origins-of-the-first-world-war/documents-from-1912/9169F5E13981CE58DA869AB80BAA6986) 目录摘录。不能把失败单归英国。
- [Churchill 1913-03-26议会陈述](https://api.parliament.uk/historic-hansard/commons/1913/mar/26/mr-churchills-statement) 公开提出维护海上自主、对德国扩军的反应与减少竞争的可能，亦承认关系改善；[1913-03-28议会讨论](https://api.parliament.uk/historic-hansard/commons/1913/mar/28/navy-estimates-1913-14-vote-a-men) 存在不同意见，含军备支出机会成本及对法国关系顾虑。公开言论不自动等同内阁真实意图。
- John H. Maurer (1992), The Anglo-German Naval Rivalry and Informal Arms Control, 1912–1914, Journal of Conflict Resolution 36(2), 284–308, [DOI](https://doi.org/10.1177/0022002792036002004)；[公开摘要](https://ideas.repec.org/a/sae/jocore/v36y1992i2p284-308.html) 指出1912后互惠克制、类似重复囚徒困境的策略，军控合作却未能根本改善两国关系。是“军备升级必然直接导致1914大战”的反例线索，不是整体战争因果已识别。
- 竞争反馈：德国海军扩张→英国感知威胁→英国制衡/成本压力→德国安全焦虑可能增强；同时高成本→双方有限克制。这是候选因果图，双向因果需要档案辨认。英国有能力塑造竞争条件不等于希望爆发战争；H01尚无充分证据，H02/H03/H06/H07并存。
## 4. 质量及裁决
实际完成22个德国财政年、10个英国财政年（9实支+1估计；重叠8年），2个人员锚、2个支出可比锚、3个GDP原书锚；全舰队吨位、跨年同口径支出、MPD2023及COW v7未验证；无独立审查。AC03 PARTIAL，不称全欧洲面板完成。原目标不变；按前轮止损转WP4/AC04：聚焦1914年7月危机期间英国调停、对法承诺、比利时中立及内阁意见分歧，以同期外交电报/内阁记录和独立学术研究分离意图、行动、后果；至少两个决策节点。优先于GDP下载重试，因为核心意图与责任问题不依赖完整国力面板。
