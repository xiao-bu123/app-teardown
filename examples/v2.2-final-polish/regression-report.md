# V2.2 Final Polish｜关键研究流程回归

## 测试性质与边界

以下是基于当前 `SKILL.md`、工作流和模板进行的人工路由/产物回归。A、B 复用并核验原 V2.2 已填写案例，C 用当前 `templates/experiment-plan.md` 实际生成计划样稿。它验证路由、引用、字段和证据边界是否接通；没有把本文件当作独立 Skill 运行时测试，也没有重新访问账户、内部数据或执行实验。

## A｜纯竞品研究

### 输入

> 以 Reddit 社区发现为研究对象，研究 Discord Server Discovery 的发现机制能否为 Reddit 社区治理提供借鉴；比较其机制、证据和迁移条件。

### 实际路由与产物

1. 主路由进入 `workflows/competitor-research.md`，研究涉及机制标杆、比较维度与迁移条件，因此按条件读取 `references/competitor-framework.md`。
2. 重点竞品卡用 `templates/competitor-card.md` 形成既有已填写产物 [`competitor-card-discord.md`](../v2.2-evaluation/reddit-community/competitor-card-discord.md)；本次按 `templates/competitor-matrix.md` 生成下方简表。
3. 公开官方说明作为机制来源；没有登录后全链路实测，也没有将功能存在推为用户效果。

| 比较维度 | Reddit 研究目标 | Discord 机制观察 | 可迁移条件与风险 |
|---|---|---|---|
| 社区发现与准入 | 判断如何帮助用户发现合适社区并降低低质/空心供给风险 | 公开资格规则以社区成熟度、活跃和安全治理要求筛选可发现社区；来源与研究日期见竞品卡 | 可借鉴“公开发现前定义质量和治理门槛”，但必须有足够审核能力、透明规则和申诉路径；照搬人数/时长门槛可能排除新兴优质社区 |

### 检查结果

- 调用了竞品工作流与竞品框架；卡片和矩阵产物均可定位。
- 竞品卡标明来源、研究日期、未实测状态、局限和迁移条件。
- 明确区分“官方资料证明规则存在”与“机制提高发现效果”；后者没有证据，列为未知。
- **结果：通过。**矩阵是本轮回归样稿，不代表新增的 Reddit 实测结果。

## B｜复杂业务诊断

### 输入

> 芒果小游戏平台资源有限，需要在游戏供给质量、流量分发效率和 CP 经营支持之间安排先后。请先判断哪些证据能区分这些问题，再给出暂定投入顺序。

### 实际路由与产物核验

主路由先进入 Research Planning 和 Business Driven Research。问题涉及平台供需、分发、参与方价值与商业化，按需调用 `references/platform-economics.md` 和 `references/business-models.md`；之后组合数据诊断、竞品研究、用户/CP 研究和产品验证。

| 产物 | 已填写结果 | 文件 |
|---|---|---|
| Research Plan / Problem Tree | 把决策收敛为扩供前先区分供给质量、曝光机会、用户选择与技术成功；问题树内含关键因果待证项 | [`research-plan.md`](../v2.2-evaluation/mango-supply-quality/research-plan.md) |
| Evidence Register | 以 C-C1 至 C-C9 区分模拟题设事实、条件算术推导、公开资料事实、推断和假设；记录来源、口径、强度依据、替代解释、未决问题 | [`evidence-register.md`](../v2.2-evaluation/mango-supply-quality/evidence-register.md) |
| Data Requirements | 要求补充游戏×日期曝光、成功启动、有效游玩、留存、稳定性、版本、CP 阶段及成本/收益口径 | [`data-requirements.md`](../v2.2-evaluation/mango-supply-quality/data-requirements.md) |
| 竞品与访谈工具 | 快手竞品卡；C 端和 CP 访谈提纲；记录明确未执行真实访谈 | [`competitor-card-kuaishou.md`](../v2.2-evaluation/mango-supply-quality/competitor-card-kuaishou.md)、[`interview-guides-and-status.md`](../v2.2-evaluation/mango-supply-quality/interview-guides-and-status.md) |
| Opportunity / Validation | 暂定 P0 为先建游戏级质量/曝光诊断；长尾探索和 CP 支持有条件推进；全面扩供暂排后 | [`opportunity-and-validation.md`](../v2.2-evaluation/mango-supply-quality/opportunity-and-validation.md) |
| Business Report | 报告将结论追溯到证据 ID，说明替代解释、缺口和排序何时会改变 | [`business-report.md`](../v2.2-evaluation/mango-supply-quality/business-report.md) |

### 证据边界与判断

