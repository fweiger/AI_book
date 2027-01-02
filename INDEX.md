# AI_book · 全仓研究专题与项目索引

> 快照：2026-11-15（北京时间）。索引同时覆盖 `main` 已入库资料、GitHub Issue 研究入口和未合并 PR。**被索引不代表结论成立或研究完成。**
> 详细进度、验收和最新变更以各 Issue / PR 为准；本文件是导航，不复制另一份研究进度账本。

## 读懂状态

| 标记 | 含义 |
| --- | --- |
| `MAIN` | 文件确实存在于当前 `main` 分支，可直接从相对路径打开 |
| `ISSUE` | 已建立研究/讨论入口，但不能据此推断专题文件已进入 `main` |
| `DRAFT PR` | 草稿分支上的待审内容，尚未正式入库 |
| `OPEN PR` | 已提交且未合并的 PR，仍不是 `main` 上的正式内容 |
| `MIGRATED` | 曾在公开仓库存在，现已迁出；本索引不恢复其公开内容 |

## 一、已在 main 的专题

| ID | 专题入口 | 核心问题 | 当前状态 |
| --- | --- | --- | --- |
| TOPIC-001 | [现实、观察与意识：玻姆—彭罗斯](topics/reality-observation-consciousness/README.md) | 测量、分离、意识、计算与理解的边界 | `MAIN · FRAMEWORK_READY` |
| TOPIC-002 | [市场微观结构与订单流](topics/market-microstructure-orderflow/README.md) | 交易规则、订单流与流动性怎样共同形成价格 | `MAIN · CATALOG_SEEDED` |
| TOPIC-003 | [交易心理、风险与执行](topics/trading-psychology-execution/README.md) | 行为偏差、亏损决策与纪律如何被识别和检验 | `MAIN · CATALOG_SEEDED` |
| TOPIC-005 | [英国霸权衰落](topics/uk-us-public-debt-history/README.md) | 战争债务、英镑危机与战略收缩 | `MAIN · R4_REVIEWED / R5_DRAFT` |
| TOPIC-006 | [金融 AI](topics/financial-ai-data-to-decision/README.md) | 可信数据、专业建模、持续 Agent 与预测 | `MAIN · NEEDS_EVIDENCE` |
| TOPIC-012 | [太空算力](topics/orbital-computing-economics/README.md) | 发射、轨道光伏、散热与系统经济性 | `MAIN · BASELINE_READY / NEEDS_EVIDENCE` |
| TOPIC-018 | [Lean 形式化证明](topics/lean-formal-verification/README.md) | 跨学科可验证系统 | `MAIN · RESEARCH_DRAFT` |
| TOPIC-004 | [珍珠港战略决策与历史反事实](topics/pearl-harbor-1941/README.md) | 原始史料、竞争性解释与证据审核 | `MAIN · SOURCE_AUDIT_IN_PROGRESS` |

| TOPIC-020 | [AI 量化研究的递归自我改进](topics/quant-rsi-research-evolution/README.md) | 独立任务与等预算下验证研究系统自我改进 | `MAIN · SOURCE_AUDIT_PARTIAL` |

