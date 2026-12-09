# R6｜Q06 公开模型能力前沿增长检验（2026-12-03）

关联 [#78](https://github.com/fweiger/AI_book/issues/78) 与 [Q06候选讨论](https://github.com/fweiger/AI_book/issues/78#issuecomment-7362704429)。本轮推进 AC01/02/04/05，目标 D0，原 revision 2 WHY-only。结论为描述性证据，不是训练效率或降速动机的因果识别。

## 数据与方法
- 来源 Epoch AI，ECI，CC BY；官方 https://epoch.ai/eci ，文档 https://epoch.ai/data/eci-documentation 。官方12-02更新下载入口已定位，但直接 CSV 未取得。实际取数为 https://github.com/tecunningham/eci-benchmark-logodds/blob/main/data/epoch/eci_scores.csv ，blob `97de96e02e38dca5cbd71b8514327844e154cae6`；镜像具体抓取日未确认，最晚样本发布日期 2026-11-17。不能冒充官方12-02快照。
- CSV共 257 条模型记录；OpenAI 46、Anthropic 27。73条目标记录无重复 lab/model、无非法日期/评分，CSV无字段数错误。起止2023-03至2026-11与2023-07至2026-11，共同41月；1–2月及Anthropic 3–6月缺失保留NA。
- 固定一份评分表，按提供者日期，取截至每月最高ECI（公开发行前沿）；没有新增前沿时持有前值，不代表内部研发停滞。指数以 Claude 3.5 Sonnet=130、GPT-5=150 标定，非IQ或百分比能力。日期以源为准，未逐一复核所有真实公开发布日。回顾式评分会随数据修订，非PIT预测。不能把月度重复持值当独立观测，不能据此虚构显著性。
- 3/6/12个月端点差、前后相邻等长窗口；固定8–11月不同截止点。线性OLS斜率以k+1个月末点对0..k的回归系数，只作描述。

## 月度全量输出
| 月份 | OpenAI | 当月末前沿模型 | 当月新增入样模型数 | Anthropic | 当月末前沿模型 | 当月新增入样模型数 |
|---|---:|---|---:|---:|---|---:|
| 2023-01 | NA | NA | 0 | NA | NA | 0 |
| 2023-02 | NA | NA | 0 | NA | NA | 0 |
| 2023-03 | 121.58 | GPT-4 (Mar 2023) | 1 | NA | NA | 0 |
| 2023-04 | 121.58 | GPT-4 (Mar 2023) | 0 | NA | NA | 0 |
| 2023-05 | 121.58 | GPT-4 (Mar 2023) | 0 | NA | NA | 0 |
| 2023-06 | 121.58 | GPT-4 (Mar 2023) | 2 | NA | NA | 0 |
| 2023-07 | 121.58 | GPT-4 (Mar 2023) | 0 | 117.12 | Claude 2 | 1 |
| 2023-08 | 121.58 | GPT-4 (Mar 2023) | 0 | 117.12 | Claude 2 | 1 |
| 2023-09 | 121.58 | GPT-4 (Mar 2023) | 0 | 117.12 | Claude 2 | 0 |
| 2023-10 | 121.58 | GPT-4 (Mar 2023) | 0 | 117.12 | Claude 2 | 0 |
| 2023-11 | 121.58 | GPT-4 (Mar 2023) | 1 | 117.12 | Claude 2 | 0 |
| 2023-12 | 121.58 | GPT-4 (Mar 2023) | 0 | 117.12 | Claude 2 | 0 |
| 2024-01 | 124.75 | GPT-4 Turbo (Nov 2023) | 2 | 117.12 | Claude 2 | 0 |
| 2024-02 | 124.75 | GPT-4 Turbo (Nov 2023) | 0 | 125.58 | Claude 3 Opus | 2 |
| 2024-03 | 124.75 | GPT-4 Turbo (Nov 2023) | 0 | 125.58 | Claude 3 Opus | 1 |
| 2024-04 | 125.82 | GPT-4 Turbo (Apr 2024) | 1 | 125.58 | Claude 3 Opus | 0 |
| 2024-05 | 128.13 | GPT-4o (May 2024) | 1 | 125.58 | Claude 3 Opus | 0 |
| 2024-06 | 128.13 | GPT-4o (May 2024) | 0 | 130.00 | Claude 3.5 Sonnet | 1 |
| 2024-07 | 128.13 | GPT-4o (May 2024) | 1 | 130.00 | Claude 3.5 Sonnet | 0 |
| 2024-08 | 128.13 | GPT-4o (May 2024) | 1 | 130.00 | Claude 3.5 Sonnet | 0 |
| 2024-09 | 135.28 | o1-mini | 2 | 130.00 | Claude 3.5 Sonnet | 0 |
| 2024-10 | 135.28 | o1-mini | 0 | 133.34 | Claude 3.5 Sonnet (October 2024) | 2 |
| 2024-11 | 135.28 | o1-mini | 1 | 133.34 | Claude 3.5 Sonnet (October 2024) | 0 |
| 2024-12 | 141.18 | o1 | 1 | 133.34 | Claude 3.5 Sonnet (October 2024) | 0 |
| 2025-01 | 141.18 | o1 | 1 | 133.34 | Claude 3.5 Sonnet (October 2024) | 0 |
| 2025-02 | 141.18 | o1 | 1 | 141.05 | Claude 3.7 Sonnet | 1 |
| 2025-03 | 141.18 | o1 | 0 | 141.05 | Claude 3.7 Sonnet | 0 |
| 2025-04 | 147.05 | o3 | 5 | 141.05 | Claude 3.7 Sonnet | 0 |
| 2025-05 | 147.05 | o3 | 0 | 142.88 | Claude Opus 4 | 2 |
| 2025-06 | 147.46 | o3-pro | 1 | 142.88 | Claude Opus 4 | 0 |
| 2025-07 | 147.46 | o3-pro | 0 | 142.88 | Claude Opus 4 | 0 |
| 2025-08 | 150.00 | GPT-5 | 5 | 144.77 | Claude Opus 4.1 | 1 |
| 2025-09 | 150.00 | GPT-5 | 0 | 147.59 | Claude Sonnet 4.5 | 1 |
| 2025-10 | 151.27 | GPT-5 Pro | 1 | 147.59 | Claude Sonnet 4.5 | 1 |
| 2025-11 | 151.27 | GPT-5 Pro | 1 | 151.88 | Claude Opus 4.5 | 1 |
| 2025-12 | 157.31 | GPT-5.2 Pro | 2 | 151.88 | Claude Opus 4.5 | 0 |
| 2026-01 | 157.31 | GPT-5.2 Pro | 0 | 151.88 | Claude Opus 4.5 | 0 |
| 2026-02 | 157.31 | GPT-5.2 Pro | 0 | 156.35 | Claude Opus 4.6 | 2 |
| 2026-03 | 160.32 | GPT-5.4 Pro | 4 | 156.35 | Claude Opus 4.6 | 0 |
| 2026-04 | 162.77 | GPT-5.5 Pro | 2 | 157.50 | Claude Opus 4.7 | 1 |
| 2026-05 | 162.77 | GPT-5.5 Pro | 0 | 159.91 | Claude Opus 4.8 | 1 |
| 2026-06 | 162.77 | GPT-5.5 Pro | 0 | 164.21 | Claude Fable 5 | 2 |
| 2026-07 | 163.05 | GPT-5.6 Sol | 3 | 164.74 | Claude Opus 5 | 1 |
| 2026-08 | 163.05 | GPT-5.6 Sol | 0 | 164.74 | Claude Opus 5 | 0 |
| 2026-09 | 169.20 | GPT-6 Astra | 4 | 168.70 | Claude Opus 5.5 | 3 |
| 2026-10 | 169.20 | GPT-6 Astra | 1 | 168.70 | Claude Opus 5.5 | 1 |
| 2026-11 | 174.17 | GPT-6.2 Astra | 1 | 173.50 | Claude Fable 5.2 | 1 |

## 窗口计算结果
| 实验室 | k个月 | 前一窗口增量 | 最新窗口增量 | 前一窗口点/月 | 最新窗口点/月 |
|---|---:|---:|---:|---:|---:|
| OpenAI | 3 | 0.28 | 11.12 | 0.09 | 3.71 |
| OpenAI | 6 | 11.50 | 11.40 | 1.92 | 1.90 |
| OpenAI | 12 | 15.99 | 22.90 | 1.33 | 1.91 |
| Anthropic | 3 | 4.83 | 8.76 | 1.61 | 2.92 |
| Anthropic | 6 | 8.03 | 13.59 | 1.34 | 2.27 |
| Anthropic | 12 | 18.54 | 21.62 | 1.54 | 1.80 |

3/6/12个月OLS前→后（点/月）：OpenAI 0.11→3.34 / 1.73→1.90 / 1.21→1.47；Anthropic 1.50→2.63 / 1.42→1.92 / 1.41→1.81。11月终点的12月增量增加43.2%/16.6%，不是能力百分比。

## 截止点敏感性
| 截止月 | 实验室 | 前6个月增量 | 最新6个月增量 | 前12个月增量 | 最新12个月增量 |
|---|---|---:|---:|---:|---:|
| 2026-08 | OpenAI | 7.31 | 5.74 | 21.87 | 13.05 |
| 2026-08 | Anthropic | 11.58 | 8.39 | 14.77 | 19.97 |
| 2026-09 | OpenAI | 10.32 | 8.88 | 14.72 | 19.20 |
| 2026-09 | Anthropic | 8.76 | 12.35 | 17.59 | 21.11 |
| 2026-10 | OpenAI | 11.50 | 6.43 | 15.99 | 17.93 |
| 2026-10 | Anthropic | 9.91 | 11.20 | 14.25 | 21.11 |
| 2026-11 | OpenAI | 11.50 | 11.40 | 15.99 | 22.90 |
| 2026-11 | Anthropic | 8.03 | 13.59 | 18.54 | 21.62 |

OpenAI 5月底至8月底仅+0.28，8月底至11月底+11.12；6月增量基本持平（11.50→11.40），8月终点12月窗口显现减速（21.87→13.05），9–11月结论反转。Anthropic近期6/12月增量提高。总体持续减速未获支持；不可把前沿台阶的形状解释为内部训练停滞。

## 外部证据与数据修订
- 官方近期榜单 https://epoch.ai/eci?tab=leaderboard&view=graph 显示 GPT-6.2 Astra 172 [168–175]、Claude Fable 5.2 173 [170–177]（90%区间），镜像174.17 [170.29–178.58]、173.50 [170.09–177.36]。官方分数为网页舍入值、不同快照，不混入旧时间序列。两者名次差无可靠显著性。
- METR 2026-11-20 https://metr.org/blog/2026-11-20-q4-2026-capability-update/ ，Appendix H：以2025-10固定拐点，联合校准的MCI斜率比全体1.10 [0.59,1.91]、OpenAI 0.94 [0.53,1.90]、Anthropic 1.26 [0.66,2.16]（95% CI）；公开模型截至9-22。分别校准时结果变化，区间跨1。其任务与样本不等于本ECI数据。不能将1.9倍内部AECI结论直接迁移到公开前沿。
- ECI同类数据的第三方独立方法审计线索 https://github.com/tecunningham/eci-benchmark-logodds ：截止点、少数基准覆盖、最大值选择偏差、指标模型设定均可能改变表观斜率；仅阅读其README，不视为本轮独立QA。

## 可复算方法（Python；需提供固定blob原CSV）
```python
import argparse, csv, datetime, subprocess
from collections import defaultdict
p = argparse.ArgumentParser()
p.add_argument("csv_path")
args = p.parse_args()
with open(args.csv_path, "rb") as f:
    raw = f.read()
import hashlib
assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == "97de96e02e38dca5cbd71b8514327844e154cae6", "snapshot mismatch"
with open(args.csv_path, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
labs = ("OpenAI","Anthropic")
data = defaultdict(list)
for r in rows:
    if r["Organization"] in labs:
        date = datetime.date.fromisoformat(r["date"])
        data[r["Organization"]].append((date, float(r["eci"]), r["Model"]))
assert len(rows)==257
assert [len(data[l]) for l in labs]==[46,27]
months = [f"{2023+i//12}-{1+i%12:02d}" for i in range(47)]
out = {}
for l in labs:
    out[l] = []
    for m in months:
        past = [r for r in data[l] if r[0].isoformat()[:7]<=m]
        out[l].append(max((r[1] for r in past), default=None))
    for k in (3,6,12):
        y=out[l]
        print(l,k,round(y[-1-k]-y[-1-2*k],2),round(y[-1]-y[-1-k],2))
```
本轮实际计算使用JS CSV解析及逐月最大值；上述Python为独立复算脚本，未在本轮运行（NOT_RUN）。

## 判定与下一步
R6描述性数据计算 PASS_WITH_LIMITS；H6b“持续能力减速”未获支持；H6a“固定训练投入下边际收益递减”、H6c“经济约束解释降速”均 UNKNOWN。所有AC仍PARTIAL；独立Agent审查NOT_RUN。不调用Codex Exec/远程主机、不改变原合同。后续唯一候选：按固定基础模型、相同训练和推理预算审查RLVR pass@1 vs 高k、样本外能力与单位算力增益证据，联结Q01–Q06正反方及独立审查。