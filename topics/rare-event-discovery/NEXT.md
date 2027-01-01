# TOPIC-022 · 下一步

## 唯一下一步
完成 Apollo 8 Hasselblad 500EL 70mm 的 870 张影像清单与实际字节核验，再对完整候选集运行不调用大模型的第一版排序。Magazine 16/A 的 75 张仅作为较小子集。

## 执行顺序
1. 通过 March to the Moon / NASA Gateway 查询 Apollo 8 Hasselblad 500EL 70mm 的 870 张目录；同时查询 AS08-16-2581 至 2658，核对 75 张 Magazine 16/A 子集。
2. 与 ApolloSpace Magazine 16/A 的 75 张清单、NARA 文件 ID、Apollo Flight Journal 逐帧索引对账；确认 870 张与 75 张子集的包含关系。
3. 获取缩略图/预览与 raw scan 元数据，记录每张图的实际字节数、分辨率、处理状态、许可、下载时间和来源 URL；不要用压缩 JPEG 估算 raw scan。
4. 先运行 metadata-only 与 cheap-CV 两组基线；不调用 Opus。
5. 对排名结果做 Top-K 和候选压缩比评估，抽查被淘汰影像；确认召回风险后才进入一次选择性模型实验。

## 不做
- 不下载 NASA 全库或模拟 PB 级规模。
- 不把 75 张粗估 135 MB 当成实测。
- 不把目标三张直接作为训练/调参输入后再宣称盲检成功。
- 不调用大模型逐图检查。
