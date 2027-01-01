# 2027-01-01 · Colab 实测与跨任务小样本

## 目标
在低 Token 成本约束下，实际运行 Apollo 8 低成本图像筛选，并用非 Apollo 的 NASA 已知瞬态事件照片检验迁移能力。

## Colab 环境
- Session：`rare-event-20270101-211410`
- Runtime：2 CPU、12,975 MiB RAM、无 GPU
- LLM 调用：0；Token：0
- 初始数据和候选下载 + 已知事件序列下载：约 306,896,498 bytes
- 主流水线 12.422 秒；其他小样本任务单独计时，未汇总成总 CPU 时间。

## Apollo 8 结果
统一预处理：contain/pad 100×113、灰度亮度、Pillow GaussianBlur radius=2、局部残差 p99.9；保留阈值并列，再扩展同卷前后各两帧。

| 名义种子预算 | 含并列种子 | 最终候选 | 目标命中 |
|---:|---:|---:|---:|
| 1% | 9 | 18 | 0/3 |
| 2% | 28 | 78 | 3/3 |
| 5% | 56 | 141 | 3/3 |

阈值预算在已知 Apollo 目标条件下校准，因此不是独立盲测。原始未统一预处理的 69/870 结果不再作为标准性能口径。

## 非 Apollo 已知事件测试
3 个 NASA 已知事件帧，每个加同卷前后各两帧：
- ISS036-E-22863：Lightning。
- ISS044-E-45215：Lightning。
- ISS071-E-234765：Red Sprite / TLE。

| 方法 | 正例五帧组排名 | Top-1 | Top-3 |
|---|---|---:|---:|
| 单帧局部残差 p99.9 | 4、1、5 | 1/3 | 2/3 |
| 高亮连通域面积（残差阈值20、组件>1000px） | 2、1、1 | 2/3 | 3/3 |
| 序列正残差（SIFT/RANSAC + 光度校正 + 邻帧中值） | 4、3、5 | 0/3 | 1/3 |

样本仅3个正例，属于探索性对照，不能估计通用召回率。

## 随机 ISS067
- 随机 100 张：50 cataloged with center point、48 not cataloged、2 ML cataloged。
- 单帧最高异常：ISS067-E-358212。
- 接触表和序列复核显示持续地球边缘/地平线高亮；序列正残差排名将其降至第4。无正例标签，Precision/Recall 不可估计。

## Apollo 连续帧诊断
SIFT/RANSAC 配准、光度校正和邻帧中值背景正残差的五帧组排名：
- 2650：第4
- 2651：第3
- 2652：第2
- 相邻非目标 2653：第1
说明简单时序残差仍不能稳定区分真实瞬态与相机/地表变化。

## 成本与持久化
- 0 次 LLM 调用、0 Token、无 GPU。
- Drive 工具包 3/3、结果文件 23/23 独立查询 MD5 核验通过；核心 Python 文件独立下载后 SHA256 完全一致。
- 工具包：[AI_Tools/rare-event-discovery/v0.1.0](https://drive.google.com/drive/folders/1q-3YMde296XKe36G9gtFuXGSiKRVAB3U)
- 结果：[AI_Results/AI_BOOK-160/RARE-EVENT-DISCOVERY/RUN-20270101-211410](https://drive.google.com/drive/folders/1W1EmaED2m8dsAEZfC8BeThXWd65X9zHi)

## 结论
低成本预筛选能找回 Apollo 已知目标，但需要 2%预算；非 Apollo 三例表明高亮连通域特征值得继续研究，简单时序残差暂时不可靠。未知事件发现概率仍 UNKNOWN，选择性模型调用 NOT_RUN。
