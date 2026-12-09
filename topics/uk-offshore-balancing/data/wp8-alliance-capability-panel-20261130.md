# 1816–1913国力与联盟年度面板｜AC03定向补证
2026-11-30｜[#76](https://github.com/fweiger/AI_book/issues/76)｜Draft PR #77｜AC03/06 PARTIAL。基线head 844dd35c4146cb4d81274a98eb05bd1ad06af44a结构CI success；review/comments均0。独立审查NOT_RUN。原合同不改。
## 1. 新数据、定义与可复算方法
COW [Formal Alliances v4.1官方页](https://correlatesofwar.org/data-sets/formal-alliances/)实际读L25–35、53–74，防御、中立、互不侵犯、磋商分别编码；非方向性dyad条款可能不对称。官方ZIP网页工具不支持application/zip，未验官方字节；首次公开镜像alliances.csv返回空内容，改用[明确版本的公开副本](https://github.com/vaguiar/EDAV_Project_2017/blob/base/data/version4.1_csv/alliance_v4.1_by_dyad.csv)，blob a9ed28bdb2ec66bd5dec4113391abff99262661c，实际读取3222行、19字段、version全部4.1，ccode1<ccode2排序检查通过；非已校验官方发行。引用 Gibler, Douglas M. 2009, International Military Alliances, 1648–2008, CQ Press；Singer & Small 1966, Formal Alliances, 1815–1939, JPR 3:1–31。未重发全源数据。另有[ATOP 5.1](https://www.atopdata.org/data.html)官方入口，未取原ZIP、未独立交叉编码；引用Leeds et al. 2002 International Interactions 28:237–260。
与原[国力588国家年](wp3-cow-v6-relative-capability-1816-1913.csv) blob 97f00d98c201cebd4bef224db13b439c03a1a3a0连接。固定范围1816–1913；1815无NMC，1914战争动员排除。五个英国伙伴为美国2、法国220、普鲁士/德255、奥/奥匈300、俄365，沿用历史疆界；全世界英国伙伴数仅计算COW镜像已编码关系，非所有外交往来。原始英国相关43条区间记录，跨年重复不是新条约。
计算：年末有义务定义为start_year<=y且end为空或end_year>y或end为当年12/31；年内任一时点定义为start_year<=y且end为空或end_year>=y；结束日含当日，右删失空结束视研究期内有效；左删失不反推1816前。逐pair/year按四义务取任一有效区间的max，保留asymmetric标志及year-end条约ID；方向未分，非自动英国承诺。0仅表示该副本该时点无编码关系，不等同敌对或没有任何协约。年度计数去重伙伴，不重复计多个条约。前一年国力精确按year-1/ccode连接，不填1815；5条1816缺滞后、1817奥军费缺，共6行部分缺失，非实时可得资料。最大大陆国为四国CINC比值最高者，非全欧、非威胁排名，未考虑意图与海军。
- [490条英国双边年度表](wp8-uk-alliance-capability-dyad-year-1816-1913.csv)，commit 82709617098e29824c37194412f2250685890659，blob fe1bfa25a7d5951ab1334c5f6f27057b23d84f47，主键year/partner_code唯一490。
- [98年联盟网络汇总](wp8-uk-alliance-network-summary-1816-1913.csv)，commit e8b6bd1e54916f91321eee33f37989b260c704ac，blob 8d8ce21840285d64bf1ba2afc8552996f5157b2f，year唯一98。两个CSV实际写后逐字回读，再统计；年度构造是本研究定义而非官方yearly文件复现，未跑回归。
## 2. 实际统计
|伙伴|年末任一编码年|年末防御年|年末中立年|年末磋商年|年内任一编码年|
|---|---:|---:|---:|---:|---:|
|法国|38|29|2|17|43|
|普鲁士/德国|8|6|2|6|11|
|奥/奥匈|39|29|0|16|43|
|俄国|10|6|0|10|14|
|美国|0|0|0|0|0|
义务重叠，不加总；法国长期防御数主要来自1856三国保证（COW ID35），不是永久共同防御。英国全球编码伙伴年末数量2–6；1816–53/1854–77/1878–1901/1902–13均值2.921/4.167/2.917/3.917，防御伙伴均值1.763/3.083/1.083/2.000（含始终存在的葡萄牙；不把计数当防务负担）。这些四段为本轮描述性划分，不是估计最佳变点。四大陆国子集最强者法国35年、普/德30年、俄33年、奥0；英国与最强者年末存在编码28年、防御26年，法国20/20、俄8/6、普/德0/0。该现象否定英国永远不与最强大陆国合作的简单规则，但没有检验联盟针对谁，也不能把无盟约定义为制衡。德国1890年代后最强而未与英正式联盟、美国领先也从未与英编码为该类关系；两者政治关系不同，强弱非充分判据。
## 3. 条约和同期原文的交叉核对
|节点|编码|同期内容及局限|
|---|---|---|
|1816–1822|ID6英与普/奥/俄防御+磋商，左删失；1822年内有、年末无|WP2 E08 1815同盟会议及共同和平安排；不是永久共同作战；1822结束年内/末差异。|
|1854–1856|英法、撒丁（代码325）、奥、奥斯曼等多项协议；1856 ID35英法奥防御至1877初|克里米亚战争后保证延续；针对特定安排，不能把年末防御29年解作无条件保护法国/奥匈。|
|1870–1872|ID57/58分别英普、英法中立；英法另有ID35防御|[Hansard 1870-08-10](https://hansard.parliament.uk/Lords/1870-08-10/debates/3a7b74cb-bc9e-4e57-ab9f-847d3e804418/NeutralityOfBelgium%E2%80%94TreatyWithFranceAndPrussia) L91–103，英普文本第一、二条在法国违反比利时中立时合作，第三条限战争及和平批准后12个月；[8/8说明](https://api.parliament.uk/historic-hansard/lords/1870/aug/08/ministerial-statement) 同时规定对两交战方的对称原则。编码中立≠无安全承诺，英国不参与一般战争；对照1914比利时触发机制。|
|1879/1882|德奥防御ID64/67；意大利加入三国同盟|[1879德奥条约](https://avalon.law.yale.edu/19th_century/dualalli.asp) 对俄袭击互助，其他攻击条件另列；不把盟国全部实力直接相加为已动员国力。|
|1887–1897|ID69/72英奥、英意磋商，无防御|[Hansard 1902-07-18](https://hansard.parliament.uk/Lords/1902-07-18/debates/b2583fd4-85c8-4c85-a6e1-b24d37ab9ec6/LordsChamber) L231–245，Lansdowne回顾1887地中海政策一致、维护现状，明确与英日同盟性质不同；1902仍强调与意合作，不等1897编码结束就敌对。|
|1893–1913|法俄防御ID74，德奥防御同时存在|年度表双标志；两方同时构成正式防御关系，但英国与俄无该类编码。|
|1901–1902|英美无编码；英日ID77含防御、中立、磋商|原WP3 Hay–Pauncefote、英日原文；美国1900 CINC/英1.059、铁钢/英2.079。美国强于英国却解决运河争端，不能用正式联盟零值推断敌对。|
|1904|英法年末无编码|[1904英法协约原文](https://avalon.law.yale.edu/20th_century/entecord.asp) 埃及、摩洛哥安排等，非共同防御；不能把COW零值作无外交合作。|
|1907|ID83英法、西班牙磋商；英俄仍无编码|[FRUS 1907 d402](https://history.state.gov/historicaldocuments/frus1907p1/d402) L20–35，英西与法西平行照会维护地中海和东大西洋现状，COW多边编码不代表1904英法条约；[英俄协定](https://avalon.law.yale.edu/20th_century/angrusen.asp) 波斯等安排并非互防。仅确认镜像编码差异，不擅自更改官方记录。|
|1912|英法ID91新增磋商，无防御|[Grey 1914-08-03议会陈述](https://api.parliament.uk/historic-hansard/commons/1914/aug/03/statement-by-sir-edward-grey) 1912换文不自动要求武力介入；危机协商及海军分工为重要条件。|
## 4. 裁决
H02：合作对象随时期调整、地区安全问题不同，具备年度可复查证据，但英国与最强大陆国并非必然敌对；德国成为主要挑战者与工业/海军竞争共同出现，不能以CINC门槛解释。H03：1870对称有限保证及1887/1907维护现状支持条件性多极秩序；H06/H07：条约义务强弱、跨战区及伙伴自身战略不可忽略。H01仍UNIDENTIFIED；不以联盟形成推断故意促战。AC03 PARTIAL，新增年度编码子项实算；官方COW源字节、ATOP对照、全欧洲国力及舰队、联盟方向/目标、完整1914前期与1815仍缺。当前已覆盖主要缺口的描述性层，不继续重复同一下载、无新证据不刷进度。下一步优先真正独立评审；如出现新可得原作者S07复现包或其他可改变AC裁决的资料，按原合同有界补证；否则阶段交接待审，不合并/关闭。