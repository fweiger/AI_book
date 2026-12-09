# CF Workers AI 多模型文献线索试验（非独立学术审查）
2026-11-30｜#76 / PR #77｜用户授权调用CF不同模型执行A/B/C/D，试验范围仅公开研究问题、文本推理。基线Tracker blob 7d2c92e00500bf7a7c7500f61ac939640701dd49。四组不同任务，不是同题盲测，不排名模型综合能力；接口只接受prompt和max_output_tokens（上限1024），不提供浏览、文件、执行或GitHub工具，未让模型自行搜索或复现。仅将精简假说与已知文献作为上下文，未提供全仓库证据。
## 实际调用
|组|请求模型|API返回模型/状态|输出上限|报告neurons|终止/结果|
|---|---|---|---:|---:|---|
|A|@cf/meta/llama-3.3-70b-instruct-fp8-fast|@cf/meta/llama-3.3-70b-instruct-sd|1024|155.6564|stop，完整|
|B|@cf/qwen/qwen3.8-27b|同请求|1024|312.9454|length，正文null|
|C|@cf/openai/gpt-oss-120b|同请求|1024|80.7954|length，正文截断在CAB|
|D|@cf/zai-org/glm-4.7-flash|同请求|1024|38.8631|length，正文null|
|B补|@cf/qwen/qwen2.5-coder-32b-instruct|返回未显式提供模型字段|1024|28.8309|完整正文，未返回finish_reason|
|C补|@cf/mistralai/mistral-small-3.1-24b-instruct|@cf/mistralai/mistral-small-3.1-24b-v2|1024|16.7952|stop，完整|
|D补1|@cf/google/gemma-4-26b-a4b-it|@cf/google/gemma-4-26b-a4b-it-external|1024|28.9818|length，正文空|
|D补2|@cf/meta/llama-4-scout-17b-16e-instruct|同请求|512|14.3373|stop，完整|
8次exit_code=0，4次完整正文；首轮1/4完整，后续B/C/D缩短要求至180词/120词补跑。报告neurons合计677.2055（近似，非账单），输入/输出tokens字段被服务遮蔽，实际费用与单模型延迟UNKNOWN。不能用请求返回时间差当推理耗时。不创建CF资源、不修改配置、不启用付费专属模型；推理可能消耗配额或产生费用。
## 结果与主控实际联网书目核验
A Llama：John Darwin, The Empire Project: The Rise and Fall of the British World-System, 1830–1970 (2009)，[Cambridge](https://www.cambridge.org/core/books/the-empire-project/46746325454EED5E53FB34923460740F)；Niall Ferguson, The Cash Nexus (2001)，[馆藏](https://obnb.uk/p8083142-the-cash-nexus-money-and-power-in-the-modern-world-1700-2000)。两部存在，另建议查英美海军竞争的档案（一般搜索词）。比较帝国与欧洲大陆防务资源配置有价值，但无新增量化证据。
B Qwen Coder：Jörg Baten (ed.), A History of the Global Economy: 1500 to the Present (2016)，[DOI](https://doi.org/10.1017/CBO9781316221839)；Broadberry et al. British Economic Growth, 1270–1870 (2015)，[Warwick 数据](https://warwick.ac.uk/fac/soc/economics/research/centres/cage/data/datasets/17-01-22-british_economic_growth_1270_1870/)。后者题名不含模型附加的Sources and Methods，真实数据入口已核，尚未下载、未与#30查重。两者不能仅凭宏观产出证明海军采购的技术溢出。
C Mistral：G.P. Gooch, Before the War: Studies in Diplomacy，馆藏可见[Marshall Foundation](https://library.marshallfoundation.org/portal/Default/en-US/RecordView/Index/17881)，未核其1923具体卷版及模型观点；Paul Kennedy, The Rise and Fall of the Great Powers（模型误报1980，初版1987），[书目](https://books.google.com/books/about/The_Rise_and_Fall_of_the_Great_Powers.html?id=LvkVTPcYwEwC)。没有找到新的1939英国原始授权，不能视为完成C组档案任务。
D Llama4：Alec Cairncross, Home and Foreign Investment, 1870–1913: Studies in Capital Accumulation（模型误报1952，实际1953），[英国国家书目](https://obnb.uk/p8317120-home-and-foreign-investment-1870-1913-studies-in-capital-accumulation)。模型将其解释为战间期美元短缺，时间范围错配；只能作为战前资本积累候选资料，未证实可直接补战后资产数据。模型另报J.E. Gordon, Sterling and British Aid to Europe, 1945–51, EHR 1971，精确题名及卷页搜索未确认，隔离UNVERIFIED，不引用为学术事实。
## 裁决
文本推理调用PASS；完整正文4/8，独立文献候选/反证建议PARTIAL。源检索、资料下载、独立档案核查、代码复现均NOT_RUN（主控仅完成书目及公开入口核实），原AC06/07独立证据审查仍NOT_RUN；无新的已识别因果证据，原AC与H判决不变。优先核对Warwick数据是否为#30已存来源；若继续跨模型研究，主控提供同一冻结来源包、同题短答、限制引文须指向可核页/字段，按完整率、可核率、有效反证、成本评价；要开展真正联网研究，应由主控提供检索/读取工具、按模型需要放宽输出预算，不能以裸推理当Agent。此为试验建议，不授权新增服务、部署或改CF配置。原Issue保持OPEN、PR保持DRAFT。