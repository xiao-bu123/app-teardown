# C 案例｜Data Requirements

| 研究问题 | 指标/字段 | 完整口径 | 分群/时间窗 | 来源/负责人 | 用途 | 数据质量/缺口 | 优先级 |
|---|---|---|---|---|---|---|---|
| 启动集中是否由曝光集中导致？ | game_id、eligible_impression、position、source、detail_view、start_request、start_success | 每款游戏按合格曝光去重；位置/入口/推荐来源可追溯；启动成功按客户端进入可玩状态计 | 近 28/90 天；日×渠道×用户新老×游戏品类 | 推荐/埋点数据团队 | 计算曝光份额、启动率、长尾机会 | 题设只有启动贡献比例，统计窗口和曝光口径未知 | P0 |
| 用户是否获得价值？ | first_input、effective_play_seconds、session_end、return_d1/d7、rating/report/hide | 有效游玩阈值须由实际业务定义；分别报告启动、进入玩法、完成体验及回访，不以启动等同质量 | 首玩 cohort；游戏、版本、设备、入口 | 客户端/分析/治理 | 将启动量与体验质量区分 | 需过滤重复启动、挂机和机器人，留存 cohort 需统一 | P0 |
| 游戏是否稳定和可运营？ | load_time、crash、timeout、error_code、version_release、update_date | 成功启动率=进入可玩状态数/有效启动请求数；加载时延分位数；崩溃按会话计算；明确应用版本 | 游戏×版本×设备×网络；日/周 | 技术监控/CP | 识别技术质量与内容吸引力差异 | 失败码覆盖和端侧采样完整性未知 | P1 |
| CP 持续运营状态是什么？ | CP_status、submitted、approved、released、updated、revenue、support_ticket、contract_end | 以明确行为定义持续经营，如窗口内有效更新或运营活动；与合作登记总数分开；标记暂停/终止原因 | CP 资格 cohort；近 30/90 天 | 商务、运营、财务 | 解释 12/30 模拟比例，识别可服务问题 | 总 CP 与活跃 CP 资格、统计日、退出状态未知 | P0 |
| 扩供的边际价值如何？ | category_demand_gap、incremental_quality_supply、review_cost、support_cost、incremental_margin | 按品类/用户需求缺口匹配新增合格游戏，计算增量用户价值及审核、运营、分成成本 | 按品类/渠道/新增批次，90 天 | 产品、财务、供给运营 | 判断扩供与治理的单位经济 | 当前没有收入/成本/需求数据 | P2 |
| 质量治理是否公平且有效？ | review_reason、rejection_rate、appeal、quality_score_components、exposure_allocation | 将内容合规、技术稳定、玩法完整度、用户价值、更新维护分开评分；记录人工复核与申诉 | 品类/CP规模/新老 CP/游戏生命周期 | 运营治理与数据团队 | 避免只奖励头部、打压新供给 | 需治理标准、抽样复核和偏差审计；禁止黑箱单指标淘汰 | P2 |

以上仅为取数需求。未给出的指标值、口径和质量得分不作估算或补写为事实。
