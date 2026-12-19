# B 案例｜证据登记表

| 结论 ID | 类型 | 结论 | 支持证据 | 来源/日期/口径 | 强度及依据 | 替代解释 | 未决问题 |
|---|---|---|---|---|---|---|---|
| B-C1 | 事实（官方文档） | Trello 看板访客受邀后可以查看该看板上的所有卡片；默认 Guest 是看板成员权限。 | B-E1 | Atlassian Trello Support，查阅 2026-12-15 | 中：一手文档，未在真实租户实测 | 权限方案/功能可能因设置或版本更新 | 现租户是否能使用 Observer 或独立板隔离 |
| B-C2 | 事实（官方文档） | Board 权限可管理；Observer 只读方案受套餐条件限制。 | B-E2 | Atlassian 文档，查阅 2026-12-15 | 中：一手文档；具体订阅需客户核实 | 管理员配置可能开放/限制评论等权限 | 是否满足外部客户“只评论特定卡片”需求 |
| B-C3 | 事实（官方文档） | Trello Automation 支持触发器、规则和动作；规则/配额及高级能力受约束。 | B-E3 | Atlassian 文档，查阅 2026-12-15 | 中：一手文档，未测试边界场景 | 当前套餐与产品更新可能影响具体上限 | 失败重试、并发、审计和配额对该流程的影响 |
| B-C4 | 事实（官方文档） | Custom Fields 存在套餐门槛；字段类型等行为需按当前文档和租户验证。 | B-E4 | Atlassian 文档，查阅 2026-12-15 | 中：一手文档，配置未实测 | 管理员可能使用其他字段/集成 | 当前订阅是否支持审批必需字段 |
| B-C5 | 事实（官方文档） | Asana 提供专门审批任务和显式审批结果，但产品配置/计划权限会影响使用。 | B-E5 | Asana Help，查阅 2026-12-15 | 中偏低：官方文档正文页面加载受限，未在租户实测 | 项目评论权限、角色和方案可能改变审批人行为 | 客户需要的审批身份、版本记录和套餐能力 |
| B-C6 | 推断 | 将外部审阅者加入承载多个客户/内部内容的 Trello 看板，存在超出最小必要范围的可见性风险。 | B-C1 + 假设流程 | 研究者按公开访问范围推演 | 中：直接由看板级可见范围推出，但具体敏感数据情境未验证 | 实际组织可能为每客户使用完全隔离看板 | 真实看板结构与附件继承权限 |
| B-C7 | 假设 | 隔离看板 + 明确版本/批准字段 + 自动提醒，可安全支持轻量外部审阅；若需强审批或细粒度隔离则需要替代方案。 | 后续试点证据待收集 | 未在客户环境测试 | 低：需验证 | 简单流程也可能因错误配置、重复卡片、旧版本批准而失败 | 权限隔离、误配、周期、返工、用户可用性 |

## 来源

- B-E1 [What is a Workspace guest?](https://support.atlassian.com/trello/docs/board-guests/)，查阅 2026-12-15。
- B-E2 [Change permissions on a board](https://support.atlassian.com/trello/docs/changing-permissions-on-a-board/)，查阅 2026-12-15。
- B-E3 [Create and manage automations](https://support.atlassian.com/trello/docs/create-and-manage-automations/)，查阅 2026-12-15。
- B-E4 [Using Custom Fields](https://support.atlassian.com/trello/docs/using-custom-fields/)，查阅 2026-12-15。
- B-E5 [Asana Approvals](https://help.asana.com/s/article/approvals?language=en_US)，查阅 2026-12-15；网页内容存在加载错误，需租户验证。
- B-E6 尚缺：客户流程访谈、当前套餐和实测权限矩阵。
