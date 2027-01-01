# TOPIC-022 · 大规模数据小概率事件发现：低成本级联检索与选择性推理

- 创建于：2027-01-01
- topic_version：0.2.0；状态：EXPERIMENTAL_PARTIAL（Colab 已完成 Apollo 8 复现与非 Apollo 小样本测试；通用泛化尚未验收）
- 形态：问题驱动研究专题 + 可复现方法试验；不是已验证的通用方法产品。
- 规范研究任务：[AI_book #160](https://github.com/fweiger/AI_book/issues/160)；管理记录：[ #161](https://github.com/fweiger/AI_book/issues/161)。

## 核心问题

**面对 TB/PB 级数据，如何先用低成本数据检索与传统计算缩小搜索空间，再用极少量高成本模型调用发现并验证低概率事件，同时控制漏检？**

本专题以 Apollo 8 三张连续照片中的疑似核试验闪光为案例。目标不是猜测 Claude Opus 5.6 的内部实现，而是用公开数据复现相同发现结果，并测量我们自己的资源成本。

## 当前核心判断（研究假设，不是已验证结论）

采用 coarse-to-fine cascade：

1. 数据源与目录发现：先找到可查询的数据源，不下载整个数据湖。
2. 元数据/时空粗筛：按任务、时间、地理范围、设备、帧序列和已有标签缩小范围。
3. 廉价批量视觉计算：缩略图、亮度分布、局部对比度、异常区域、去重、连续帧变化。
4. 候选事件聚合：将相邻帧、相邻时空位置的异常聚成候选事件。
5. 选择性模型推理：只把少量高排名候选及上下文交给便宜视觉模型；疑难样本才升级 Opus。
6. 独立验证：人工复核、历史事件记录、时空关系、替代解释和反证。
7. 成本审计：记录数据字节、I/O、CPU/GPU、模型调用、Token、费用、人工时间和漏检。

## 必须并行评估的两种搜索路线

- **A：已知事件驱动的反向搜索**。从已知事件记录建立时间/地点候选，再寻找当时可能观测到它的数据。成本低，适合复现已知事件；不能证明发现未知事件。
- **B：盲异常发现**。不依赖事件标签，对明确界定的数据全集做异常排序，保留无标签和未编目数据。它才检验未知小概率事件发现能力。

两条路线不得混用一个 Recall 结果。

## 为什么整个原始档案可能很大，但本案例不需要全量扫描

About the Scans 页面列出的不同相机系统体量差异很大：
- Metric：10,153 帧，约 1.3 GB/帧；
- Panoramic：4,612 帧，约 1.9 GB/瓦片、每幅 8 瓦片；
- 仅这两类按公布数量和单文件/瓦片体量相乘，粗略约 **83.3 TB**（Metric 约 13.2 TB + Panoramic 约 70.1 TB）。这是量级估算，不是下载账单或精确清单；未包含 Hasselblad。
- 全项目约 20,000 张 Hasselblad 照片；Apollo 8 Hasselblad 500EL 70mm 子集为 870 张。Hasselblad raw scan 的单文件大小尚未公开核实。

这说明“整个航天影像库可能很大”是合理的，但本案例的关键不是压缩 83 TB 图像，而是先通过相机/任务/胶卷元数据排除不相关的 Metric、Panoramic 等数据，只对相关的 Hasselblad 影像做筛选。对已知事件路线，事件时间和任务窗口还可进一步缩小范围；盲异常路线则不能使用事件日期作为过滤条件。

## 两阶段实验：Apollo 8 开发集 + 跨任务盲测集

用户明确要求：不能把 Apollo 8 当成唯一数据来源。Apollo 8 只能先用于开发筛选代码，随后必须将冻结的同一套代码迁移到其他太空拍摄地球的任务数据。

### 阶段 A：Apollo 8 编码开发与目标隔离检验
- 开发数据：Apollo 8 Hasselblad 500EL 70mm 的 870 张影像。
- 75 张 Magazine 16/A 只作为快速调试子集，不作为独立泛化测试。
- AS08-16-2650/2651/2652 不作为视觉特征或排序输入；但本轮阈值预算是在知道目标标签后比较的，因此结果是已知目标回测/校准，不是独立盲测。
- 代码与参数冻结后，对三张保留目标做一次排序，报告各自 Top-1/3/5/10、候选压缩率、误报数和资源成本。
- 若开发阶段已经使用过目标帧，必须标记为训练/调参污染，不能再报告为独立盲测结果。

### 阶段 B：跨任务、跨相机盲测
- 数据来源扩展至 NASA Gateway 的其他太空拍摄地球照片，至少包含一个非 Apollo 任务（优先 ISS），并尽可能覆盖不同相机、拍摄时期和影像条件。
- 不能以 Apollo 任务号、AS08 胶卷/帧号、已知核试验日期或地点作为筛选条件；这些只允许在结果锁定后用于事后评估。
- 保留无描述/未编目影像；目录标签只用于分层统计，不可作为唯一候选筛选门槛。
- 跨任务数据必须独立于 Apollo 开发集；报告按任务/相机分层的候选分布和误报。
- 没有人工标注集时，只能报告候选排序、人工复核率和抽样检查结果，不声称未知事件的真实召回率或发现概率。

## Apollo 8 最小基准与真实搜索空间

- [March to the Moon 的 Apollo 相机目录](https://tothemoon.im-ldi.com/gallery/Apollo)列出 Apollo 8 Hasselblad 500EL 70mm 影像 **870 张**；这才是本专题第一阶段的完整任务级盲筛选集。
- 全局检索页显示 **25,800 条目录记录**，覆盖 Mercury、Gemini、Apollo 等任务；这是元数据记录数，不是下载文件数或原始字节量。
- 目标序列：AS08-16-2650、AS08-16-2651、AS08-16-2652。
- ApolloSpace Magazine 16/A 画廊列出 75 张彩色照片，编号范围 2581–2658；这是 870 张 Apollo 8 影像中的一个胶卷子集，不应误认为 Apollo 8 全部影像。
- NASA/JSC 的 About the Scans 说明：全项目约 20,000 张 Hasselblad 照片已扫描；Apollo 原始扫描使用 Leica DSW700，最高约 200 pixels/mm、14-bit A/D。Metric 原始扫描约 1.3 GB/帧，Panoramic 为约 1.9 GB/瓦片且每图 8 瓦片；这些是不同相机系统，不能套用到 Hasselblad。
- Hasselblad 原始扫描的逐文件字节数尚未从目录导出。网上约 1.84 MB 的 4400×4600 图像属于公开派生/压缩文件，不可用来估算原始扫描容量。
- NASA/JSC 原始扫描被说明为 public domain；ASU 派生/处理图像另有使用限制。需要进行图像处理时优先取得 raw scan，并记录具体文件类型与许可。
- NASA Gateway 可选 AS08 任务并支持 Mission-Roll-Frame / 帧范围检索；NASA Photos Database API 文档公开 frames、images、nadir、mlfeat、mlcoord 等表。
- 实验顺序：先对 870 张 Apollo 8 Hasselblad 影像做 metadata-only 与低分辨率 cheap-CV 盲排序；75 张 Magazine 16/A 用作第二个更小的胶卷级复现集；最后放大到全 Apollo 约 20,000 张 Hasselblad 影像。
- 不能因为目标三帧已知就只筛这三张；Top-K 必须在完整 870 张任务级集合上计算。

## 数据源入口

- [NASA Gateway 宇航员地球摄影检索](https://eol.jsc.nasa.gov/searchphotos/)：AS08 任务、Photo ID 与帧范围检索。
- [NASA Photos Database API](https://eol.jsc.nasa.gov/SearchPhotos/PhotosDatabaseAPI/)：元数据、图像文件路径/尺寸/字节数、已有 ML 特征和坐标字段。API key 免费申请但需邮件申请。重要限制：NASA 文档说明大多数照片尚未人工编目；frames 只包含已编目照片，nadir 包含未编目照片。多表 return 会做 inner join，必须分别查询 frames/images 与 nadir/images 后按 mission-roll-frame 合并，否则会漏掉未编目照片。
- [NASA Apollo 8 摄影分析报告](https://www.nasa.gov/wp-content/uploads/static/history/afj/ap08fj/pdf/as08-analysis_photography_visual_obs.pdf)：官方胶卷/帧号及摄影记录。
- [Apollo Flight Journal Magazine 16/A 索引](https://www.apollojournals.org/afj/ap08fj/photos/16-a.html)：逐帧目录。
- [March to the Moon — Apollo 相机/任务目录](https://tothemoon.im-ldi.com/gallery/Apollo)：Apollo 8 Hasselblad 500EL 70mm 页面计数 870 张；与 LPI 865、ApolloSpace 866 exposures 不一致，必须先逐帧对账。
- [March to the Moon — 全局影像检索](https://tothemoon.im-ldi.com/search?page=249)：全局目录分页，显示 25,800 条记录。
- [March to the Moon — 原始胶片扫描说明与许可](https://tothemoon.im-ldi.com/about)：扫描设备、分辨率、位深、原始文件体量边界及使用政策。
- [ApolloSpace Magazine 16/A 图像集](https://apollospace.com/images/apollo-missions/apollo-8/apollo-8-magazine-16a/)：目标 75 张彩色照片的胶卷级子集。
- [LPI Apollo Image Atlas：EARTH 检索](https://www.lpi.usra.edu/resources/apollo/search/descrip/?search=earth&startrow=141)：历史影像描述索引。
- [原始研究者公开说明的新闻转述](https://www.iflscience.com/anthropics-ai-looked-at-old-apollo-8-photos-and-may-have-caught-the-moment-china-detonated-a-nuclear-bomb-85546)：仅披露其要求 Opus 搜索太空地球影像中的核试验迹象；没有 Token/算力/工具链数据。

## 数据清单计数冲突与 API 查询注意事项

- March to the Moon Apollo 8 Hasselblad 500EL 页面计数 870。
- LPI 70mm Hasselblad Catalog 的 Apollo 8 计数 865。
- ApolloSpace Apollo 8 页面写总计 866 exposures，并列出 7 卷（卷页计数之和需另行核算）。
- NASA 1969 Apollo 8 70mm Photo Indices PDF 是按胶卷/帧号列出的原始目录，可作为逐帧核对依据。
- 三种数字可能来自影像条目、曝光数、目录收录范围或缺帧/重复/派生文件差异；目前不推测原因。建立 manifest 时以唯一 mission-roll-frame 为主键，逐源保留存在/缺失状态与 URL，再确定实际样本 N。
- NASA Gateway API 明确说明 frames 只含人工编目照片，大多数照片未编目并存于 nadir 表；return 跨多表时要求每张照片在所有 return 表都有记录（inner join）。所以不能把 frames+images 一次联接当成完整宇航员影像全集；必须分别取 cataloged 与 uncataloged 两条路径，再按 mission-roll-frame 去重合并。

## 2027-01-01 Colab 实测结果（RUN-20270101-211410）

### 执行环境与数据
- Colab 会话：`rare-event-20270101-211410`；CPU 2 核、RAM 12,975 MiB、GPU 无。
- Apollo 8：870 张目录缩略图，全部取得；缩略图总量 11,797,296 bytes。
- ISS067：随机 100 张（50 cataloged with center point、48 not cataloged、2 ML cataloged）；保留未编目影像。
- 非 Apollo 已知事件：ISS036-E-22863、ISS044-E-45215、ISS071-E-234765 三张事件照片，每张配前后各两帧，合计 15 张。
- 本轮累计下载约 306,896,498 bytes（约 292.7 MiB）；模型调用 0，Token 0，GPU 未使用。

### A. Apollo 8：统一预处理后的候选预算
统一将图片 contain/pad 到 100×113，转亮度灰度，Pillow GaussianBlur radius=2，计算局部高频残差 p99.9；保留阈值并列种子，再按同一 mission-roll 前后各两帧扩展。

| 名义种子预算 | 实际种子（含并列） | 最终候选 | 候选比例 | 已知目标命中 |
|---:|---:|---:|---:|---:|
| 1%（9） | 9 | 18 | 2.07% | 0/3 |
| 2%（18） | 28 | 78 | 8.97% | 3/3 |
| 5%（44） | 56 | 141 | 16.21% | 3/3 |

之前未统一补边/缩放的 69/870、3/3 结果不能当成稳定通用结果。统一预处理后 1%预算漏掉全部目标；2%预算才经邻帧扩展找回三张。2%是已知标签条件下的探索性校准点，不是独立盲测召回。

### B. 非 Apollo 已知事件小样本
NASA 公开说明提供三个正例：ISS036-E-22863（闪电）、ISS044-E-45215（闪电）、ISS071-E-234765（red sprite/TLE），每个配四张同序列邻帧对照。

| 方法 | 三个正例在各自五帧组中的排名 | Top-1 | Top-3 |
|---|---|---:|---:|
| 单帧局部残差 p99.9 | 4、1、5 | 1/3 | 2/3 |
| 局部残差阈值 20、高亮连通域面积 >1000 px | 2、1、1 | 2/3 | 3/3 |
| SIFT/RANSAC 配准 + 光度校正 + 邻帧中值背景正残差 | 4、3、5 | 0/3 | 1/3 |

高亮连通域特征在这三个小样本中更好，但正例只有三个，不能外推为通用性能。简单时序残差并未稳定提高正例排序。

### C. 随机 ISS067 未知样本与假阳性
100 张随机样本中，单帧局部异常最高的是未编目照片 ISS067-E-358212。接触表显示同序列存在持续地球边缘/地平线高亮；序列残差将 358212 降到五帧组第 4 位。它是一个背景结构假阳性案例。随机样本没有事件标签，Precision/Recall 不可估计。

### D. 结论边界
- 低成本算法能把 Apollo 已知目标纳入较小候选集，但筛选预算从 1% 增至 2% 才命中；阈值是看过已知标签后校准。
- 跨任务已知事件测试显示高亮连通域特征有潜力，但样本量不足；跨相机、曝光和图像内容的域差异明显。
- 简单时序差分对稳定地平线假阳性有抑制迹象，但在已知正例上表现不佳。
- 目前不能声称已建立可靠的未知事件发现概率，也没有证明 2% 是最优成本点。
- Opus 实际内部检索路径、Token、算力仍 UNKNOWN；本轮自建管线 0 次 LLM 调用、0 Token。

完整报告、manifest、特征表、候选清单、序列诊断、代码与成本账本已回存 Drive：
[AI_Tools/rare-event-discovery/v0.1.0](https://drive.google.com/drive/folders/1q-3YMde296XKe36G9gtFuXGSiKRVAB3U)；
[AI_Results/AI_BOOK-160/RARE-EVENT-DISCOVERY/RUN-20270101-211410](https://drive.google.com/drive/folders/1W1EmaED2m8dsAEZfC8BeThXWd65X9zHi)。

## 2027-01-01 扩展至16个非 Apollo 事件候选（80张序列图像）

在 8 个事件样本基础上，新增 8 个 NASA Gateway 的 ML LIGHTNING 标签候选，当前共 16 个事件帧、64 张邻帧、80 张图像：
- Caption tier：5 个，有明确 NASA caption。
- Manual-feature tier：3 个，NASA 人工 Features 字段，无描述性 caption。
- ML-feature tier：8 个，NASA 的机器学习特征标签，不是独立人工真值。

### 每个事件所在五帧组内排序

| Tier | 事件数 | 局部残差 p99.9 Top-1 / Top-3 | 连通域 t20 Top-1 / Top-3 | 连通域 t40 Top-1 / Top-3 |
|---|---:|---:|---:|---:|
| Caption | 5 | 1/5 / 3/5 | 4/5 / 5/5 | 5/5 / 5/5 |
| Manual-feature | 3 | 1/3 / 2/3 | 1/3 / 2/3 | 1/3 / 1/3 |
| ML-feature | 8 | 1/8 / 2/8 | 6/8 / 6/8 | 6/8 / 6/8 |

时序残差在小图统一到 320×214 后：caption tier Top-1 2/5、Top-3 3/5；manual-feature tier Top-1 0/3、Top-3 3/3；ML-feature tier 6 个可配准样本 Top-1 2/6、Top-3 4/6，另有 2 个配准失败未计作负例。

**证据边界：** ML-feature 标签来自 NASA 自身机器学习，不能当作独立人工真值；manual-feature 证据弱于 caption；所有特征/阈值仍为标签后探索，非预注册盲测。阈值40的 caption tier 5/5 Top-1 可能严重过拟合。邻帧不保证严格无事件。不能外推为跨任务总体 Recall。

16事件的来源清单、特征表、时序表和摘要已归档至 [Drive RUN-20270101-211410](https://drive.google.com/drive/folders/1W1EmaED2m8dsAEZfC8BeThXWd65X9zHi)，新增5个文件独立MD5核验 PASS。

## 2027-01-01 非 Apollo 事件候选扩展至16个

在 8 个事件样本基础上，又增加 8 个 NASA Gateway 的 ML LIGHTNING 标签候选。当前共 16 个事件帧、64 张邻帧、80 张图像：
- Caption tier：5 个，有明确 NASA caption。
- Manual-feature tier：3 个，NASA 人工 Features 字段。
- ML-feature tier：8 个，NASA 的机器学习特征标签，不是独立人工真值。

每个事件在五帧组内的单帧排名：
| Tier | 事件数 | 局部残差 Top-1 / Top-3 | 连通域 t20 Top-1 / Top-3 | 连通域 t40 Top-1 / Top-3 |
|---|---:|---:|---:|---:|
| Caption | 5 | 1/5 / 3/5 | 4/5 / 5/5 | 5/5 / 5/5 |
| Manual-feature | 3 | 1/3 / 2/3 | 1/3 / 2/3 | 1/3 / 1/3 |
| ML-feature | 8 | 1/8 / 2/8 | 6/8 / 6/8 | 6/8 / 6/8 |

时序残差：Caption tier Top-1 2/5、Top-3 3/5；Manual-feature tier Top-1 0/3、Top-3 3/3；ML-feature tier 6 个成功配准样本 Top-1 2/6、Top-3 4/6，另有 2 个配准失败。

**证据限制：** ML-feature 标签由 NASA 自身机器学习生成，不是独立人工真值；manual-feature 无描述性 caption；特征/阈值均为标签后探索，非预注册盲测。阈值40的 caption tier 5/5 Top-1 可能过拟合。邻帧不保证严格无事件。不能外推为通用召回率。

16事件的清单、特征表、时序表和摘要已归档在 [Drive RUN-20270101-211410](https://drive.google.com/drive/folders/1W1EmaED2m8dsAEZfC8BeThXWd65X9zHi)。

## 2027-01-01 · Spritacular 平台验证 TLE 样本扩展

### 数据源
发现并使用 [Spritacular 公共 Gallery](https://spritacular.org/gallery) 的公开观测目录。项目政策：[Spritacular Policy](https://spritacular.org/policy)。匿名 Gallery 本轮返回 521 条平台状态为 `verified` 的观测记录、563 个图像记录，覆盖 235 个观测日期、22 个国家代码、86 种相机类型和 255 条故事说明。类别分配数（类别可重叠）：Sprite 481、Elve 32、Halo 25、Secondary Jet 9、Gigantic Jet 9、Blue Jet 7。

**证据口径：** `verified` 是平台审核状态，不等同于 NASA 独立科学真值或完整人工标注。不得把平台状态升级成“科学家确认”。Spritacular 政策要求研究致谢项目和贡献者；实质依赖数据库的研究在发表前应联系项目团队；图片再分发需要单独许可。本轮仅在 Colab 内分析压缩图，未把图片上传 Drive/GitHub，也未再分发图片；归档不含贡献者身份、故事原文或精确坐标。

### 事件去重与30条样本
按 UTC 时间差不超过 15 分钟、观测坐标距离不超过 300 km、类别至少重叠一项，得到 343 个操作性候选簇。该聚类规则只用于去重辅助，不是科学事件身份判定；部分可读地点文本与坐标字段存在不一致，位置字段需要后续核验。

从不同候选簇中选取 30 条平台 verified 观测，每个本地日期最多一条，全部带故事说明：
- Sprite 15
- Secondary Jet 3
- Gigantic Jet 3
- Blue Jet 3
- Elve 3
- Halo 3

覆盖 30 个不同日期、21 个国家代码、26 种相机类型。30 张压缩图合计 4,967,109 bytes（约 4.74 MiB）。样本是按类别分层的便利样本，不是随机抽样，不能估计总体类别先验。

### 低成本视觉特征诊断
对压缩图保留宽高比、最长边限制 1600 px，提取灰度高频残差、红/蓝色差、亮度分位数和连通域面积/形状。

| 特征中位数 | Spritacular 30 TLE | ISS067 随机100张异域控制 |
|---|---:|---:|
| 红色差 p99.9 | 85.0 | 31.5 |
| 红色最大连通域面积 | 1,072 px | 88 px |
| 高频残差 p99.9 | 57.05 | 53.31 |
| 灰度 p99.9 | 185.51 | 202.88 |

130 张混合样本内的排序诊断：
- 红色差 p99.9 Top-10：10 张 TLE；Top-20：16 张；Top-30：19 张。
- 红色连通域面积 Top-10：10 张 TLE；Top-20：16 张；Top-30：20 张。
- 高频残差 p99.9 Top-10：0 张 TLE；Top-20：3 张；Top-30：7 张。

### 解释边界
- 红色差和红色连通域在这批样本中呈现更强信号，值得继续验证；单纯亮度/高频残差不稳定。
- ISS067 控制图是太空拍摄地球照片，与地面夜空相机存在显著域差异，不是同相机负样本。
- TLE 样本按类别挑选，且阈值/特征是探索性对比，不是预注册盲测；不能报告 Precision、Recall 或未知事件发现概率。
- 匿名 Gallery API 未向本轮访问提供未验证观测；未获得同相机夜空负样本。

结果归档：[Drive Spritacular 30-event validation](https://drive.google.com/drive/folders/1nLwEss5RHgArd5dskkaF2wmFPNbU_Mx_)。归档只有观测 ID、粗粒度元数据、哈希和派生特征，不含图片文件。

## 当前证据边界

- Opus 5.6 实际 Token、调用次数、扫描图片数、GPU/CPU、耗时、费用：UNKNOWN。
- Claude 的内部搜索路径：UNKNOWN；不把我们的算法设计写成作者真实实现。
- Apollo 8 870 张 Hasselblad 影像的完整文件清单、raw scan 字节数：NOT_RUN；Magazine 16/A 的 75 张是其子集。
- Apollo 8 传统视觉候选筛选：PARTIAL（870 张已运行；统一预处理 2%预算命中 3/3，1%预算 0/3）。
- 非 Apollo 已知事件小样本：PARTIAL（3 个正例、12 个邻帧对照；不能估计通用召回率）。
- 随机 ISS067 未知样本：PARTIAL（100 张，无正例标签；仅识别并分析假阳性）。
- 选择性模型调用：NOT_RUN（本轮 0 次调用、0 Token）。
- 通用未知事件发现概率：UNKNOWN。

## 工作入口

- [研究问题](questions.md) · [候选主张](claims.md) · [知识地图](knowledge-map.md) · [阅读路径](reading-path.md)
- [研究下一步](NEXT.md) · [对话/研究记录](sessions/README.md) · [变更日志](CHANGELOG.md)
- 详细 Goal、Scope、AC 和执行合同见 [Issue #160](https://github.com/fweiger/AI_book/issues/160)。


## 2027-01-01 非 Apollo 事件样本扩展

在此前 3 个事件样本基础上，新增 ISS025-E-11794、ISS040-E-81424、ISS066-E-25062。累计 8 个事件帧、32 张同卷邻帧、40 张图像：
- Caption tier 5 个：ISS036-E-22863、ISS040-E-81424、ISS044-E-45215、ISS066-E-25062、ISS071-E-234765。
- Manual-feature tier 3 个：ISS006-E-32170、ISS025-E-11794、ISS030-E-265035；来自 NASA Gateway Features 字段，无描述性 caption。

每组五帧内排名：
| 方法 | Caption Top-1 | Caption Top-3 | Manual-feature Top-1 | Manual-feature Top-3 |
|---|---:|---:|---:|---:|
| 单帧局部残差 p99.9 | 1/5 | 3/5 | 1/3 | 2/3 |
| 高亮连通域面积（阈值20、组件>1000px） | 4/5 | 5/5 | 1/3 | 2/3 |
| 高亮连通域面积（阈值40、组件>1000px） | 5/5 | 5/5 | 1/3 | 1/3 |
| 序列正残差 | 2/5 | 3/5 | 0/3 | 3/3 |

以上特征和阈值均为观察标签后的探索性比较，非预注册盲测；阈值40的5/5尤其可能过拟合。邻帧不保证绝对无事件，不能作为严格负例。真实未知事件召回率仍 UNKNOWN。

新增数据及报告已归档至 [Drive RUN-20270101-211410](https://drive.google.com/drive/folders/1W1EmaED2m8dsAEZfC8BeThXWd65X9zHi)，5个新增文件独立 MD5 核验 PASS。
