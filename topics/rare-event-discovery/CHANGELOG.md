# TOPIC-022 · 变更日志

## 0.4.0 — 2027-01-01 Spritacular 30条TLE跨相机探索
- 发现Spritacular公共Gallery匿名API：521条平台verified观测、563个图像记录、235个观测日期、22个国家代码、86种相机类型。
- 按UTC时间±15分钟、观测坐标≤300km、类别重叠的操作性规则得到343个候选簇；规则仅作去重辅助，非科学事件真值。
- 选取30条不同日期观测：15 Sprite、3 Secondary Jet、3 Gigantic Jet、3 Blue Jet、3 Elve、3 Halo；覆盖21个国家代码、26种相机类型。下载30张压缩图共4,967,109 bytes，仅在Colab分析。
- 红色差p99.9中位数85、红色最大连通域面积中位数1072px；100张ISS067异域控制分别为31.5和88px。高频残差没有明显区分能力。
- 明确30条为类别分层便利样本，ISS067为异域控制；没有同相机夜空负样本，不能估计Precision/Recall。
- 按Spritacular政策不上传或再分发原图；仅归档观测ID、粗粒度元数据、哈希和派生特征。Drive结果子目录7/7独立MD5核验PASS。

## 0.2.2 — 2027-01-01 扩展至16个非 Apollo 事件候选
- 新增8个 NASA Gateway 的 ML LIGHTNING 标签候选，每个配同任务邻帧；累计16个事件帧、64张邻帧、80张图像。
- 标签分层为5个 caption、3个 manual-feature、8个 ML-feature；明确ML tier不是独立人工真值。
- Caption tier 连通域特征 Top-3 5/5；ML tier 连通域 t20 Top-3 6/8；后两者均为标签后探索，不可外推为总体召回。
- ML tier 时序配准 6/8 成功，2个低纹理序列未评分；成功样本 Top-1 2/6、Top-3 4/6。
- 新增5个16事件清单/特征/时序/摘要文件，Drive独立大小与MD5核验5/5 PASS。

## 0.2.1 — 2027-01-01 扩展到8个非 Apollo 事件
- 新增 ISS025-E-11794、ISS040-E-81424、ISS066-E-25062 三个事件序列；累计8个事件帧、32张邻帧、40张图像。
- 分为5个caption tier和3个manual-feature tier。
- Caption tier：高亮连通域面积阈值20 Top-3 5/5；阈值40 Top-1 5/5。属于标签后探索，非盲测，存在过拟合风险。
- 时序正残差：caption tier Top-1 2/5、Top-3 3/5；manual-feature tier Top-3 3/3。
- 新增5个结果文件至Drive，独立大小/MD5核验PASS。

## 0.2.0 — 2027-01-01 Colab 实测与跨任务小样本
- 申请 Colab 新实例并实际运行 Apollo 8 870 张、ISS067 随机 100 张及 3 个 NASA 已标注瞬态事件序列。
- 统一预处理后 Apollo 1%预算候选 18 张、目标命中 0/3；2%预算 78 张、命中 3/3；5%预算 141 张、命中 3/3。阈值已知标签校准，非独立盲测。
- 非 Apollo 正例三张：单帧残差 Top-1 1/3、Top-3 2/3；高亮连通域面积 Top-1 2/3、Top-3 3/3；简单时序正残差 Top-1 0/3、Top-3 1/3。
- ISS067 随机样本单帧地平线假阳性在序列残差排序中从第1降至第4；无标签数据不估计 Recall/Precision。
- 0 次 LLM 调用、0 Token、无 GPU；下载约306.9 MB。Drive 工具包与结果文件共26项独立核验 PASS。
- 固化 label-free 核心代码 v0.1.0；通用未知事件发现仍 UNKNOWN，后续扩充至少30个标注事件并做留任务/留相机测试。

## 0.1.2 — 2027-01-01 数据目录计数冲突与 NASA API 漏项风险
- 发现 Apollo 8 Hasselblad 数量存在来源冲突：March to the Moon 870 张、LPI 70mm Hasselblad Catalog 865 张、ApolloSpace 866 exposures。暂停将 870 作为唯一已核实样本数；下一步按 mission-roll-frame 建逐帧 manifest。
- NASA API 文档说明 frames 仅有人工编目照片，大多数照片未编目并在 nadir 表；多表 return 使用 inner join。必须分开查询 cataloged 与 uncataloged 路径再合并，避免系统性漏掉未编目影像。
- 增加 NASA 1969 Apollo 8 70mm Photo Indices PDF 作为逐帧原始目录交叉核对来源。
- 最新 Colab 仍无可见闲置实例；本轮继续只做数据源与输入清单核验，没有提交计算。

## 0.1.1 — 2027-01-01 跨任务泛化验收
- 根据用户最新要求，明确两阶段设计：Apollo 8 870 张作为编码开发集；同一冻结代码迁移到 NASA Gateway 的非 Apollo 任务影像做跨任务盲测。
- 将目标三帧从 Apollo 开发/调参集隔离，避免已知答案泄漏；锁定代码后才评估目标 Top-K。
- 新增 Q07 与 R08，明确跨任务/跨相机泛化是独立验收项。
- Colab 当前 live 查询未发现可见实例和在途任务；未创建新实例、未提交计算。

## 0.1.2 — 2027-01-01 全档案体量边界
- 根据 About the Scans 的 10,153 Metric 帧 × 约 1.3 GB，以及 4,612 Panoramic 帧 × 8 瓦片 × 约 1.9 GB，估算这两类原始影像合计约 83.3 TB。
- 明确该体量不属于本案例的 Hasselblad 70mm 数据；Apollo 8 870 张 Hasselblad 影像的 raw scan 单文件字节数仍未知。
- 将“相机类型/任务元数据过滤”确立为低成本搜索的首个关键步骤，避免无关多 GB 影像进入下载和视觉计算。

## 0.1.1 — 2027-01-01 数据范围修正
- 新增 March to the Moon 的任务/相机目录：Apollo 8 Hasselblad 500EL 70mm 为 870 张；全局搜索目录显示 25,800 条记录。
- 修正 75 张的范围：它是 Magazine 16/A 胶卷子集，不是 Apollo 8 全任务集合；任务级盲筛选基准改为 870 张。
- 补充 raw scan 与 processed image 区别：Apollo raw scan 采用 Leica DSW700、最高 200 pixels/mm、14-bit；Metric/Panoramic 多 GB 文件体量不能套用于 Hasselblad，后者实际字节数仍待导出。
- 补充原始 NASA 扫描与 ASU 派生图像的许可差异；图像处理实验优先使用 raw scan。
- 本轮仍未下载 870 张，也未运行视觉算法。

## 0.1.0 — 2027-01-01
- 建立研究专题工作区，关联 AI_book #160。
- 初步核实 NASA Gateway 支持 AS08 任务与 Photo ID/帧范围检索；NASA Photos Database API 有元数据、图像文件信息和机器学习特征表。
- 将 Apollo 8 Magazine 16/A 作为最小基准候选；75 张彩色照片数量来自画廊页面，整卷总字节数仍未实测。
- 区分已知事件驱动搜索与盲异常发现；Opus 内部实现、Token 和算力继续标记 UNKNOWN。
- 尚未下载全卷、运行视觉算法或调用模型；所有方法效果保持 HYPOTHESIS / NOT_RUN。
