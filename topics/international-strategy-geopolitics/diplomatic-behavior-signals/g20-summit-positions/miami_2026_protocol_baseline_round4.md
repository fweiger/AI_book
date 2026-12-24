# G20-2026 第四轮｜礼宾分层与前排九人证据审计

截至2026-12-17，沿用 [#115](https://github.com/fweiger/AI_book/issues/115)，原合同不变。本轮回到排位生成机制，不扩大为其他政策预测。

## 新来源与纠错
- [Clarín 35人逐排文字](https://www.clarin.com/mundo/35-presidentes-primeros-ministros-sacaron-foto-familia-lugares-ocuparon_0_kOYhEfleLV.html)新增一份四组10/11/8/6人的候选清单，保存于[候选CSV](miami_2026_clarin_candidate_rows.csv)。原报道将巴西与非盟轮值主席列第一组；名单编号只作来源内顺序，不是已验证物理坐标。
- [Bloomberg Línea 12月14日](https://bloomberglinea-bloomberglinea-prod.cdn.arcpublishing.com/mundo/estados-unidos/foto-oficial-del-g20-2026-donde-quedaron-sheinbaum-milei-y-lula-y-quien-falto-en-la-imagen/)与[巴西The Insider 12月14日（转载Poder360）](https://www.theinsider.com.br/poder/saiba-onde-ficou-cada-lider-na-foto-oficial-do-g20-em-miami)均称卢拉第二排；后者明确其位于马克龙与布隆迪总统之后。[非盟12月14日官方说明](https://au.int/en/newsevents/20261214/african-union-g20-leaders-summit)确认轮值主席与委员会主席双代表制度，[非盟到访公告](https://au.int/en/pressreleases/20261214/au-leadership-arrives-miami-advance-africas-common-priorities-g20)确认两人身份，不直接证明槽位。与[Aju Press 5/9签署方](https://m.ajupress.com/view/20261216095230336)相互支持。第九人候选为非盟轮值主席Ndayishimiye；非盟为G20成员，不能将布隆迪算为另一个正式成员。
- 当前前排九人候选顺序KAZ UZB AZE CHN USA TUR EGY FRA AU-ROTATING-CHAIR。前八位的相对文字见Clarín及[SCMP](https://www.scmp.com/news/china/diplomacy/article/3378207/xi-jinping-joins-donald-trump-centre-g20-family-photos-allies-further-back?pgtype=live)、[朝鲜日报](https://www.chosun.com/english/world-en/2026/12/16/PZBPVRCT3JDBXBN7LAF7ENKWJI/)。不以照片人脸辨认，不将候选升级为官方坐标。Clarín与早报/彭博排号不同，全部保留；不覆盖原38实体矩阵。沙特与俄罗斯外长不入照是Clarín报道，仍需分别核实；[Washington Post](https://www.washingtonpost.com/national-security/2026/12/15/russias-inclusion-g-20-forces-awkward-diplomatic-workarounds/)称美方将合影限制为国家元首与政府首脑，以应对盟友对俄罗斯代表入照的反对。组织代表是明确例外，不把这句话当全部正式规则。

## 历史基准实际计算
从原CSV positions_2017_2019.csv 回读111条；role恰为President且非WB/IDB/ADB/CAF/EU/AU归state_president，Prime Minister/Chancellor归government_head，其他归other（王储、部长、机构负责人等）。非独立审核；不把这些分类当政治实力。
| 年 | 总统 前排/总数 | 政府首脑 前排/总数 | 其他 前排/总数 |
|---|---|---|---|
|2017|11/13|1/12|0/11|
|2018|9/12|5/10|0/15|
|2019|10/13|2/12|1/13|
|合计|30/38 (78.95%)|8/34 (23.53%)|1/39 (2.56%)|

同一代表跨年重复，不能用独立样本显著性检验。2018政府首脑5/10表明并无绝对的第一排总统规则。2026候选35人按原报道为10/19总统、0/13政府首脑、0/3组织官员；若按两家媒体将巴西移至第二排，则为9/19、0/13、0/3。这仅是候选口径敏感性检验。TRIPP前排占比在两种口径下5/10或5/9，排除美国后4/9或4/8。没有对完整照相资格独立核验，不作因果显著性结论。

## 任职资历与双侧顺序
前排同为总统的七个非东道主国家代表加非盟轮值主席，可检查总统任职起始年份与核心距离。哈2019、乌2016、阿2003、中2013、土2014、埃2014、法2017、布隆迪2020。来源：[哈总统府](https://node1.akorda.kz/en/president/president)、[乌总统府](https://president.uz/en/pages/view/biography?menu_id=10)、[阿总统府](https://president.az/en/pages/view/president/biography)、[中国驻美使馆](https://us.china-embassy.gov.cn/eng/unshown/2013lianghui/201303/t20130314_5096944.htm)、[土总统府](https://www.tccb.gov.tr/receptayyiperdogan/biyografi/)、[埃总统府](https://www.presidency.eg/en/%D8%A7%D9%84%D8%B1%D8%A6%D8%A7%D8%B3%D8%A9/%D8%A7%D9%84%D8%B1%D8%A6%D9%8A%D8%B3/)、[法国总统府](https://www.elysee.fr/en/the-inauguration-of-emmanuel-macron)、[布隆迪总统府](https://presidence.gov.bi/biographie-du-president/)。以年份粗粒度比较，非精确就任日；埃及年份待进一步查正文。土耳其自2003年任总理是另一种连续执政资历口径，不能混用。
按当前候选九人，两侧从核心向外：左2013/2003/2016/2019，右2014/2014/2017/2020。除左侧中国与阿塞拜疆的反转外，两侧各自大体符合任职年份由早向晚。该观察为事后探索，不能证明主办方采用此算法，也不能排除TRIPP共同议程；右侧无精确日期时2014视为并列。尤其中国邻接在纯总统资历排序下不唯一，但若连续执政资历/职务等纳入，结果仍需重算。

## 规则层级
[美国国务院2 FAM 320](https://fam.state.gov/FAM/02FAM/02FAM0320.html)检索摘要支持国际会议礼宾可由会议规则或东道方临时制定，全文本轮打开失败，不能声称读完或视为G20专用命令。[AP 2017](https://www.washingtonpost.com/business/protocol-pushes-trump-to-the-edge--of-g-20-photo/2017/07/07/7dbfc7a4-6323-11e7-80a2-8c226031ac3f_story.html)支持职务、资历、Troika惯例。[Bloomberg/Straits Times 2026](https://www.straitstimes.com/world/united-states/chinas-xi-is-next-to-trump-in-g20-family-photo-british-pm-burnham-at-the-back)明确混合规则灵活；英国为下届主席国却后排，南非未获邀。前者是值得追踪的惯例差异，后者是参与资格变化，不是站位残差。不能宣称英国受到惩罚或美国放弃盟友。

## 结论与下一步
先分资格、职务、资历及轮值身份，再检验议程是否提供额外解释。已有足够证据说明前后排不能直接解释战略优先程度；前排同职务邻接与TRIPP及中美多场次安排为更细问题。下一轮优先核查2026剩余位置和全体代表任职时间，使用历史同职务、同轮值及同一人跨年对照；不强行拟合小样本。不改变原任务范围。全仓验证/独立QA未运行。
