# TOPIC-022 · 阅读与复现路径

## 第一阶段：原始资料与数据目录
1. NASA Gateway Search Photos：确认 AS08、Photo ID、帧范围检索能力；注意大多数照片未编目，frames 与 nadir 必须分开查询。
2. NASA Photos Database API 文档：核对 frames/images/nadir/mlfeat/mlcoord 字段和下载 URL 规则。
3. NASA Apollo 8 Photography Analysis 与 Apollo Flight Journal：逐帧核对胶卷、序列和任务记录。
4. [March to the Moon Apollo gallery](https://tothemoon.im-ldi.com/gallery/Apollo)：核实 Apollo 8 Hasselblad 500EL 70mm 的 870 张任务级影像目录。
5. [March to the Moon About the Scans](https://tothemoon.im-ldi.com/about)：核实 raw scan 与 processed derivative 的分辨率、位深、体量和许可边界；Metric/Panoramic 粗估约 83.3 TB，不能把这部分体量套到 Hasselblad。
6. ApolloSpace Magazine 16/A 与 LPI Apollo Image Atlas：构建胶卷级 75 张子集清单。

## 第二阶段：算法来源
- 图像质量/曝光归一化、局部对比度、饱和区域与连通域检测。
- 图像配准、连续帧差分、时空聚类。
- 无监督异常检测与视觉 embedding 检索。
- 选择性分类、级联推理、人工复核路由。

## 第三阶段：对照实验
- metadata-only；
- cheap-CV-only；
- metadata + cheap-CV + selective model；
- 可选逐图模型检查作为成本上界，不作为推荐生产方案。

## 来源等级
NASA 官方目录/API/任务报告为原始来源；Apollo Flight Journal 和 ApolloSpace 为辅助索引/整理；新闻是发现过程的二手披露。Claude 内部日志不可得，不以新闻转述推断具体实现。
