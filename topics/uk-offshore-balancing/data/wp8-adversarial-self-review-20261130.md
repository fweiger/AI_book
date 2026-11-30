# WP8 反证自审与理论修订 V0.7（非独立Agent）
2026-11-30；#76 / Draft PR #77；审查基线head 3f2afe51fc6f0f42b90fd042bb7041055bdf37d0。PR评论0、review 0；该head Knowledge-base integrity workflow completed/success。独立Agent/人工审查仍NOT_RUN。本轮同一研究助手的反证自审、外部文献补证及实际算术复核，不冒称独立审查。
## A. 理论反证：目标不等工具
R01 Colin Dueck, [Offshore Balancing: The British Analogy, 1688–1763](https://aei.org/wp-content/uploads/2022/10/Offshore-Balancing-The-British-Analogy-1688%E2%80%931763.pdf), AEI 2022年10月。实际读pp1–3、13、31–32公开文本，截图核pp1/2/3/13。研究报告非同行评审论文，带美国战略政策讨论立场。作者区分重海军、海外利益而反对长期大陆承诺的海权派，以及重大陆联盟、补贴和陆军的前沿均势派；实际成功政策常混合二者。与H02兼容但反驳纯离岸策略始终最优、岛国必然推迟介入的强叙事。党派及领导选择并非地理决定。证据等级B，不以作者政策主张证明因果。
R02 John M. Schuessler, Joshua Shifrinson, David Blagden, [Revisiting Insularity and Expansion: A Theory Note](https://doi.org/10.1017/S153759272100222X), Perspectives on Politics 21(4), 1304–1318 (2023; online 2021)。公开正文摘要、理论段落及美国例证段已读。岛国可能减少本土防御资源压力，并使大陆伙伴更愿接受域外安全提供者；地区存在潜在霸权或竞争大国时，地区国家可能主动邀请介入。不是英国历史数据实证，亦非所有岛国无条件扩张。新增H04/H06/H07可检验中介：本土防御成本、被感知威胁、盟友邀请、对外承诺。地理常量不能解释跨时代政策变化，需条件交互。
R03 Paul Schroeder, [The Transformation of European Politics 1763–1848](https://doi.org/10.1093/oso/9780198221197.001.0001), OUP 1994，出版社摘要：1815和平更多源于制度性政治均衡而非恢复18世纪竞争规则。与Lambert海权及财政恢复解释并列；仅摘要，不称读完全书。H03中多极分布与制度约束分开。
R04 Allen 2011 [EHR](https://doi.org/10.1111/j.1468-0289.2010.00532.x) 出版摘要；Acemoglu, Johnson, Robinson 2005 [AER](https://doi.org/10.1257/0002828054201305) / [NBER WP9378](https://www.nber.org/papers/w9378) 搜索摘要（NBER打开403）：大西洋贸易机会与既有制度互动，非海权必然工业化；S07测税收贡献而非创新。作为H04中介候选，完整跨国识别仍未做。
## B. 新反例E09（附加，不改34节点冻结基线）
1748 亚琛和约：法国在低地的优势与英国海外战果并存，英国归还北美路易斯堡、法国归还马德拉斯，欧洲低地据点亦获归还。Dueck p13将其解释为以海外战果换取欧洲安全，海权派反对。交叉来源：[加拿大政府历史研究](https://www.cirnac.gc.ca/eng/1100100028966/1564584576068)正文L309；[History of Parliament, Robin Eagles 2018](https://historyofparliament.com/2018/12/05/treaty-of-aix-la-chapelle-1748/) L76–84，转录1748-05-13国王演说（CJ xxv.660）将欧洲、自身王国及盟友利益并列，谈及归还征服所得；另记双向归还。该转录非直接查CJ原件；成本与净利润UNKNOWN。不是简单一对一交易或英国完全放弃殖民；说明大陆安全与殖民利益可发生取舍，反驳战争必然扩张领土、殖民收益最大化解释所有政策。保留早期事件基线8，附加节点独立列于此，不以事件数当完备性。
## C. 实际回读复算
- COW blob 97f00d98c201cebd4bef224db13b439c03a1a3a0：588唯一国家年，98年英国7项相对值均1；对每年FRN/GMY/RUS/AUH三个字段相对UK重新归一化并平方求和，缺值规则一致，容差2e-8内0异常（294年字段组含1816军费缺失组）。1913德/英铁钢2.261333，美/英4.084115；CINC德1.271140、美1.950476。只能核派生表自洽，官方v7原始对照NOT_RUN。
- 税表 blob 523e395633261b35cd0716f3324e32aff2c39755：135年127完整，逐机构分类与派生总额检查0异常（整数舍入容差1）；端点54.00896921927023%，十年均值51.89485946562237%；作者原代码NOT_RUN。
- 财政锚点 blob 731e61b34bba41e67d0e85ced916d3177314ccaa：148唯一period/series/measure；1916 120.805281%、1917 116.999235%均已标FAIL_SCOPE_GT100，禁止跨战份额结论。其余非同口径年度国防份额，原Excel未复核。
- 事件表 blob 17bdb86607aefaee605e4776172177365f231e4e：34唯一ID；非完整事件总体。D02是德方政策背景，W02等复合节点，不能称34独立英国决策。
- [FRUS 1947 d31](https://history.state.gov/historicaldocuments/frus1947v05/d31) L9–12：当日英方两照会说经济财政无法持续希土援助；只支持特定退出及美方承接过程，非债息独立挤出。[FRUS 1956 d516](https://history.state.gov/historicaldocuments/frus1955-57v16/d516) L3–6：美国务院未找到11/6通话文件，IMF属财政部职责；没有档案不等于通话不存在，不能断言当日拒贷导致停火。
## D. 修订和验收
H02区分反敌对霸权目标、纯离岸手段、前沿介入与混合；H03区分多极分布与制度性合作；H04地理为条件非充分原因；H05收益转换仍未识别；H06加入国内路线/盟友邀请。H01主动促战在无敌对威胁的强命题仍UNIDENTIFIED。此次新增针对性证据及派生数据自审PASS，非原始数据/独立因果复现；AC06/07 PARTIAL。原Goal/AC不改；PR保持Draft，不合并。
下一步：优先取得真正独立的评审（PR #77 REVIEW_HANDOFF，尤其地理条件与联盟策略、两战私人意图及S07源表），针对其具体反证修订；若尚无独立审查能力或反馈，保留NOT_RUN，不再反复自审刷进度。可推进尚未满足AC的有限跨国对照（#30原报告中葡西荷法地理、资源与工业化），而非扩大下载任务。