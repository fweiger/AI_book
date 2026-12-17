# G20-001｜G20峰会外交站位研究（2017—2026）

权威任务：[Issue #115](https://github.com/fweiger/AI_book/issues/115)。关联理论研究：[Issue #113](https://github.com/fweiger/AI_book/issues/113)。本文件为初始研究框架，非已验证结论。

## 研究问题及八个模块

| ID | 模块 | 交付 |
|---|---|---|
| G20-01 | 历史照片索引与结构化站位数据库 | 年度照片版本、文字证据、CSV及字典 |
| G20-02 | 外交礼宾规则 | 当届官方规则、职务/资历/主办身份、例外 |
| G20-03 | 数学分析方法 | 归一化排深、中心距离、东道主邻接 |
| G20-04 | 国家关系变化 | 双边关系的独立公开证据与对照 |
| G20-05 | 群体分布 | 按当年组织成员身份描述空间分布 |
| G20-06 | 东道国安排 | 跨届设计差异与竞争解释 |
| G20-07 | 异常事件 | 线上、取消、缺席、代表替代、补拍 |
| G20-08 | 历史事件验证 | 会晤、声明等独立证据与反例 |

## 数据与证据口径

逐届收集正式领导人合影，不混入配偶或晚宴照片；替代合影独立版本。文字图注或明确公开文字站位说明为身份及位置依据，不依据面部辨认。记录 year, event_date, photo_id, photo_variant, row_front_to_back, position_from_viewer_left, row_size, total_rows, country_or_organization, leader, role, evidence_type, source_url, source_date, verification_status, note。主键为 photo_id + row + position；未知值保留 NA。出席名单不等于站位证据。

历史候选资料入口（待逐页回读，尚非验收数据）：

- 2017：[欧盟影像档案](https://audiovisual.ec.europa.eu/en/media/photo/P-034815)
- 2018：[欧盟影像档案](https://audiovisual.ec.europa.eu/en/media/photo/P-038861)
- 2019：[欧盟影像档案](https://audiovisual.ec.europa.eu/en/media/photo/P-040417)
- 2020：[欧盟影像档案](https://audiovisual.ec.europa.eu/en/media/photo/P-047197)
- 2021：[欧洲理事会峰会照片](https://www.consilium.europa.eu/en/media-galleries/international-summit/2021-10-31-30-g20/)
- 2022—2023：待核实正式或替代场次及原始文字资料。
- 2024：[欧洲理事会峰会照片](https://www.consilium.europa.eu/en/media-galleries/international-summit/2024-11-19-18-g20/)
- 2025：[欧洲理事会峰会照片](https://www.consilium.europa.eu/en/media-galleries/international-summit/2025-11-22-23-g20/)
- 2026：待重新核验原始照片、日期及文字说明，不直接引用未复核站位。

## 数学分析与竞争解释

排深 d=(r-1)/(R-1)，R>1；排内中心距离 c=abs(2*(p-1)/(n-1)-1)，n>1；单排/单人情况单独处理。跨排几何距离仅在有可靠坐标及同尺度校准时计算，不以排内位置假造真实距离。以官方礼宾规则建立可比较基线；观察残差不代表国家实力或外交评价。样本仅十届，避免伪重复、过度拟合及因果外推。若基准不可识别则仅做描述统计。

## 证据状态与下一步

PARTIAL / CAPTION_BASELINE_READY。第一轮已重新读取十年来源，完成2017—2019三届111条完整文字位置及局部站位记录。独立逐条复核、其余年度全排及礼宾规则仍待完成。验收标准以 #115 为准。

- [十年照片场次及证据审计](sources_2017_2026.md)
- [111条完整站位数据 CSV](positions_2017_2019.csv)
- [2020、2021、2024、2026局部文字位置](partial_positions.md)
- [首轮东道主邻接及历史礼宾基准](baseline_analysis_20261217.md)


## 第二轮增量
- [2021候选与2025前排有序文字记录（57条）](positions_2021_2025_partial.csv)：分级保存37条二手候选、20条摄影者图注记录；前排长度未知，禁止当完整年度使用。
- [第二轮礼宾基准与异常解释](protocol_baseline_round2.md)：官方Troika机制与摄影礼宾惯例分离。
- 已修正2017沙特代表职务，2024补充前排位置。完整官方图注年度仍为3届，未完成全部十年数据。

## 2026迈阿密专项研究
- [视觉外交、TRIPP与政策议程的竞争解释](miami_2026_tripp_visual_diplomacy.md)：12月14日合影与15日六国协议的交叉验证；区分正式政策与待证排位动机。

- [第二轮：TRIPP制度、履约阶段与欧亚经济网络竞争解释](miami_2026_tripp_network_round2.md)：补充美亚框架、DFC批准、项目筹备、中哈并行合作与网络权力文献；非完整站位验收。

- [第三轮：外交站位与政策议程对照](miami_2026_agenda_position_round3.md) · [38个国家/组织观察单位矩阵](miami_2026_agenda_position_matrix.csv)：区分宣言支持方、参会、具体站位及商业议程；第九名前排身份与完整礼宾规则仍待核。

- [第四轮：礼宾分层与前排九人证据审计](miami_2026_protocol_baseline_round4.md) · [35人来源候选](miami_2026_clarin_candidate_rows.csv)：历史111条职务分层，2026九/十人冲突、非盟轮值主席候选、资历对照；不视为官方坐标。

- [第五轮：美国历次主办峰会对照及埃及、法国、非盟](us_host_comparison_2008_2009_2026.md)：2008/2009 IMF原始逐排文字及2026竞争解释。

- [第六轮：由视觉外交反向论证美国的大国运作机制](miami_2026_us_statecraft_mechanisms_round6.md)：用户澄清研究重点，TRIPP与美阿科技合作的过程追踪及可证伪命题；不改变原AC。

- [第七轮：美国经济外交组织能力的跨案例比较](miami_2026_us_statecraft_cross_case_round7.md)：TRIPP、美阿科技、洛比托跨政府融资与TPP反例；纠正TRIPP签署日期，区分法律义务和实际履约。

- [第八轮：多边共识与议题型合作网络](miami_2026_us_statecraft_multilevel_round8.md)：美国三届、伦敦与印度G20对照；15方产能声明与Doral差异，区分三层战略能力。

- [第九轮：议题网络与合作—竞争并存](miami_2026_us_statecraft_networks_round9.md) · [52实体×8记录](miami_2026_network_membership_round9.csv) · [28组交叉计算](miami_2026_network_overlap_round9.csv)：Pax Silica、301调查及伙伴自主性；保留11月25日调查截面及12月11日墨西哥更新。
