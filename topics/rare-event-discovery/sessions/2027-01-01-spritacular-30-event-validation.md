# 2027-01-01 · Spritacular 30条TLE跨相机探索

## 数据源与状态
- Spritacular public Gallery API，https://spritacular.org/gallery
- 521条平台状态verified观测、563个图像记录、235个观测日期、22个国家代码、86种相机类型、255条故事说明。
- 类别分配数（可重叠）：Sprite 481、Elve 32、Halo 25、Secondary Jet 9、Gigantic Jet 9、Blue Jet 7。
- 平台verified不是NASA独立科学真值。
- 政策：https://spritacular.org/policy 。研究需致谢项目/贡献者；实质依赖数据库的发表前联系项目团队；原图再分发需单独许可。

## 事件簇与样本
- 操作性聚类：UTC时间±15分钟、观测坐标≤300km、类别至少重叠一项，得到343个候选簇。
- 聚类规则仅辅助去重；部分文本地点与坐标字段不一致，未当作科学真值。
- 30条样本，每个本地日期最多一条，均平台verified且有故事说明：
  - Sprite 15
  - Secondary Jet 3
  - Gigantic Jet 3
  - Blue Jet 3
  - Elve 3
  - Halo 3
- 覆盖30个日期、21个国家代码、26种相机类型。
- 30张压缩图共4,967,109 bytes；仅在Colab内部下载分析，没有上传/再分发图片。

## 特征诊断
对最长边≤1600px的压缩图，保留宽高比，计算灰度高频残差、红/蓝色差、亮度分位数和连通域形状。
- TLE 30样本中位数：红色差p99.9=85；红色最大连通域面积=1072px；高频残差p99.9=57.05；灰度p99.9=185.51。
- ISS067随机100张异域控制：红色差p99.9=31.5；红色最大连通域面积=88px；高频残差p99.9=53.31；灰度p99.9=202.88。
- 130张混合样本排序：红色差Top10/20/30含TLE 10/16/19；红色连通域面积Top10/20/30含TLE 10/16/20；高频残差Top10/20/30含TLE 0/3/7。

## 结论边界
红色差和红色连通域比单纯高频残差更有潜力，但ISS067是不同成像域的异域控制，TLE样本按类别分层挑选，没有同相机夜空负样本，不能估计Precision/Recall或未知事件发现概率。不能将这些特征并入生产工具。

## 归档
Drive：[spritacular_30_event_validation](https://drive.google.com/drive/folders/1nLwEss5RHgArd5dskkaF2wmFPNbU_Mx_)
- 仅包含观测ID、粗粒度元数据、哈希、派生特征与报告，不包含原图、精确坐标或贡献者故事。
- 7个文件独立大小/MD5核验全部PASS。
