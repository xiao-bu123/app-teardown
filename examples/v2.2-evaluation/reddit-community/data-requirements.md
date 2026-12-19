# A 案例｜Data Requirements

| 研究问题 | 指标/事件/字段 | 完整口径 | 分群/时间窗 | 数据来源/负责人 | 用途 | 数据质量/缺口 | 优先级 |
|---|---|---|---|---|---|---|---|
| 新用户是否找到候选社区？ | impression、search、community_view、recommendation_source、topic_interest | 新注册/首次访问用户在首会话的唯一社区曝光、搜索提交、结果点击、社区页访问；事件带 session/user pseudonymous ID、timestamp、surface | 注册日 cohort；平台、来源、兴趣填写状态；首会话/首 7 天 | 产品埋点/数据分析团队 | 漏斗入口与来源诊断 | 需核实曝光定义、重复事件和未登录识别 | P0 |
| 加入是否能预测有意义激活？ | join、leave、first_effective_read、comment、post、save | 推荐拆分“加入”和“首次有效参与”：有效阅读阈值需业务确认，互动按去重事件；不把 join 单独当成功 | 首次访问后 24h、7d；首次加入与未加入 cohort | 事件仓库/分析团队 | 识别激活事件候选、制作 cohort | 收藏是否算有效、机器人/审核删除如何排除须确认 | P0 |
| 回访如何定义？ | active_day、session_start、return_visit | D1=注册后第 1 个自然日（或滚动 24h，二选一并固定）至少一次有效活动用户/该 cohort 合格新用户；同时报告 D7 | acquisition cohort；端、来源、新旧兴趣用户 | 数据仓库 | 建立基线和比较分层 | 需统一自然日时区、资格与异常流量规则 | P0 |
| 发现摩擦是否来自选择成本？ | search_query_category（隐私最小化）、no_result、back、dwell、join_after_view | 只采必要分类或主题编码，避免储存原始敏感查询；社区页访问到加入/返回的转化及耗时 | 新用户任务、首 7 天 | 产品分析；必要时用户研究 | 与可用性观察互证 | 文本字段需隐私审查；观察数据不能单独解释动机 | P1 |
| 变化是否提升价值而非制造灌水？ | meaningful_return、report/hide、low_quality_removal、community_quality | 先由社区治理团队给出可操作质量护栏；报告/隐藏率按曝光或互动量标准化 | 实验组/对照组，社区类别/规模 | 分析与治理团队 | 防止只追求加入、点击或时长 | 当前没有统一“有效社区匹配/质量”定义 | P1 |

当前没有取得上述内部数据。任何基线、效果量和流失比例在本报告中均未估算或编造。事件名仅为数据需求草案，需与现有埋点字典对齐。
