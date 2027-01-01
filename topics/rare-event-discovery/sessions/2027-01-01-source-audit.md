# 2027-01-01 · 数据源与新闻披露核查

## 起始问题
如何用极少高成本模型调用，在海量数据中筛出极少数小概率事件候选，并把这次 Apollo 8 发现转化为可复现方法。

## 已核实
- 新闻转述称研究者让 Opus 5.6 在公开太空地球影像中寻找核试验迹象；没有披露具体工具链、扫描量、Token、算力、耗时或费用。
- NASA Gateway 任务选择器列出 AS08（1968-12-21 至 1968-12-27），并支持 Mission-Roll-Frame / 帧范围检索。
- NASA Photos Database API 文档列出 frames、images、nadir、mlfeat、mlcoord、captions 等表；可返回时间、位置、相机/焦距、图像路径、尺寸和字节数。API key 免费申请但需邮件申请。
- Apollo Flight Journal 的 Magazine 16/A 索引列出 AS08-16-2581 至 2658 的逐帧记录；目标 2650–2652 连续。
- ApolloSpace Magazine 16/A 页面列出 75 张彩色影像；这不是 NASA 官方整卷字节清单。
- 目标原图为 4400×4600；个别公开文件约 1.84 MB。75 × 1.8 MB ≈ 135 MB 仅为量级估算。

## 关键判断
先用数据目录与元数据发现数据，不把整个影像库送入模型。Apollo 8 Magazine 16/A 是最小可复现基准；需要先取得完整帧清单和真实文件字节数，再运行廉价视觉筛选。新闻没有披露 Claude 的实际搜索实现，不能把我们的复现设计当成其内部流程。

## 方法路径
A. 已知事件驱动：从历史事件记录找候选时间/地点，再查询任务、影像和观测几何。
B. 盲异常发现：对完整影像子集做低成本异常排序，保留无标签影像，避免标签过滤导致漏检。
两条路径分别记录候选压缩率与检出结果。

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
- https://apollospace.com/images/apollo-missions/apollo-8/apollo-8-magazine-16a/
- https://www.iflscience.com/anthropics-ai-looked-at-old-apollo-8-photos-and-may-have-caught-the-moment-china-detonated-a-nuclear-bomb-85546
- https://gizmodo.com/did-ai-just-help-find-a-chinese-nuclear-bomb-test-in-apollo-8-photos-from-1968-2000856729
