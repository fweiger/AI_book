# WP2 财政—贸易补证：七年战争、美国独立战争、盟友汇款（V0.1）
2026-11-30｜[#76](https://github.com/fweiger/AI_book/issues/76)｜AC02 PARTIAL；AC05前置探索；不改#30/#20。
## 1. 财政复算
源：[既有#30 BoE A27/A9 CSV](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/boe_official_1700_1799_tax_receipts_v3.csv)，blob 2ffedc25fd57d71c03b97239ad2779aa3399979a；[原表口径审计](https://github.com/fweiger/AI_book/blob/topic/TOPIC-010/2026-11-14-m0-source-timeline/topics/uk-industrial-revolution-origins/data/boe_primary_annual_fiscal_audit_v3.md)。本轮重算而非重新下载BoE工作簿。所有六窗实际观测齐全，逐行检查收入−支出=账面盈余（容差1e-7），必需字段均有限；累计比例=累计分子/累计分母，非年均百分比。单位名义£m，GDP当时政治疆界；中央政府历史财政账户，不等于现代公共部门净借款。六窗有重叠，不是独立样本；1755/1774起点为敏感性，主窗口按通常战争年份，未声称财政年严格对应战争起止。战后等长九年为本轮分析选择，不是因果识别。
| 窗口 | 年数 | 收入 | 支出 | 盈余 | 海关税 | GDP累计 | 收入/GDP% | 支出/GDP% | 盈余/GDP% | 海关税/收入% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1756–1763 | 8 | 77.633 | 125.267 | -47.634 | 17.361 | 914.755 | 8.487 | 13.694 | -5.207 | 22.363 |
| 1775–1783 | 9 | 119.522 | 205.868 | -86.346 | 27.857 | 1419.943 | 8.417 | 14.498 | -6.081 | 23.307 |
| 1755–1763 | 9 | 85.579 | 138.467 | -52.888 | 19.279 | 1014.547 | 8.435 | 13.648 | -5.213 | 22.528 |
| 1774–1783 | 10 | 130.622 | 221.127 | -90.505 | 30.268 | 1557.796 | 8.385 | 14.195 | -5.810 | 23.172 |
| 1764–1772 | 9 | 96.734 | 89.616 | 7.118 | 23.640 | 1157.657 | 8.356 | 7.741 | 0.615 | 24.438 |
| 1784–1792 | 9 | 159.944 | 186.912 | -26.968 | 34.641 | 1600.519 | 9.993 | 11.678 | -1.685 | 21.658 |
七年战争后9年盈余7.118，美国独立后9年赤字26.968；后者收入/GDP更高但支出也高；名义海关税在1784–92仍高于1764–72，不代表殖民收益高，也不能用跨期名义值估计实际贸易。两场战争主窗赤字/GDP分别5.207%与6.081%，提前一年敏感性方向一致。财政与公债存量不能直接对账（定义、融资、时间不同）。战争收益反转日期未识别。
## 2. 贸易反例：政治统治不等于贸易关系
Mancall, Rosenbloom & Weiss, The Role of Exports in the Economy of Colonial North America, 2008工作论文，[Table 4 p26, p9方法](https://kuwpaper.ku.edu/2008Papers/200806.pdf)，本轮核对页面截图及文字；McCusker (2006) EG429–42/443–60。英格兰/威尔士与苏格兰合计，自所列北美地区进口，固定官方估值（早18世纪价格，贸易量代理，非当期名义现金或利润）。只取4个十年锚点，非整条年序列：
| 年 | 进口官方估值£ |
|---|---:|
| 1760 | 1150493 |
| 1770 | 1497741 |
| 1780 | 98247 |
| 1790 | 1191071 |
1780较1770低93.44%；1790恢复至1770的79.52%，不代表完全恢复，不是全部英国进出口、财政收入或殖民收益。独立后仍可贸易；不能据此识别独立的因果净效应。进一步数据入口：[Historical Statistics of the United States Colonial Statistics](https://hsus.cambridge.org/HSUSWeb/toc/showEssayPathIdEg.ESS.01.html)，[Jacob Price 1975书目](https://oieahc.wm.edu/publications/wmq/browse/volume-32-1975/april-1975/)；未获取完整双向同口径序列。
## 3. 盟友支付的边界
- 1758普鲁士£0.67m是[Annual Register议会拨款转录](https://en.wikisource.org/wiki/The_Annual_Register/1758/Supplies_granted_by_Parliament)，不是原始实际支付账，UNKNOWN；不以多年约定乘算实际付款。
- [1815-06-14 Hansard Budget](https://hansard.parliament.uk/Commons/1815-06-14/debates/4677020c-9700-4211-af61-e52cf317e67b/TheBudget) 财政大臣说明1815年度盟友补贴议决£5m、含信用票据在内对外支付项目合计£9m（预算而非已实付）。补充肖蒙协定估计£0.37m、奥地利旧补贴尾款£0.4m大部分已付但数额未确；对西班牙£0.1m、葡萄牙£0.2m明确已付，俄国旧义务约£0.53m仍应付；区分旧义务、当年拨款、已支付与汇兑未定。不能用这些数字证明1814三国各实际收到多少。
- [Gayer–Rostow–Schwartz Table235](https://escoe-website.s3.amazonaws.com/wp-content/uploads/2018/10/18110544/Gayer-Rostow-Schwartz-Part-IV-Section-IV-Financial-Data.pdf) 文本提取显示1814 £6.8m列b（补贴、贷款、对外国和外交人员付款的票据及汇款），范围大于肖蒙补贴；PDF截图因文件过大失败，暂列候选、不作通过原表视觉复核的定量证据。实际1758普鲁士及1814肖蒙逐国支付仍UNKNOWN。止损：不重复局部搜寻。
## 4. 机制与替代解释
[美国国务院历史办公室 1763巴黎条约](https://history.state.gov/milestones/1750-1775/treaty-of-paris)及[1763–75殖民地征税](https://history.state.gov/milestones/1750-1775/parliamentary-taxation)：战后财政负担、殖民地治理和征税争议为后续独立冲突提供机制证据；并非唯一原因，殖民者政治权利及当地原住民利益不能忽略。早期帝国扩张也可能累积治理义务；美国独立后贸易回升说明政治控制与经济收益可分离。H04/H05/H07得到限定支持，帝国边际净收益仍UNKNOWN。H01/02/03上轮裁决不变。
## 5. 裁决和下一步
AC02 八案例结构基线及财政贸易补证已交付，实际支付和殖民收益仍有缺口、AC02 PARTIAL；AC05早期财政对照不是跨世纪完整数据。未运行独立审查。按原Tracker止损转WP3/AC03：1815–1914国力面板，首先用Maddison与COW的可访问原始版本固定英法德俄奥及美国的关键年份、国家疆界映射和GDP/工业/军力可用性，构建实际相对国力指标及1870–71英国中立、1904/1907联盟变化节点；无法匹配则报告缺失，不虚构统一数据。此前支付与净收益保留未决，不阻断WP3。