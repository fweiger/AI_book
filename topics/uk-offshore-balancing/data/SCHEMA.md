# 数据字典与合并纪律
events-v01.csv：34个有界节点，8 early、6 prewar（含一个德方政策背景D02）、4 wwi、5 interwar、7 wwii、4 postwar。event_id稳定，period是文本精度（年/区间/日），不转换为虚假精确日期；era分组；prior_context为事前约束；action为行为；observed_result为可观察结果；limitation含替代解释、因果缺口；evidence_report为同目录工作包原始出处账，按event_id或日期定位；hypotheses分号连接。意图原文见对应报告，不从行动倒推。节点非独立样本、非完整战争数据库，不计算事件频率或因果概率。
COW：year/cow_state/cow_code/historical_state为国家年主键及历史疆界；*_ratio_uk同年英国为1，CINC是六指标全球份额均值，四大陆国子集HHI非全欧；v6镜像未校官方；缺值留空。
财政：period/series/measure/value/unit/source_id/quality_note为148条分口径记录；日历年公债、财政年PSND、外币负债、储备、援助与费用不得相加；1916/17 FAIL_SCOPE_GT100禁用于份额比较。原始/估计/协议/实付区分。
税收：year、excise/customs三分类，千英镑，名义，原表舍入；indirect_total、trade_total、domestic_total、两份额派生；135年，8年海关缺失，完整项127；不插值，不解释为全部财政或殖民利润。
所有数据以各工作包来源、版本和blob为准。本表非一个完整平衡跨世纪面板，不把分口径数据静默拼接。