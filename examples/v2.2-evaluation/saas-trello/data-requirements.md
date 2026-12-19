# B 案例｜Data Requirements

| 研究问题 | 指标/字段 | 完整口径 | 分群/时间窗 | 来源/负责人 | 用途 | 数据质量/缺口 | 优先级 |
|---|---|---|---|---|---|---|---|
| 当前审批耗时和等待在哪？ | request_created、review_started、decision_at、revision_submitted、published_at | 从提交到终态批准/拒绝的工作时长；另分等待和实际处理时间；重开轮次单独计 | 内容类型、审阅人角色、客户、紧急度；过去 8–12 周 | 任务历史/流程负责人 | 建立试点前基线和瓶颈 | 当前可能靠邮件/聊天，无统一事件 | P0 |
| 返工是否来自缺少资料？ | revision_count、return_reason、missing_asset、brief_complete | 每条内容的版本/退回次数；退回原因采用固定分类并可填其他 | 内容类型/提交团队 | 内容负责人/文档 | 区分资料质量与工具效率 | 需避免把主观“返工”当一致指标 | P1 |
| 外部范围是否合规？ | guest_invited、board_scope、card_visibility、attachment_access、guest_removed | 访客邀请/撤销时间，测试账号能见对象数与附件范围；不采真实客户内容 | 每种看板配置/角色组合 | 管理员/安全负责人 | 权限验收 | 必须在虚拟数据隔离板上测；不测试真实客户账号 | P0 |
| 自动化是否可靠？ | rule_triggered、action_success/failure、duplicate_action、latency | 按流程规则记录触发与动作成功率、延迟、重复提醒及人工补救 | 自动化规则/套餐 | 租户管理员/IT | 评估自动化是否可承担 SLA | 官方文档不等于该租户配置的运行结果 | P1 |
| 试点是否有价值？ | cycle_time、SLA_met、rework_rate、unauthorized_visibility、approval_mismatch | 预注册相对基线的审批周期、按期率、返工、误授权和版本错配；安全事件作为零容忍停止条件 | 试点与当前流程可比内容；至少 2–4 周 | 流程 owner + 数据分析 + 安全 | 决定扩大/调整/停止 | 内容复杂度和客户可能造成混杂 | P0 |

未接触客户账户或真实任务；以上是正式取数/验收需求，不是已有测量结果。
