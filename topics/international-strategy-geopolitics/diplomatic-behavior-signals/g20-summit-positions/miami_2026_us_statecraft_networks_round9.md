# G20-2026 第九轮｜议题网络交叉矩阵与合作—竞争并存机制
截至2026-12-17，沿用 [#115](https://github.com/fweiger/AI_book/issues/115) 与[第八轮](miami_2026_us_statecraft_multilevel_round8.md)。不改变原合同。以下为公开文件的定点集合对照，不代表国家政治阵营或完整对外关系。矩阵编码国家/地区/组织等观察实体，欧盟、非盟与成员国分别作为文件列名单位，不把它们视为等权独立样本。

## 数据口径
| 字段 | 公开记录时间与规模 | 证据 |
|---|---|---|
| doral | 2026-12-15 36个明确列名支持方 | [白宫原宣言](https://www.whitehouse.gov/presidential-actions/2026/12/doral-declaration/) |
| tripp | 2026-12-15 6签署方 | [白宫原宣言](https://www.whitehouse.gov/presidential-actions/2026/12/the-trump-route-for-international-peace-and-prosperity-accords-declaration/) |
| capacity | 2026-10-07 15个经济体部长声明 | [USTR](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/october/fourteen-economies-join-united-states-signing-joint-ministerial-statement-address-global-excess) |
| pax | 2026-11-18 26个Pax Silica签署方 | [日本外务省完整名单](https://www.mofa.go.jp/press/release/pressite_000001_02858.html)；[USSC 12月15日研究](https://www.ussc.edu.au/one-year-of-pax-silica-progress-challenges-and-implications-for-australia)交叉核对规模 |
| tpd_sample | 2025-09至2026-12 六个双边协议样本加美国，共7个实体 | [英国](https://www.whitehouse.gov/presidential-actions/2025/09/memorandum-of-understanding-between-the-government-of-the-united-states-of-america-and-the-government-of-the-united-kingdom-of-great-britain-and-northern-ireland-regarding-the-technology-prosperity-de/)、[日本](https://www.whitehouse.gov/releases/2025/10/u-s-japan-technology-prosperity-deal/)、[韩国](https://www.whitehouse.gov/releases/2025/10/u-s-korea-technology-prosperity-deal/)、[瑞典](https://www.whitehouse.gov/releases/2026/05/technology-prosperity-deal-between-the-united-states-and-sweden/)、[芬兰](https://www.whitehouse.gov/releases/2026/10/memorandum-of-understanding-between-the-government-of-the-united-states-of-america-and-the-government-of-finland-regarding-the-technology-prosperity-deal/)、[阿根廷](https://www.whitehouse.gov/releases/2026/12/memorandum-of-understanding-between-the-government-of-the-united-states-of-america-and-the-government-of-the-argentine-republic-regarding-the-technology-prosperity-deal/)；非穷尽总体 |
| section301 | **2026-11-25截面**14项产能调查认定及拟议措施；非合作名单 | [USTR](https://www.ustr.gov/about/policy-offices/press-office/press-releases/2026/november/ustr-makes-determinations-and-proposes-actions-14-section-301-investigations-relating-to-structural)；3月11日启动16项；[12月11日墨西哥追加认定](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/ustr-makes-determinations-section-301-investigation-mexico-relating-structural-excess-capacity-and)另记动态变化；未见挪威同类认定 |
| americas | 2026-12-15 加拿大、巴西、墨西哥合作框架 | [加拿大总理府](https://www.pm.gc.ca/en/news/statements/2026/12/15/statement-prime-minister-carney-president-lula-and-president-sheinbaum) |
| aciti | 2026-12-15 加拿大、澳大利亚、印度技术创新合作声明 | [加拿大总理府](https://www.pm.gc.ca/en/news/statements/2026/12/15/statement-prime-minister-carney-prime-minister-albanese-and-prime)；2025约翰内斯堡启动、2026-06 MoU、已成立联合工作组 |

[成员矩阵](miami_2026_network_membership_round9.csv) 52个去重实体×8份记录，1表示列名，0仅表示未出现在该文件/样本的名单，不等于没有其他合作、拒绝或敌对。USA在双边科技样本为共同一方；不将六个MoU等同单一多边组织。Pax Silica与11月15日另行签署的旧金山宣言（10方）不是同一名单。观察者不作签署方。保留时点避免未来信息回填。

## 实际计算
[28组两两交叉](miami_2026_network_overlap_round9.csv)按共同发起国美国剔除后的集合求交、并及Jaccard；仅描述名单，不衡量国家战略重要性。
- TRIPP×产能：土耳其1/18，5.56%；TRIPP×Pax：哈萨克斯坦1/29，3.45%；TRIPP×科技样本：0/11。
- 产能×Pax：9/30，30%，交集ARG AUS DEU EU GBR IND ITA JPN KOR。
- 产能×11月25日301：EU IND JPN KOR，4/24，16.67%；四方也均在Pax中。Pax×301为上述四方及SGP，5/34，14.71%。
- 六个已核科技双边伙伴全部在Pax 26方内；剔USA后6/25。选择样本非随机，不能外推所有科技协议。
- 12月11日墨西哥新认定使本轮已核同类认定累计15个，与产能声明交集由4增至5；若以该更新名单计算，剔USA并集仍24，Jaccard=5/24。新认定未提出具体措施；不改写11月25日截面。11月25日的关税为拟议措施，征求意见及听证安排在2027年1月，并非已生效税率。印度反对美方认定见[Reuters 11月25日](https://www.reuters.com/world/india/india-says-it-doesnt-have-structural-excess-capacity-any-sector-after-us-tariff-2026-11-25/)。

## 国家级过程追踪与反证
1. 哈萨克斯坦：6月26日[哈政府](https://www.gov.kz/org/maidd/press/news/details/1248924?lang=en)明确签署Pax及AI Opportunity文件，希望从矿产原料出口向本地加工、制造、数据中心和人才提升；7月16日[中国外交部](https://www.mfa.gov.cn/web/wjdt_674879/wjbxw_674885/202607/t20260716_11984399.shtml)确认其成为WAICO 29个创始成员之一；12月11日批准中国—中亚友好合作条约（第二轮已核）；12月15日TRIPP签署。多向合作得到公开行为支持，但[Reuters 8月14日、17日更新](https://www.reuters.com/world/china/us-tell-partners-they-must-pick-sides-ai-race-with-china-2026-08-14/)报道美方拟向AI Opportunity伙伴发信，要求避免承诺冲突的重复机制；系草稿及消息源报道，未获最终信件或执行记录。不能推论美国容许一切多向合作，也不能宣称已强制退出WAICO。
2. 印度：10月参加产能声明，11月25日遭USTR认定、印度政府反驳；12月14日[USTR](https://ustr.gov/about/policy-offices/press-office/press-releases/2026/december/ambassador-greer-issues-statement-us-india-bilateral-trade-agreement)确认临时贸易协议谈判实质结束；12月15日仍参与Doral及加澳印ACITI。贸易竞争与科技合作并行；无法从先后证明301导致贸易让步。
3. 日本、韩国、欧盟：同时为产能、Pax、301认定对象；日本韩国又各有TPD。这表明美国对特定产业政策的合作/争议不是按固定联盟身份互斥分配。不是认定美方诉求合理或已达成所有结果。
4. 土耳其：TRIPP与产能合作的唯一非美交集；其既有跨区域经济角色提供解释，但不能凭此证明被指定为美国战略中介或解释每个礼宾位置。
5. 加拿大、巴西、墨西哥与加拿大、澳大利亚、印度两组无美国参加的独立议程同时在迈阿密推进；巴西未列Doral支持方却非缺席峰会。加拿大未列Pax签署名单不等于退出技术合作，USSC确认其参与过两次峰会；原因未确认。ACITI已设工作组，未来行动计划仍待完成。

## 机制命题
M07 按议题动态选择合作伙伴；M08 合作与贸易压力同时存在，参与者可跨网络保持自主利益；M09 国家对部分关键技术网络可能寻求更排他的规则，成员选择面临约束。三者可并存，不能把网络中心性当国家影响力、签署当经济收益或因果。
美国与其他参与方公开目标、合同法律层级、融资、执行和反馈分别验证。下一步将第六至九轮形成的命题映射到一张可证伪证据表，优先比较美国跨政府/非美主办的相同议题工具与反例，并检查已签声明的实施条款、约束和伙伴反馈；不继续无边界扩张名单。完整站位、独立QA及全仓验证仍未完成，内部礼宾指令未知。
