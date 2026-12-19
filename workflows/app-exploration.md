# 产品拆解与实测

**调用条件：**用户要求页面结构、功能、互动/体验机制拆解，或产品实测能回答业务问题。只在需要截图/页面报告时生成 legacy 报告；不强制业务研究。

先写清拆解问题，再选页面/流程。记录产品/版本/日期/端、账号状态（不记凭据）、路径、状态、动作结果、截图编号和限制。

按主路径、关键子流程、异常/空状态、关键弹层逐步探索；页面数由问题决定。读取并复制 `templates/report.md`，生成填写后的 `<project>/report.md`；要 HTML 时填写 legacy `templates/report.json`，运行生成器并核对索引/截图/页面卡。无法操作时记阻塞，不重复执行交易或系统变更。页面观察是体验证据，不足以单独证明业务效果或总体偏好。

Android、Windows、截图与 HTML 生成步骤参见主 SKILL.md 指向的 references 和 scripts。交付 report.md、可选 HTML 及截图索引。若发现业务问题，回填 Research Plan/Problem Tree；若需决策级分析，交给 Business Report，不混用页面报告字段。
