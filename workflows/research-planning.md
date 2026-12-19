# Research Planning｜研究计划生成

**调用时机：**业务专项进行任何实质研究前必须执行。若用户要求直接研究，先快速产出计划，再继续，不等待确认。单纯页面拆解、纯竞品机制题不强制完整业务计划。

## 生成动作

1. 提取已知目标/背景/决策/对象/时限/约束，不重复询问已提供信息。
2. 形成可验证问题和利益相关方范围，区分用户事实、已查证资料和未知。
3. 读取 `templates/research-plan.md`，复制生成 `<project>/research-plan.md` 并逐栏填写：业务目标、待做决策、范围/排除范围、核心问题、方法及用途、对象/样本、证据需求、已知信息、资料缺口、阶段优先级/依赖、交付物、结束判据。
4. 读取 `templates/problem-tree.md`，生成 `<project>/problem-tree.md`，每个子问题填假设、可验证问法、证据/指标、方法/对象、状态/局限。
5. 初始化项目证据表：若 `<project>/evidence-register.md` 不存在，读取 `templates/evidence-register.md` 并复制填写项目名、ID 前缀和研究问题—预期证据映射；若已存在则复用并检查字段兼容性，不重复生成。为每个关键研究问题分配待采集证据 ID，标为“计划中”，不得把计划来源写成已取得证据。采用唯一连续 ID（如 `EV-<project>-001`），相关报告结论使用独立前缀（如 `C-<project>-001`）。
6. 信息充分时直接推进。关键缺口只有在会改变方法/决策时问一个最重要问题；其他写“待确认”及其潜在影响，不阻断可进行工作。
7. 若目标指标相互冲突（例如增长与成本/安全/体验护栏），在 Research Plan 同列主目标、约束和 trade-off；用户未给优先级且它会改变决策时只问一个关键问题。未得到回答时用情景/条件式建议，不把冲突指标合成无依据的单一总分。
8. 检查每个关键问题都有证据来源、预期证据 ID 和方法，每种方法有决策用途，范围外内容未被承诺。计划不是预设结论。

## 后续使用与交付

Research Plan 是控制表。以其阶段/依赖启动 data-diagnosis、competitor-research、user-research、b2b-research、app-exploration 等；每完成一项更新状态、证据ID和产物链接。新证据改变路径时更新版本/日期和排序。产物交付计划、问题树及首阶段发现；它们进入 Business Report 的范围/方法和证据章节。

## 路由

页面拆解→`app-exploration.md`；纯竞品→`competitor-research.md`；业务专项→本计划+`business-driven-research.md`，按需组合研究模块。平台专项读取 `references/platform-economics.md`；数据定义读取 `references/metrics-dictionary.md`。
