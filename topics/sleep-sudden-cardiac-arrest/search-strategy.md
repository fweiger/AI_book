# TOPIC-022｜可复现文献检索策略

> 状态：SEARCH_PROTOCOL_DRAFTED / FORMAL_DATABASE_RUN_NOT_YET_COMPLETED  
> 版本：0.1.0 · 日期：2026-12-31  
> 本文件定义正式检索方案。此前网页发现、PubMed 摘要检索和定向原文查找属于探索性检索，不冒充完整数据库系统检索。

## 1. 核心目标

系统识别睡眠时长、睡眠时相/昼夜节律、睡眠规律性、失眠/睡眠片段化、睡眠呼吸障碍及职业轮班与 SCD/SCA/致命性心律失常之间的证据；同时收集机制和一般 CVD 研究，但严格区分临床终点。

## 2. 数据库与来源

正式执行时至少覆盖：
- PubMed/MEDLINE：原始临床与流行病学研究、系统综述、指南。
- Embase：补充职业健康、睡眠医学和心律失常文献。
- Cochrane Library：随机干预试验与系统综述。
- Web of Science 或 Scopus：引文追踪、跨学科补充。
- 指南/共识官网：AHA、ACC、ESC、AASM、NHLBI、WHO 及相关国家级卫生机构。

访问权限或数据库订阅不可用时，记录具体不可用来源，不以其他搜索引擎结果宣称覆盖完整。

## 3. PubMed 检索式

### SCD/SCA 结局块
```
("Death, Sudden, Cardiac"[Mesh] OR "sudden cardiac death"[tiab]
 OR "sudden cardiac arrest"[tiab] OR "out-of-hospital cardiac arrest"[tiab]
 OR "cardiac arrest"[tiab] OR "ventricular fibrillation"[tiab]
 OR "sudden arrhythmic death"[tiab])
```

### 睡眠暴露块
```
("Sleep"[Mesh] OR sleep[tiab] OR insomnia[tiab]
 OR "sleep duration"[tiab] OR "sleep timing"[tiab]
 OR chronotype[tiab] OR "sleep regularity"[tiab]
 OR "sleep variability"[tiab] OR "social jetlag"[tiab]
 OR "circadian misalignment"[tiab] OR "circadian disruption"[tiab]
 OR "shift work"[tiab] OR "night work"[tiab]
 OR "sleep apnea"[tiab] OR "sleep-disordered breathing"[tiab]
 OR hypoxemia[tiab] OR "sleep fragmentation"[tiab])
```

### 核心组合检索
```
(结局块) AND (睡眠暴露块)
```

### 机制补充块
```
("QT variability"[tiab] OR "QT interval"[tiab]
 OR "ventricular repolarization"[tiab] OR arrhythmia[tiab]
 OR "heart rate variability"[tiab] OR autonomic[tiab]
 OR "cardiac circadian"[tiab] OR "cardiomyocyte clock"[tiab])
AND (sleep[tiab] OR circadian[tiab] OR "shift work"[tiab])
```

## 4. 分层检索

分别运行并保留以下子查询，不只依赖一个大检索式：
1. 睡眠时长 × SCD/SCA。
2. chronotype/bedtime/social jetlag × SCD/SCA。
3. sleep regularity/SRI/睡眠变异 × SCD/SCA。
4. insomnia/fragmentation × SCD/SCA。
5. OSA/AHI/nocturnal hypoxemia × SCD/SCA。
6. shift work/night work/long work hours × SCD/SCA。
7. 睡眠 × QT/QTVI/心室复极/室性心律失常（机制/中间表型）。
8. 睡眠干预（CPAP、CBT-I、规律作息等）× SCD/SCA/CVD 硬终点。

## 5. 纳入标准

- 成人研究；若纳入儿童/遗传性心律失常特殊人群，单独分层。
- 暴露至少包含一项可定义的睡眠/昼夜节律/轮班指标。
- 结局包括 SCD、SCA、院外心脏骤停、致命性心律失常；机制研究或一般 CVD 研究仅作分层背景证据。
- 原始研究、系统综述/Meta 分析、随机试验、临床指南/学会声明/专家共识及高质量机制研究。
- 可获得足以判断设计、暴露、终点和效应量的摘要或全文。

## 6. 排除标准

- 仅讨论睡眠与一般疲劳、生活质量而无心血管结局或机制关联。
- 仅新闻、媒体、自媒体、商业宣传或无可核验来源的二手摘要。
- 重复队列或重复报告：保留最完整/最适合该结局的主报告，并记录关联论文。
- 结局混用且无法拆分 SCD/SCA、一般 CVD、全因死亡者，不纳入 SCD 专项合并判断，但可作为背景研究登记。

## 7. 终点分层规则

- Tier A：经判定的 SCD、SCA、院外心脏骤停或致命性心律失常。
- Tier B：心血管死亡、MI、卒中、心衰、复合 MACE/CVD。
- Tier C：全因死亡。
- Tier D：生理/电生理中间表型（QT/QTVI、HRV、血压节律、低氧等）。

Tier B/C/D 不得替代 Tier A；如研究复合终点包含多个成分，逐项核对是否单独报告 SCD/SCA。

## 8. 去重与筛选

- DOI 优先，其次 PMID、标题标准化和作者/年份。
- 两阶段筛选：标题/摘要 → 全文。
- 每条记录保存纳入/排除决定及理由。
- 记录全文无法获取、摘要不完整、结局定义不清等情况。
- 系统综述需追溯其纳入原始研究，避免重复计数同一队列。
- 以 PRISMA 2020 方式记录检索和筛选流程；本专题不预设 Meta 分析，只有指标、终点和人群足够同质时才考虑定量合并。

## 9. 当前执行状态

- 探索性网页检索：已进行，结果记录在 paper-register 与 session。
- PubMed/Embase/Cochrane/WoS/Scopus 正式分层数据库运行：NOT_RUN。
- 完整去重：NOT_RUN。
- 双阶段筛选及 PRISMA 流程：NOT_RUN。
- 正式风险偏倚评价：NOT_RUN。

正式检索启动后，应将每个数据库的实际检索日期、完整检索式、命中数、导出记录数、去重数和筛选结果写入 screening-log.md。