TOPIC-001 的开放讨论：[玻姆力学与意识测量 #8](https://github.com/fweiger/AI_book/issues/8) · [跨领域“观察者”概念 #9](https://github.com/fweiger/AI_book/issues/9) · [哥德尔与心智可计算性 #10](https://github.com/fweiger/AI_book/issues/10)。

## 二、持续研究：Issue / PR 与入库状态

| ID | 核心研究问题及权威入口 | 研究文件 / 审核入口 | 索引状态 |
| --- | --- | --- | --- |
| TOPIC-005 | [英国如何失去世界霸权？战争债务、英镑、美元流动性与战略收缩 #20](https://github.com/fweiger/AI_book/issues/20) | [研究草稿 PR #21](https://github.com/fweiger/AI_book/pull/21) · [入库文档](topics/uk-us-public-debt-history/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-006 | [金融 AI 的真实能力边界：可信数据、建模、Agent 与可验证预测 #22](https://github.com/fweiger/AI_book/issues/22) | [研究草稿 PR #23](https://github.com/fweiger/AI_book/pull/23) · [入库文档](topics/financial-ai-data-to-decision/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-007 | [GitHub × Claude Code / Codex：真实开源项目与可复制工程实践 #26](https://github.com/fweiger/AI_book/issues/26) | Issue 内持续整理 | `ISSUE` |
| TOPIC-008 | [NVIDIA / Megaspeed：出口管制、消息来源与事实独立性审计 #27](https://github.com/fweiger/AI_book/issues/27) | Issue 内持续核查 | `ISSUE` |
| TOPIC-010 | [为何工业革命首先发生在英国？1450—1850 五国比较 #30](https://github.com/fweiger/AI_book/issues/30) | [跨国基线草稿 PR #31](https://github.com/fweiger/AI_book/pull/31) · [入库文档](topics/uk-industrial-revolution-origins/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-011 | [2026 中期选举至 2029：美国政策—财政—AI 投资—市场竞争性假说 #41](https://github.com/fweiger/AI_book/issues/41) | [研究框架](topics/us-2026-midterms-policy-ai-2029/README.md) · [PR #51](https://github.com/fweiger/AI_book/pull/51) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-012 | [太空算力：轨道光伏、发射、散热与全生命周期经济性 #60](https://github.com/fweiger/AI_book/issues/60) | [M0 研究总纲草稿 PR #61](https://github.com/fweiger/AI_book/pull/61) · [入库文档](topics/orbital-computing-economics/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-013 | [长平之战：坑杀40万与古代参战数字史料审计 #64](https://github.com/fweiger/AI_book/issues/64) | [首轮研究 Draft PR #65](https://github.com/fweiger/AI_book/pull/65) · [入库文档](topics/changping-war-numbers/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-014 | [四论与哲学思想体系：本体论、认识论、价值论、方法论的关系及哲学史比较 #66](https://github.com/fweiger/AI_book/issues/66) | [V1.2 草稿 PR #67](https://github.com/fweiger/AI_book/pull/67)：朱熹31B短评已在《晦菴集》卷48获原著回证，局部赞同不证明全论转向；27候选主张、31节点/130关系，署期及独立学术复核未完成 · [入库文档](topics/philosophical-system-four-domains/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-017 | [个人全基因组 WGS：开源工具、基因组研究、古 DNA 与医学证据 #72](https://github.com/fweiger/AI_book/issues/72) | [研究目录（Draft）](topics/wgs-open-genomics/README.md) · [32 开源项目](topics/wgs-open-genomics/open-source-projects.md) · [论文与权威来源](topics/wgs-open-genomics/sources.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-019 | [前沿AI为什么需要降速？递归自我改进、可控性与竞争治理 #78](https://github.com/fweiger/AI_book/issues/78) | [M0 原始资料与研究草稿](topics/frontier-ai-pacing/README.md) | `MAIN · RESEARCH_DRAFT` |

**TOPIC-009 编号保留，不列为在库研究。** 睡眠科学专题曾经合并至公开仓库，但已通过 [2026-11-14 迁出提交 37f5189](https://github.com/fweiger/AI_book/commit/37f518998fb3a86ed6a3a2ef9dda56e054bfb3f0) 从公开 `main` 删除；不要从历史 PR 复制内容来恢复，也不要重复使用该编号。

## 三、TOPIC-010｜殖民帝国比较与英国工业革命

总入口：[TOPIC-010 #30](https://github.com/fweiger/AI_book/issues/30)，共同历史资料与时间线草稿：[PR #31](https://github.com/fweiger/AI_book/pull/31)。研究比较 **葡萄牙、西班牙、荷兰、法国、英国**，区分航海技术、殖民劳动与贸易、战争外交、国家财政与制造业转化；相关箭头均须做史料与反例审计。

| 独立案例 | 规范研究 Issue | 当前研究 PR |
| --- | --- | --- |
| 西班牙（CASE-ESP-001） | [#32](https://github.com/fweiger/AI_book/issues/32) | [Merged #36](https://github.com/fweiger/AI_book/pull/36) |
| 荷兰（CASE-NLD-001） | [#33](https://github.com/fweiger/AI_book/issues/33) | [Merged #37](https://github.com/fweiger/AI_book/pull/37) |
| 葡萄牙（CASE-PRT-001） | [#34](https://github.com/fweiger/AI_book/issues/34) | [Merged #38](https://github.com/fweiger/AI_book/pull/38) |
| 法国（CASE-FRA-001） | [#35](https://github.com/fweiger/AI_book/issues/35) | [Merged #39](https://github.com/fweiger/AI_book/pull/39) |
| 英国（共同对照国） | [总课题 #30](https://github.com/fweiger/AI_book/issues/30) | [五国基线 Merged #31](https://github.com/fweiger/AI_book/pull/31) |

**研究边界**：TOPIC-010 研究英国工业化与霸权形成，TOPIC-005 研究 1880—1976 年英国霸权相对衰落；两者可互相参考，但不是同一研究任务。各案例已入库，但不等于数据已独立复核或最终因果结论已形成。

## 四、TOPIC-011｜独立假说、来源与数据分支

权威研究入口：[总 Issue #41](https://github.com/fweiger/AI_book/issues/41)；研究框架文件位于[专题目录](topics/us-2026-midterms-policy-ai-2029/README.md)。以下均是**可证伪的研究渠道**，不能把政策情景直接当成已发生事实。

| 模块 | 研究入口 | 模块 | 研究入口 |
| --- | --- | --- | --- |
| H01 | [国会—白宫制度关系 #42](https://github.com/fweiger/AI_book/issues/42) | H02 | [财政冲量与重配 #43](https://github.com/fweiger/AI_book/issues/43) |
| H03 | [AI 监管、电网与数据中心 #44](https://github.com/fweiger/AI_book/issues/44) | H04 | [私营 AI 资本开支 #45](https://github.com/fweiger/AI_book/issues/45) |
| H05 | [外交、关税与国防 #46](https://github.com/fweiger/AI_book/issues/46) | H06 | [2028 选举激励 #47](https://github.com/fweiger/AI_book/issues/47) |
| H07 | [宏观与金融市场传导 #48](https://github.com/fweiger/AI_book/issues/48) | H08 | [非政治投资周期反事实 #49](https://github.com/fweiger/AI_book/issues/49) |
| H09 | [政商关联与企业政策暴露 #55](https://github.com/fweiger/AI_book/issues/55) | H10 | [通胀—美联储—再融资 #56](https://github.com/fweiger/AI_book/issues/56) |

横向来源与资料：[证据账本 / PIT 协议 DATA-00 #50](https://github.com/fweiger/AI_book/issues/50) · [Dominion 大型负荷资料 #52](https://github.com/fweiger/AI_book/issues/52) · [PJM 负荷注册资料 #53](https://github.com/fweiger/AI_book/issues/53) · [专家/UP主观点池 VIEW-00 #54](https://github.com/fweiger/AI_book/issues/54)。观点来源不自动提升证据等级。

## 五、编号冲突：TOPIC-004 与待入库候选专题

**发现三个不同候选项目重复使用 `TOPIC-004`**。珍珠港专题 PR #17 现已保留其原始 TOPIC-004 编号进入 main。量化 AI PR #2 已顺延为 TOPIC-020 并入库；唐胥铁路 PR #15 已顺延为 TOPIC-021 并入库。

| 候选研究 | 入口 | 状态 |
| --- | --- | --- |
| 量化 AI 研究递归自我改进（TOPIC-020） | [Merged PR #2](https://github.com/fweiger/AI_book/pull/2) · [T01 #3](https://github.com/fweiger/AI_book/issues/3) · [T02 #4](https://github.com/fweiger/AI_book/issues/4) | `MAIN · RESEARCH_DRAFT` |
| 唐胥铁路与开平煤矿的历史政治经济（TOPIC-021） | [入库文档](topics/late-qing-railway-political-economy/README.md) · [研究 PR #15](https://github.com/fweiger/AI_book/pull/15) · [相关研究 #13](https://github.com/fweiger/AI_book/issues/13) | `MAIN · HYPOTHESES_REGISTERED` |
| 1941 珍珠港及日本南进战略选择 | [核心研究 #16](https://github.com/fweiger/AI_book/issues/16) · [辩论 #18](https://github.com/fweiger/AI_book/issues/18) · [Merged PR #17](https://github.com/fweiger/AI_book/pull/17) · [R6 Merged PR #19](https://github.com/fweiger/AI_book/pull/19) | `MAIN · RESEARCH_DRAFT` |

## 六、独立研究试点与 AI 博弈

- [两轮逆全球化：冲击、结构出清与秩序重建 #83](https://github.com/fweiger/AI_book/issues/83)：#80 原生业务子研究，历史比较与竞争性假说；见同一[研究草稿 PR #81](https://github.com/fweiger/AI_book/pull/81)，已合并。


- [翟东升政治经济学：人口、货币、全球化与技术权力 #80](https://github.com/fweiger/AI_book/issues/80) · [研究草稿 PR #81](https://github.com/fweiger/AI_book/pull/81)：访谈观点、文献地图与候选验证模块；书籍及论文全文精读、实证尚未完成，暂不分配正式专题编号。

- [清代历史事件：资料准入与双层时间线 #11](https://github.com/fweiger/AI_book/issues/11) · [Merged PR #12](https://github.com/fweiger/AI_book/pull/12)：原讨论获取受阻，不能冒称史料研究已完成。
- [开平煤矿：从历史对话提炼方法、经验与框架 #13](https://github.com/fweiger/AI_book/issues/13) · [Merged PR #14](https://github.com/fweiger/AI_book/pull/14)：保留原始会话尚不可用的来源边界。
- [五子棋实验总览（main）](topics/agent-games/gomoku/README.md) · [GAME-001 #24](https://github.com/fweiger/AI_book/issues/24) · [GAME-002 #25](https://github.com/fweiger/AI_book/issues/25) · [V2 规则](topics/agent-games/gomoku/V2-REQUIREMENTS.md)：属于多 Agent 博弈实验，不占知识专题编号。

### 英国离岸均势战略（独立研究导航）

- [权威研究 #76](https://github.com/fweiger/AI_book/issues/76) · [研究草稿 PR #77](https://github.com/fweiger/AI_book/pull/77)：1500—1956年岛国地理、工业革命、两次世界大战与战略自主性；`MAIN · RESEARCH_DRAFT`，已合并，独立审查待做。关联 #20、#30，不替代两题。正式专题编号待审核。

## 七、资料与协作入口

- [翟东升政治经济学：演讲、公开课及文字稿资源索引](catalog/zhai-dongsheng-lectures.md) — 对应 [研究 #80](https://github.com/fweiger/AI_book/issues/80)，公开资源目录，非已验证论点。

- [候选书目与待恢复资料](catalog/recovered-books-2026-10-29.md) · [AI 共读工作法](WORKFLOW.md) · [外部 AI 参与指南](CONTRIBUTING.md)
- [仓库研究约定](AGENTS.md) · [版本管理](VERSIONING.md) · [所有 Issues](https://github.com/fweiger/AI_book/issues) · [所有 PR](https://github.com/fweiger/AI_book/pulls)
- [AI_tasks 任务领取与跟踪入口](https://github.com/fweiger/AI_tasks/blob/main/task-center/v1/ENTRY.md)：仅在需要任务登记或续接时使用，已存在规范 Issue 则复用。

### 维护约定

1. **优先按问题域建专题**，新增书籍使用唯一书籍卡；历史案例、假说分支、游戏不应混占专题 ID。
2. 对 `main` 之外的资料只用 Issue / PR 的实际 URL；只有合并到 `main` 后，才能改标 `MAIN` 和引用该分支内相对路径。
3. 新的权威 Issue 或研究 PR 出现时，更新其所属专题的索引；PR 合并、关闭、迁移或删除后同步修正状态，避免失效入口。
4. **研究进度及结论以规范 Issue、PR 和实际提交为准**；不得以索引条目数量、AI 意见一致或 PR 创建代替证据审查。
5. 涉及已经迁出公开仓库的资料，不因历史链接可见而重新上传；公开索引只标注迁出事实。

## 方法、经验与认知框架

- [方法索引](methods/INDEX.md) — 如何研究与解决某一类问题。
- [经验索引](experiences/INDEX.md) — 真实实践、成功与失败、适用条件。
- [框架索引](frameworks/INDEX.md) — 跨专题的概念、领域、思维与方法组合。
- [开平煤矿对话提炼入口](docs/intake/kaiping-coal-mine.md) — 已知研究主题，原会话正文尚未取得；不得伪造问题链。

以上属于 AI_book 的问题驱动研究的**成果层**，不是另一个替代性的项目中心。

## TOPIC-005 研究终审与可复用方法（2026-11-07，候选）

- [独立中立裁判 F-R4](https://github.com/fweiger/AI_book/issues/20#issuecomment-6691211843)：六环因果与22项红队质询裁判。
- [R5候选结论](topics/uk-us-public-debt-history/R5_REVIEW_20261107.md) · [未决证据清单](topics/uk-us-public-debt-history/OPEN_GAPS.md) · [多Agent历史因果审查方法](topics/uk-us-public-debt-history/METHODS_LEARNED_R5.md)。
- **注意**：R5候选已入库，不代表所有因果效应已识别。

## 八、2026-11-20 至 2026-11-22 新增专题

> 以下入口均已通过 GitHub 实际读取。上述专题文件已合入 main，独立研究验收状态不变。

| ID | 规范研究入口 | 草稿 / 研究分支 | 当前索引状态 |
| --- | --- | --- | --- |
| TOPIC-015 | [哲学是什么？——本质、活动、气质、边界及多路径解释 #68](https://github.com/fweiger/AI_book/issues/68) | [Merged PR #69](https://github.com/fweiger/AI_book/pull/69) · `topic/TOPIC-015/what-is-philosophy-20261121` · [入库文档](topics/what-is-philosophy/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-016 | [AI 与社会意识转型：生产力、旧权威、媒介与人的主体性 #70](https://github.com/fweiger/AI_book/issues/70) | [Merged PR #71](https://github.com/fweiger/AI_book/pull/71) · `topic/TOPIC-016/ai-social-consciousness-20261121` · [入库文档](topics/ai-social-consciousness-transition/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-017 | [个人 WGS：数据质量 × 权威论文 × 跨领域研究深度 × GitHub 复现 #72](https://github.com/fweiger/AI_book/issues/72) | [Merged PR #73](https://github.com/fweiger/AI_book/pull/73) · `topic/TOPIC-017/2026-11-21-wgs-landscape` · [入库文档](topics/wgs-open-genomics/README.md) | `MAIN · RESEARCH_DRAFT` |
| TOPIC-018 | [Lean 形式化证明与跨学科可验证系统 #74](https://github.com/fweiger/AI_book/issues/74) | [Merged PR #75](https://github.com/fweiger/AI_book/pull/75) · [专题分支](https://github.com/fweiger/AI_book/tree/topic/TOPIC-018/lean-formal-verification-20261122) · [入库文档](topics/lean-formal-verification/README.md) | `MAIN · RESEARCH_DRAFT` |

**编号说明**：本轮已核对 TOPIC-015、016、017 分别由 #68、#70、#72 使用；新专题使用 TOPIC-018。TOPIC-004 冲突和 TOPIC-009 迁出规则保持不变。


## 九、全球政治与国际秩序研究（2027-01-02 候选架构）

- [体系建设规范 Issue #168](https://github.com/fweiger/AI_book/issues/168)：建立全球政治与国际秩序上位分类、现有资产映射、美国国家运行框架及案例证据规则。
- [候选架构 README](https://github.com/fweiger/AI_book/blob/topic/global-politics-international-order-20270102/topics/global-politics-international-order/README.md) · [现有资产映射](https://github.com/fweiger/AI_book/blob/topic/global-politics-international-order-20270102/topics/global-politics-international-order/existing-assets.md) · [美国—伊朗观点拆解卡](https://github.com/fweiger/AI_book/blob/topic/global-politics-international-order-20270102/topics/global-politics-international-order/cases/us-iran-2027-01-02.md)。
- 分支：`topic/global-politics-international-order-20270102`。**候选稿未合并 main，不属于正式入库知识；** 资料盘点与事实核查仍有未完成项。
