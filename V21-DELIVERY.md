# App Teardown V2.1.1｜交付与验收记录

## 相对 V2.1 的修改清单

**修改文件：**

- `SKILL.md`
- `examples/benchmark-app-teardown.md`
- `examples/benchmark-competitor.md`
- `examples/benchmark-results.md`
- `examples/mango-mini-game/benchmark.md`
- `references/android.md`、`references/windows.md`
- `scripts/cap.ps1`、`scripts/win_ctl.ps1`、`scripts/win_admin.ps1`
- `templates/business-brief.md`、`templates/competitor-matrix.md`、`templates/experiment-plan.md`、`templates/opportunity-map.md`、`templates/problem-tree.md`、`templates/report.md`
- `workflows/app-exploration.md`、`workflows/b2b-research.md`、`workflows/business-driven-research.md`、`workflows/competitor-research.md`、`workflows/data-diagnosis.md`、`workflows/product-validation.md`、`workflows/research-planning.md`、`workflows/user-research.md`

**新增文件：**

- B案例独立模板填写产物：`examples/benchmark-b/douyin-competitor-card.md`、`examples/benchmark-b/kuaishou-competitor-card.md`、`examples/benchmark-b/competitor-matrix.md`。
- C案例模板填写产物目录：`examples/mango-mini-game/artifacts/` 下 business-brief、research-plan、problem-tree、data-requirements、竞品卡/矩阵、C端/CP访谈提纲、模拟记录、opportunity-map、validation-plan、business-report，共12份。

未删除 V2.1 文件；原有页面报告 JSON/HTML 渲染器与截图脚本保留。

## 工作流—模板引用关系

| 工作流 | 实际调用模板与动作 | 产物/后续交接 |
|---|---|---|
| Research Planning | 复制填写 `research-plan.md`；按目标生成 `problem-tree.md`；核验每题证据/方法/用途 | Research Plan+问题树决定模块顺序；结果更新计划并进业务报告 |
| Business Driven Research | 填 `business-brief.md`、`problem-tree.md`、Research Plan；研究完复制填写 `business-report.md` 并检查证据ID | 正式业务报告；交 Product Validation；实验结果回写报告 |
| Data Diagnosis | 缺指标/口径/验证数据时实际填写 `data-requirements.md`，回填并登记证据 | 取数需求→数据负责人→证据/问题树→Opportunity Map/报告 |
| Competitor Research | 每个重点对象填写独立 `competitor-card.md`；按同口径填写 `competitor-matrix.md` | 卡片/矩阵→报告附录和 Opportunity Map 的迁移条件 |
| User Research | 填 `user-interview-guide.md`；每位对象用 `interview-record.md` 记录 | 主题/证据ID→问题树、取数需求和机会地图 |
| B2B Research | 填 `partner-interview-guide.md`；每位对象独立填 `interview-record.md`；登记接入观察 | CP证据→问题树、数据需求、机会地图/报告 |
| Product Validation | 填 `opportunity-map.md`，对优先项填 `experiment-plan.md` | 暂定顺序+方案→业务报告；实验后回写证据/机会 |
| App Exploration | 填 `report.md`；需要HTML时按旧 `report.json` 结构运行旧生成器 | 页面报告和截图索引；业务发现回交问题树，不混入业务报告字段 |

## 主 Skill 路由检查

主文件区分产品拆解、竞品调研、业务专项、C/B端研究和完整产品研究；业务专项要求首阶段执行 Research Planning，平台/双边问题调用平台经济参考，数据口径调用指标字典，按需路由其余研究工作流。安全脚本开关及业务报告/页面报告分流也在主文件中说明。

## 三个 Benchmark 实际执行结果

### A｜普通 App 拆解

基于小红书官网电脑版公开页面完成有限范围结构与核心功能拆解，整理可见入口、内容形式、创作中心和证据局限。未登录、未用移动端、未截图，因此完整实机 teardown 未通过。详见 `examples/benchmark-app-teardown.md`。

### B｜小游戏机制研究

基于抖音/快手官方开放平台公开资料完成机制比较、迁移条件和风险；明确官方自述不能证明增长效果。未实测终端推荐流/控制台。详见 `examples/benchmark-competitor.md`。

### C｜芒果小游戏双端增长

按现有模板生成12份填写产物，覆盖业务简报、Research Plan、问题树、Data Requirements、竞品卡/矩阵、双端访谈提纲、合成模拟访谈记录、机会优先级、验证计划和 Business Report。案例数据均为任务书模拟值；模拟访谈不是实际受访者。已给出有依据但暂定的验证顺序及会改变排序的条件。详见 `examples/mango-mini-game/benchmark.md` 和 `artifacts/`。

汇总文件 `examples/benchmark-results.md` 只列目标、执行、清单、问题、通过/未通过项和建议。

## 自动化检查

- **引用路径与闭环：通过。**扫描包内 Markdown 交叉引用 109 项；16个必需工作流—模板调用对齐；目标路径均存在。
- **主 SKILL 路由/模板验证：通过。**工作流均规定调用时机、复制/填写动作、必填内容、信息不足处理、交付物及下一环节。
- **Skill 结构：通过。**`skill-creator` 的 `quick_validate.py` 返回 `Skill is valid!`。
- **Python 语法：通过。**`build_report.py`、`report_lib.py`、`make_shots.py` 执行 `python -m py_compile`。
- **HTML 生成：通过。**用原 `templates/report.json` 和临时1×1 JPEG fixture 运行原生成器，成功生成 15,660 字节 `smoke-v211-final.html` 及配套 Markdown；fixture 只测试渲染链路，不是实际截图。测试文件在工作区 `work/v21-html-test/`，未装入 ZIP。
- **PowerShell：通过门禁/解析测试。**Windows PowerShell Parser 解析 `cap.ps1`、`win_ctl.ps1`、`win_admin.ps1` 均无语法错误；负向测试通过设备输入、截图/UI dump、窗口点击/聚焦、提权必须有显式开关，以及截图/日志拒绝覆盖。测试没有调用ADB点击、桌面窗口点击、UAC或实际提权。
- **ZIP：通过。**归档完整性检查通过；包含58个文件，其中12份C案例填写产物；不含 Python 缓存或 HTML 测试临时文件。

## 未通过项目与已知限制

- A：真实移动端页面、页面树截图和互动流程没有在设备上执行；只完成官方网页范围拆解。
- B：当前版本C端推荐/游戏体验和登录后开发者控制台未实测，机制效果未因果验证。
- C：没有内部数据、真实用户/CP招募或访问，所有经营输入/访谈均是合成演练；现实根因和立项排序仍未知。
- PowerShell：只验证语法和拒绝路径，未在实际 Android/Windows 客户端执行正向输入、截图、UAC/管理员权限流；UAC 与进程行为待目标环境人工验证。
- HTML：生成成功基于占位 JPEG，未核验真实业务截图排版和图片质量。
