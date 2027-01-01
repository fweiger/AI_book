# TOPIC-022 · 下一步

## 当前执行状态（2027-01-01）
- Colab live resource 查询返回 `sessions=[]`；最近 720 小时 active jobs 为 0。
- 全局 compute overview 的 Colab 状态为 UNKNOWN；不能据此声称存在空闲实例。
- 本轮未创建新实例、未提交计算、未重启任务；实验仍 NOT_RUN。

## 唯一下一步
获得可见的闲置 Colab 后，先提交 Apollo 8 870 张影像的开发集任务，构建可复现的低成本筛选代码；将 AS08-16-2650/2651/2652 从开发与调参样本中隔离，冻结代码后再做目标排序。随后原样迁移到 NASA Gateway 的非 Apollo 任务影像做跨任务盲测。

## 执行顺序
1. 通过 March to the Moon / NASA Gateway 获取 Apollo 8 Hasselblad 500EL 70mm 的 870 张完整目录；同时核对 Magazine 16/A 75 张子集。
2. 通过 NASA Gateway 获取至少一个非 Apollo 任务的地球摄影目录（优先 ISS），构建独立跨任务测试清单；保留无描述/未编目影像。
3. NASA API 的 frames 只覆盖人工编目照片，nadir 覆盖未编目照片；分别查询两类后合并。不要因多表 inner join 漏掉未编目记录。\n4. 记录每张图的实际字节数、分辨率、raw/processed 状态、许可、下载时间和来源 URL；不要用压缩 JPEG 估算 raw scan。
4. 在 Apollo 8 开发样本（排除目标三帧）上运行 metadata-only 与 cheap-CV 两组基线；冻结算法、参数和版本。
5. 对隔离的三张目标帧做一次排序，记录 Top-1/3/5/10、候选压缩比、误报和资源消耗。
6. 不修改代码/参数，将其应用到非 Apollo 任务数据；按任务/相机分层抽查候选，评估跨任务稳定性。
7. 只有上述低成本路径完成后，才对极少量候选进行选择性模型复核并记录实际 Token。

## 不做
- 不下载 NASA 全库或模拟 PB 级规模。
- 不把 75 张粗估 135 MB 当成实测。
- 不将目标三张参与调参后的检出结果冒充独立盲测。
- 不将 Apollo 8 内部检出结果冒充跨任务泛化。
- 不把已知事件反向检索的结果冒充盲异常发现。
- 不调用大模型逐图检查。
