# WP8｜冻结证据多模型反证与财政口径复核
2026-12-01 | AI_book #76 / Draft PR #77 | AC06/07 PARTIAL, AC05补证；协议 V1.2.2@f0e5ccb90c54265dcd07abb9a975c903eb031ccf，rev1不变。基线head 988cacb1588655b20fa4e0a17a4687d7fe487d76，tracker 5ae7edb28346432747fbaf390f5c4ac904de3256；独立PR审稿0。D0：沿原H02/H05/H06反证，不再扩展工业革命前史。#30/#20不改。
## 1. 同题冻结模型试验
前次用户已授权CF模型推理；本次仅使用公开研究摘录，不建服务、不修改配置。三次同题请求，1024输出token上限，目标250英文词、每H判决/证据编号/最强反例/证伪条件及一项最重要原始证据缺口、数值/推断错误。Codex targets 实际返回 worker unavailable，未提交作业。
冻结证据包（同一文本传入三模型）：
E1 Crowe 1907 pp6–7、1713/1815、1870中立、美国相对实力与合作；
E2 FRUS1917 d457 纽约账户1169/685/246/58 USD_m、FRUS1927 d736 170.5/41 GBP_m；
E3 Harrison T1.1/1.3 1938 GDP及前轮五固定情景1.3315/1.2508/1.2023/0.9098/2.2066，FRUS1938 d608/d712、1939 d45；
E4 Postan pp107–109 两国一线飞机存量定义不同、英国现代中队6→26、英德生产1936/38、Hansard国防优先级与借款上限；
E5 FRUS1940 d20、租借双向估计>4非债务、Fed1953证券及英镑负债、Hansard净投资收益、FRUS1947 d24/25/36希土援助、1956流动性、1815债务率与战后扩张对照。各源与边界见[前轮报告](wp8-interwar-coalition-finance-20261201.md)及原WP5/6。
|请求模型|实际结果|终止/用量|
|---|---|---|
|@cf/meta/llama-3.3-70b-instruct-fp8-fast|返回 @cf/meta/llama-3.3-70b-instruct-sd；exit0；完整正文|stop；57.122795 neurons，非账单|
|@cf/qwen/qwen2.5-coder-32b-instruct|UNAVAILABLE: Cloudflare CLI unavailable or timed out; writes may have partially completed|结果/费用UNKNOWN|
|@cf/mistralai/mistral-small-3.1-24b-instruct|同上|结果/费用UNKNOWN|
请求完整率1/3；超时不盲目重试，不称模型已完成。Llama completion ID chatcmpl-76767844-84da-4db9-944f-a85f6d4fd1ca。完整返回正文：
> Here are the 3 rows of review:
> * H02: Supported (E1, E5), strongest counterexample: None, would falsify: Evidence of UK seeking dominant continental power.
> * H05: Partial (E2, E4), strongest counterexample: E3 (GDP calculations), would falsify: Evidence of UK/France achieving strategic benefit without overextension.
> * H06: Supported (E3, E4), strongest counterexample: None, would falsify: Evidence of unlimited resources for UK war effort.
>
> Highest-value missing primary evidence: Detailed records of UK cabinet discussions on strategic decisions regarding European balance of power.
>
> Numerical or inference flaw: E3's GDP calculations (e.g., "without Czech 1.2508") may not accurately reflect military strength or alliances, as noted in the source itself ("Not actual military strength or alliances").
主控裁决：H02/06“无反例”不满足要求；H05用GDP情景作反例不直接针对净收益；H06无限资源证伪条件近乎不可操作；GDP非军力是原包已明示边界，不是发现数值错误。不得把模型文本称独立原文审查。
## 2. 主控实际核原始文献：两种分母改变1917解释
[FRUS 1917 d457](https://history.state.gov/historicaldocuments/frus1917Supp02v01/d457) pp550–553，实际读L20–81。1917/4/1–7/14 英方财政大臣备忘录(c)报财政总支出£825.109m，其中美国筹资贷款£131.245m，复算15.9064%；(e)纽约账户收入$1169m中美国政府贷款$685m，复算58.5971%。两者均真实申报，币种、分母、范围不同，不是同一比例；不可相减为“缺口”。文中(a)英国向其他欧洲盟国提供£193.849m，美国直接提供约£90m（$427m），英方约2.1539倍；法方数值脚注存在另一估计，保留原表口径，英美援助范围不同，不能直接推导净债权。文中(b)强调美方援助当时限定美国境内支出，英国承担多地支付；(f)黄金部分借购自盟国，美元证券处置接近极限；第3段明确提出支付危机（谈判立场，不是客观独立核定的耗尽日期）。结论：英国仍是重要欧洲融资者，同时特定美元支付渠道对美高度依赖；不能把58.6%外推全国战争支出，也不能由15.9%否定美元瓶颈。
## 3. 1927原文包含反向条件预测，不能只截取累计缺口
[FRUS 1927 d736](https://history.state.gov/historicaldocuments/frus1927v02/d736) pp741–742，L25–41：1919/4–1926末累计英方向美支付170.5、对应回款41、缺口129.5 GBP_m（英国外交申报，非独立审计）。同文件第6段1926/27财年回款20.5、对美应付33（覆盖62.12%）；1927/28预计24.75、应付33（覆盖75.00%）；1928/9起Dawes份额及盟债在法国债务协议批准、足额转移等条件下可能覆盖当期对美偿付，但不弥补过往缺口。第7段按5%贴现的全期现值英方仍主张回款不足。美财政部长Mellon对未来回款更乐观，两者属同期争议。以上财年数字分别为英方当时报告/预期，不是后来实现值；不使用未来已知危机反推1927预期。修正：累积错配确有证据；缺口必持续恶化、直接决定绥靖NOT_IDENTIFIED。下一步如独立审稿要求，应比较当时预测、后续实际现金流及国防方案，而非重复旧总额。
## 4. 联盟情景图表回查
[Harrison原书](https://assets.cambridge.org/97805217/85037/excerpt/9780521785037_excerpt.pdf) 实际截图index2/3/9（印刷p3/4/10）。英国284.2、法国185.6、德国351.4（凡尔赛疆界）、奥地利24.2、捷30.3（含苏台德，1937人均GDP）、意大利140.8、苏联359（整数）确认。原五比值复算未发现错误。T1.3原表以1942联盟构成为基准回溯战前资源，1938 Allied/Axis 2.4，不等1938实际联盟；法国资源按年度模型分配，不能认定所有被占经济资源均实际被德国调用。保持前轮固定情景非军力边界。新发现：战前潜在联盟资源与事前可执行承诺必须分别建模，不能以战后联盟成员回填1938年。
## 5. 原假说裁决与退出
H02：有同期反敌对支配意图与政策证据，但1870中立、英美合作要求以威胁与意图而非国力规模作解释，不能证明跨期单一政策函数。H05：1917双层融资依赖、1927累计偿付差额、1940–56支付约束支持机制；1815高债后扩张和1927条件性改善预测是反例/竞争路径，净收益反转唯一时点和因果份额未识别。H06：需检验实际内阁备选方案是否因外汇、财政或盟友可用性而改变；不能将有限资源这一普遍条件当因果识别。更强可检验反例是有充分资源仍因独立政治目标拒绝联盟，或资源受限仍选择同等昂贵承诺。AC05/06/07 PARTIAL；CF独立文本试验PARTIAL，独立来源审稿NOT_RUN。原AC不降低，不声称独立评审。唯一下一步：待真实有来源独立审查（PR #77）或可用独立执行节点，针对战间期内阁具体备选方案与当时支付预测进行审稿；无资源或实质新证据，不反复调用失败工具、不扩展同类资料、不刷进度。
