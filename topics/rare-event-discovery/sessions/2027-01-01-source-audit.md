# 2027-01-01 · 数据源与新闻披露核查

## 起始问题
如何用极少高成本模型调用，在海量数据中筛出极少数小概率事件候选，并把这次 Apollo 8 发现转化为可复现方法。

## 2027-01-01 21:00 继续：数据清单计数与 API 漏项审计
- 实时再次查询 Colab：sessions=[]；active jobs total=0；全局 compute overview 显示 colab=[]。无可见闲置实例，本轮未提交计算。
- March to the Moon Apollo gallery 显示 Apollo 8 Hasselblad 500EL 70mm 为 870 张。
- LPI 70mm Hasselblad Image Catalog 显示 Apollo 8 为 865 张。
- ApolloSpace Apollo 8 页面写 866 exposures（589 B&W + 276 color 的文字相加为 865；七卷页面所列数量也应另行核对）。因此 870/865/866 存在口径/计数冲突，不能直接把 870 作为最终 manifest N。
- ApolloSpace 提供 NASA 1969 Apollo 8 70mm Photo Indices PDF，按胶卷/帧号列出曝光目录，可作为对账基准。
- NASA Photos Database API 文档说明：frames 仅存人工编目照片，大多数照片未编目；未编目记录在 nadir。多表 return 要求各表均有记录，采用 inner join。若 frames 与 images 一次联接，会漏掉无 frames 记录的照片。应分别查询 frames+images 与 nadir+images，再按 mission-roll-frame 合并。
- NASA API images 表提供 directory、filename、width、height、filesize、annotated、cropped；下载 URL 可按文档格式由 directory+filename 组成。API key 免费但需邮件申请。

## 已核实
- March to the Moon Apollo 相机目录显示 Apollo 8 Hasselblad 500EL 70mm 有 870 张影像；全局检索页显示 25,800 条 Mercury/Gemini/Apollo 目录记录。
- 75 张彩色照片只属于 Magazine 16/A 胶卷子集，不能代表 Apollo 8 全任务影像。任务级盲筛选集应为 870 张，75 张用于胶卷级小样本复现。
- About the Scans 说明 Apollo 原始胶片用 Leica DSW700 扫描，最高 200 pixels/mm、14-bit；Metric raw scan 约 1.3GB/帧、Panoramic 约 1.9GB/瓦片且每图 8 瓦片。此类体量不属于 Hasselblad，Hasselblad raw bytes 仍未知。
- 原始 NASA 扫描标为 public domain；ASU processed derivatives 有额外限制。处理实验需记录所用文件的 raw/processed 状态和许可。
- 新闻转述称研究者让 Opus 5.6 在公开太空地球影像中寻找核试验迹象；没有披露具体工具链、扫描量、Token、算力、耗时或费用。
- NASA Gateway 任务选择器列出 AS08（1968-12-21 至 1968-12-27），并支持 Mission-Roll-Frame / 帧范围检索。
- NASA Photos Database API 文档列出 frames、images、nadir、mlfeat、mlcoord、captions 等表；可返回时间、位置、相机/焦距、图像路径、尺寸和字节数。API key 免费申请但需邮件申请。
- Apollo Flight Journal 的 Magazine 16/A 索引列出 AS08-16-2581 至 2658 的逐帧记录；目标 2650–2652 连续。
- ApolloSpace Magazine 16/A 页面列出 75 张彩色影像；这不是 NASA 官方整卷字节清单。
- 目标原图为 4400×4600；个别公开文件约 1.84 MB。75 × 1.8 MB ≈ 135 MB 仅为量级估算。

## 全档案体量边界补充
- About the Scans 页面列出 Metric 10,153 帧、约 1.3 GB/帧；Panoramic 4,612 帧、约 1.9 GB/瓦片且每幅 8 瓦片。按公布数字粗估，两类合计约 83.3 TB（13.2 TB + 70.1 TB），不含 Hasselblad。该估算不等于已核验的下载总量。
- 本案例使用 Hasselblad 500EL 70mm；Apollo 8 任务目录为 870 张。先按任务/相机/胶卷筛选，才不会把 Metric/Panoramic 的无关大文件拉入流程。

## 关键判断
先用数据目录与元数据发现数据，不把整个影像库送入模型。Apollo 8 870 张 Hasselblad 影像是任务级盲筛选基准；Magazine 16/A 的 75 张是更小的胶卷子集。必须先取得完整帧清单和真实 raw 文件字节数，不能用压缩图估算原始影像体量。新闻没有披露 Claude 的实际搜索实现，不能把我们的复现设计当成其内部流程。

## 方法路径
A. 已知事件驱动：从历史事件记录找候选时间/地点，再查询任务、影像和观测几何。
B. 盲异常发现：对完整影像子集做低成本异常排序，保留无标签影像，避免标签过滤导致漏检。
两条路径分别记录候选压缩率与检出结果。

## 2027-01-01 Colab 执行环境核查与跨任务盲测约束
- 读取 Colab 指南后，执行 live resources 查询：sessions=[]，absent_sessions=[]；最近 720 小时 active jobs 查询 total=0。
- 全局 compute overview 返回 Colab=UNKNOWN；不能将其解释为空闲实例。本轮未创建新实例、未提交任务、未重启任务。
- 用户明确：Apollo 8 的 870 张用于第一阶段 coding；不能把 Apollo 8 当成唯一数据域。冻结代码后必须在 NASA Gateway 的非 Apollo 任务（优先 ISS）影像上跨任务盲测。
- 目标三帧从调参数据中隔离；锁定代码/参数后才评估 Top-K。跨任务测试不使用 Apollo 编号、目标帧号、核试验日期/地点作为筛选条件。

## 当前状态
- 数据源核查：PARTIAL
- 完整图像清单/字节数：NOT_RUN
- 传统视觉筛选：NOT_RUN
- 选择性模型推理与 Token 账本：NOT_RUN
- 独立人工/外部验证：PARTIAL（新闻与专家意见仅作背景，不等同于本次复现实验）

## 来源
- https://eol.jsc.nasa.gov/searchphotos/
- https://eol.jsc.nasa.gov/SearchPhotos/PhotosDatabaseAPI/
- https://www.nasa.gov/wp-content/uploads/static/history/afj/ap08fj/pdf/as08-analysis_photography_visual_obs.pdf
- https://www.apollojournals.org/afj/ap08fj/photos/16-a.html
- https://tothemoon.im-ldi.com/gallery/Apollo
- https://tothemoon.im-ldi.com/search?page=249
- https://tothemoon.im-ldi.com/about
- https://apollospace.com/images/apollo-missions/apollo-8/apollo-8-magazine-16a/
- https://www.iflscience.com/anthropics-ai-looked-at-old-apollo-8-photos-and-may-have-caught-the-moment-china-detonated-a-nuclear-bomb-85546
- https://gizmodo.com/did-ai-just-help-find-a-chinese-nuclear-bomb-test-in-apollo-8-photos-from-1968-2000856729