30 家 CP、120 款游戏、12 家近 30 天持续运营 CP、20 款贡献 80% 启动量均明确标为**模拟数据**。同口径成立时的 20/120 与 12/30 只作为算术推导，不作为已验证经营率。产物没有把启动集中说成质量差或分发不公；因此暂定先做诊断，是基于区分根因的信息价值和可逆性，而非预设最终业务结论。

- Research Plan、问题树、证据模板调用、Data Requirements、竞品、访谈工具、机会排序和业务报告均可沿路径定位。
- 新 `templates/evidence-register.md` 与既有案例可兼容：已有表中的结论 ID、来源/日期/样本口径、强度依据、替代解释和未决问题可映射到新模板；新模板另外细化 Research Date、Original Observation、Direction 和逐条 Evidence Type。旧案例未为追求格式一致而改写历史内容。
- **结果：通过。**已验证完整产物链和模拟数据边界；真实业务归因仍需内部数据和实际访谈。

## C｜实验验证

### 输入

> 机会：对符合内容与稳定性门槛、但曝光较低的长尾游戏做受控探索，验证是否提高有效游玩和回访。请按模板设计实验，不虚构基线和结果。

### 按当前模板填写的 Experiment Plan 样稿

1. **问题与证据：**研究问题是合格但曝光不足的长尾游戏能否创造增量用户价值。证据仅支持其作为待验证机会；关联 [`opportunity-and-validation.md`](../v2.2-evaluation/mango-supply-quality/opportunity-and-validation.md) 中 C-C3/C-C8/C-C9。现有输入是模拟数据，缺真实曝光、有效游玩、留存和质量数据。
2. **可证伪假设：**在同品类、相近生命周期且达到内容/稳定性门槛的游戏中，有限探索曝光能提高每千次合格曝光产生的有效游玩用户，并且不降低回访或恶化质量护栏。若主指标未改善、护栏恶化或仅点击上升，则不支持假设。
3. **方案/实验版本：**A 为当前分发；B 为预先限定的小流量探索。先做事件完整性和质量准入检查；不同时更改广告、审核或 CP 分成策略。
4. **对象、纳入条件、分组：**只纳入稳定运行、内容合规、曝光偏低且数据足够的游戏；按品类和生命周期分层。实验单位、随机化级别及排除规则须由数据团队基于串扰风险预注册。
5. **核心指标、口径、基线/样本量、周期：**主指标为每千次合格曝光的有效游玩用户数；次指标为成功启动、有效时长和 7 日回访。分子/分母、去重及归因窗按 `references/metrics-dictionary.md` 校准。基线、样本量、最小有意义差异和周期均待真实数据与功效分析后预注册，当前留空不造数。
6. **护栏指标：**崩溃/加载失败、快速退出、投诉/违规、隐藏/不感兴趣、CP 获益集中度及单位审核运营成本；阈值和紧急停止责任人待实验前确认。
7. **成功/失败/不确定判据：**成功须主指标达到预注册最小有意义改善且所有护栏在阈值内；主指标无改善或护栏恶化为失败；样本不足或置信区间不确定时不宣称有效/无效，按预注册方案延长或补证。
8. **结果对应决策：**成功则只对符合条件的品类/游戏逐步扩大；失败则回滚并区分体验、质量和匹配问题；不确定则补数据或重做。不得直接推导全面改版或扩供。
9. **风险、偏差与伦理/隐私：**检查游戏生命周期、季节/活动、用户自选择、组间串扰、头部历史优势和个人数据最小化；公开准入规则并保留 CP 复核通道。
10. **执行偏差记录：**执行后填写计划/实际样本差异、组间污染、缺失/延迟数据、提前停止、批准过的方案调整、外部活动/版本影响及其对解释的影响。当前为计划，尚未执行，因此无结果或偏差可报告。

### 检查结果

- 当前 `workflows/product-validation.md` 要求实际生成十项实验计划，并将基线/样本量未知转为 Data Requirements；模板中没有预填阈值或结论。
- 主指标和护栏分开；成功、失败、不确定三种判据都有处理规则；执行偏差记录仅供执行后填写。
- **结果：通过（方案生成回归）；实验执行：未执行。**

## 汇总

| 场景 | 路由/产物 | 结论 | 限制 |
|---|---|---|---|
| A 纯竞品 | Competitor Research → Framework → 卡片/矩阵 | 通过 | 基于既有公开资料卡，不是本轮重新实测 Discord |
| B 复杂业务 | Research Plan → 证据/数据 → 竞品/访谈 → 机会/验证 → Business Report | 通过 | 案例数据为模拟，访谈未执行 |
| C 实验验证 | Opportunity → Experiment Plan | 方案生成通过 | 实验、数据分析和真实效果未执行 |

