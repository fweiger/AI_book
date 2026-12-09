# 数据字典与合并纪律
events-v01.csv：34个有界节点，8 early、6 prewar（含一个德方政策背景D02）、4 wwi、5 interwar、7 wwii、4 postwar。event_id稳定，period是文本精度（年/区间/日），不转换为虚假精确日期；era分组；prior_context为事前约束；action为行为；observed_result为可观察结果；limitation含替代解释、因果缺口；evidence_report为同目录工作包原始出处账，按event_id或日期定位；hypotheses分号连接。意图原文见对应报告，不从行动倒推。节点非独立样本、非完整战争数据库，不计算事件频率或因果概率。
COW：year/cow_state/cow_code/historical_state为国家年主键及历史疆界；*_ratio_uk同年英国为1，CINC是六指标全球份额均值，四大陆国子集HHI非全欧；v6镜像未校官方；缺值留空。
财政：period/series/measure/value/unit/source_id/quality_note为148条分口径记录；日历年公债、财政年PSND、外币负债、储备、援助与费用不得相加；1916/17 FAIL_SCOPE_GT100禁用于份额比较。原始/估计/协议/实付区分。
税收：year、excise/customs三分类，千英镑，名义，原表舍入；indirect_total、trade_total、domestic_total、两份额派生；135年，8年海关缺失，完整项127；不插值，不解释为全部财政或殖民利润。
所有数据以各工作包来源、版本和blob为准。本表非一个完整平衡跨世纪面板，不把分口径数据静默拼接。
## WP8新增数据（V0.8–0.9）
- wp8-five-country-fiscal-relative-anchors-20261130.csv：主键 source_table/period_start/period_end/comparator；63行60完整3缺。value/england_value为同表原单位百分数，ratio_to_england=value/england_value无量纲，difference_in_original_percentage_points为百分点差；comparison=ABOVE/EQUAL/BELOW/MISSING；source_blob为#30原转录表blob。Table2人均中央财政收入/年度生活篮子成本（50年分组），Table3中央财政/GDP，两者不拼接；葡萄牙含/不含帝国是同国不同范围，不当独立国家，1750后不能作前置发明解释。
- wp8-war-peace-annual-1703-1818.csv：主键 y，116年；id为原#30 WIN-01–10，phase=war/relative_peace近似历史窗口，非准确战争强度。T/N为S07贸易商品税/海关+消费税（名义千英镑）；lending为BoE A1公共净贷出（名义百万英镑，负值代表净借款）；debt/open为当年/上年末公共债务面值（名义百万英镑）；yield为长期国债年均收益率（百分数）；rev/spend/gdp为A27中央收支及A9历史疆界GDP（名义百万英镑）；growth为同窗相邻年100*ln(T_t/T_{t-1})，窗口首年及缺任一端不算。1811/1815/1816贸易缺；A27/A9仅1700–1799且原缺1749/1798，本表范围外空缺。各账户不可直接对账。
- wp8-war-peace-window-summary-20261130.csv：主键id/phase，16行（10主窗+6汇总）；start/end是组内最早/末年，汇总非连续参战区间；years为样本数，tax_n/trade_growth_n/borrow_n/central_n为各字段有效数；trade_share=100*sum(T)/sum(N)，trade_log_growth为growth均值；borrow_avg=-mean(lending)，deficit_share为lending<0比例（0–1，不是百分数）；annual_debt_change=mean(debt-open)，debt_log_growth=mean(100*ln(debt/open))，yield_avg百分数；central_rev_gdp/central_spend_gdp/central_deficit_gdp按共同完整年累计分子/累计GDP*100。TRIM_BOUNDARIES去当年首尾，增长仍可引用原窗上年；MATCH只限制当年中央财政完整。名义增长不等真实贸易量；不估计战争因果。
## AC01操作定义
权力分布：同年同指标同疆界集份额及HHI，明确全集/子集和分母；不等敌对威胁。战争强度：参战状态与持续时长、真实资源损耗是不同量；本项目只有近似战和窗口与部分财政代理，未构建年度强度，不用战争次数或军费替代伤亡或战损。政策意图：事前可见同期记录与决策者表达，公开辩护、私人意图、后见解释分别分级；行动：条约、补贴拨款/实付、外交承诺、参战等可观察事实，结果另记。主动促战：需要战前主动破坏可行和平且无敌对霸权威胁的证据；利用既有冲突：冲突起源与介入后利益分离；维持多极和平：共同安排与调停证据、并检验其实际效果。战略自主性拆为融资支付、伙伴/退出选择、基地资源、制度议价及战后政治安排，不合成无权重指数。定义层PASS不代表每项测量已完成。

- wp8-external-position-historical-anchors-20261130.csv：255条，主键source_table/period/measure，21空值，GBP_m/USD_m名义；T1名义投资范围1938断点，T2黄金价格1934及统计基础1945断点，T3/T10 1936/1913原表加总异常FAIL，T4经常账户1938分类断点，1952初值；FRUS1944D15预测与当时估计分列，HANSARD1949私人估计及流量分开。严禁跨表相减成NIIP；详见对应报告。

- wp8-uk-alliance-capability-dyad-year-1816-1913.csv：490行，主键year/partner_code；any_coded_year_end及defense/neutrality/nonaggression/entente/asymmetric为年末COW无向义务0/1，alliance_ids以分号连接；*_during_year为年内任一有效区间；lag1_*为上年同国相对英国国力值，6行部分缺失。0非敌对、非无外交关系。
- wp8-uk-alliance-network-summary-1816-1913.csv：98年唯一；uk_*_partners为全球镜像有效关系的不同伙伴数，义务重叠；strongest_continent4_code与cinc_ratio_uk为四大陆国子集最高CINC及对英比；uk_*_with_strongest为对应年末编码，germany_austria_defense及france_russia_defense为年末防御标志，非联盟动员实力。1816左删失、1913截止；原官方ZIP未核、年度生成规则见报告。
