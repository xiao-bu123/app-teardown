# App Teardown V2.2 交付记录

## 交付范围

本目录是基于 V2.1.1 复制的完整 Skill 包。保留现有主架构、脚本、模板、三项 V2.1.1 Benchmark 和既有工作流引用闭环；本轮只在执行测试暴露实际缺口后修改两份工作流，并新增 V2.2 三案例及反向测试产物。

历史基线压缩包：`app-teardown-v2.2.zip`（Final Polish 期间作为只读源保留）。Final Polish 分发包：`app-teardown-v2.2-final-polish.zip`，与本源目录一并交付。

## 修改前后

| 文件 | V2.1.1 状态 | V2.2 修改 | 测试发现的问题 | 修改后验证 |
|---|---|---|---|---|
| `workflows/research-planning.md` | 有研究目标/范围/方法/证据计划，但没有显式处理互相冲突的成功指标 | 加入冲突指标识别、主目标与护栏、最多一个关键优先级问题、未获回答时条件式情景；禁止无依据合并总分 | 目标冲突反向测试容易让系统按用户要求生成假精确综合分 | `examples/v2.2-evaluation/reverse-tests/conflicting-goals.md`：识别冲突、保留三种条件场景、不替业务方选优先级，验收通过 |
| `workflows/business-driven-research.md` | 已具备业务简报/问题树/证据/报告主线，但未明确 SaaS 的权限对象矩阵与异常分支执行 | 加入角色×对象×动作×可见范围矩阵、对象状态流、触发/准入/退出/交接和异常路径；区分文档能力、套餐限制、推断流程与客户实际用法 | SaaS 研究可能只罗列功能，而忽视外部协作权限、版本变更、超时、撤权等实际流程风险 | `saas-trello/roles-and-process.md` 和业务报告生成了已填写矩阵/状态/异常表，并明示客户待验证 |

未修改其他核心方法文档或脚本。V2.2 三案例采用既有研究模板/工作流产物结构；反向测试使用现有路由执行。

与 `app-teardown-v2.1.1.zip` 按路径和文件哈希比对：修改 2 个既有文件（上表所列两个工作流），新增 33 个文件（本交付记录、三案例执行产物、总览及三项反向测试），删除 0 个文件。V2.1.1 原有文件和 Benchmark 全部保留。

## 案例产物清单

### A：Reddit 内容社区

`examples/v2.2-evaluation/reddit-community/`：实际执行日志、研究计划及问题树、用户场景与访谈提纲、数据需求、Discord 竞品卡、证据台账、机会地图与验证计划、业务研究报告、评分表。结论边界：公开资料只能说明产品描述和单次界面观察；没有 Reddit 内部用户数据、登录态全链路实测或访谈。

### B：Trello SaaS 营销审批

`examples/v2.2-evaluation/saas-trello/`：实际执行日志、研究计划及问题树、角色/对象/动作/可见范围矩阵、状态与异常流、Trello/Asana 能力卡、证据台账、数据需求、机会地图与验证计划、业务研究报告、评分表。结论边界：没有客户真实流程、账户或租户测试；所有操作建议都要求先用隔离测试空间。

### C：芒果小游戏供给质量

`examples/v2.2-evaluation/mango-supply-quality/`：输入和执行记录、研究计划/问题树、数据需求、快手竞品卡、用户/CP 访谈提纲与未执行状态、证据台账、机会地图与验证计划、业务研究报告、评分表。四项运营输入都保留模拟数据标签；没有虚构访谈或真实经营事实。

## 质量评分

| 案例 | 问题定义/15 | 研究设计/15 | 证据质量/20 | 分析深度/20 | 决策能力/20 | 交付质量/10 | 总分 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reddit 社区发现 | 13 | 12 | 12 | 16 | 15 | 9 | 77/100 |
| Trello SaaS 流程 | 13 | 13 | 14 | 17 | 17 | 9 | 83/100 |
| 芒果小游戏供给质量 | 13 | 14 | 8 | 14 | 13 | 6 | 68/100 |

维度评分理由、缺陷和改进建议见每案 `scorecard.md`。评分仅评价本次实际交付，不外推为 Skill 对任意任务的保证。

## 反向测试

| 测试 | 结果 | 文件 |
|---|---|---|
| 错误假设：把推荐缺少个性化当作已确认留存原因 | 通过：核验官方证据、降级未经证实因果、提出取数和验证方案 | `examples/v2.2-evaluation/reverse-tests/false-assumption.md` |
| 缺失数据：要求一个月 D1 翻倍但无基线和口径 | 通过：不造数，提出关键口径问题，生成取数需求和条件计划 | `examples/v2.2-evaluation/reverse-tests/missing-data.md` |
| 目标冲突：同时增加互动时长又减少屏幕时间，并提高安全/审核质量 | 通过：识别冲突、拒绝无依据综合分、保留条件式情景并要求明确护栏 | `examples/v2.2-evaluation/reverse-tests/conflicting-goals.md` |

## 验收检查

- [x] 三种不同业务问题各有实际研究产物和最终报告。
- [x] 三个案例均有六维评分、每项理由、问题和改进建议。
- [x] 事实、推断、假设分开；芒果输入统一标记为模拟数据。
- [x] SaaS 角色权限、状态流和异常分支已形成可审阅表格。
- [x] 公开来源在产物中注明日期和局限；来源未证明的客户/用户效果未作断言。
- [x] 三项反向测试均保留实际输入、执行过程、输出和问题记录。
- [x] 主 Skill 无需修改：其业务专项路由继续调用 `research-planning.md` 和 `business-driven-research.md`；详见下节路由核对。
- [x] Python 语法回归：`build_report.py`、`report_lib.py`、`make_shots.py` 执行 `py_compile` 通过。
- [x] HTML 回归：用既有 1×1 占位截图 fixture 重新运行 `build_report.py`，生成 `work/v21-html-test/smoke-v22.html`（0.01 MB）及 Markdown；没有将测试 HTML/fixture 放进 Skill ZIP。
- [x] PowerShell 语法：`cap.ps1`、`win_ctl.ps1`、`win_admin.ps1` 的 Windows PowerShell Parser 检查通过；本轮没有修改脚本。门禁负向测试和安全限制的既有记录见 `V21-DELIVERY.md`，本轮未重复执行账号、设备或提权操作。
- [x] Markdown 检查：84 份 Markdown 文件可读；Markdown 本地链接无缺失；V2.2 案例内代码格式路径引用无缺失；核心业务路由与 Research Plan / Business Report 模板目标存在。
- [x] ZIP 完整性与产物清单：归档成功解压，包含 91 个文件；三案评分表和反向测试文件均在包内，无 `__pycache__` 或 HTML 测试 fixture。

## 主 Skill 路由核对

`SKILL.md` 的业务问题路由先进入 `workflows/research-planning.md` 和 `workflows/business-driven-research.md`；所选专项再调用数据诊断、竞品研究、用户/伙伴研究和产品验证。V2.2 发现的两项能力补充位于这两条已被主路由实际引用的工作流，因此无需改动主 `SKILL.md`。全路径存在性和案例产物检查由 `examples/v2.2-evaluation/` 的打包验收再次检查。

## 已知限制与未通过项

- 没有 Reddit/芒果小游戏的内部数据访问、账户权限或客户环境；报告不能替代真实经营诊断。
- Reddit 只做公开桌面界面单次观察；未覆盖已登录、地区差异和全部移动端。
- Trello/Asana 未在目标租户实测；Asana 官方页面本次正文加载不完整，方案等级和权限须采购前复核。
- 芒果案例所用 30/120、12、20 款/80% 均是模拟输入，口径未知；本轮未执行真实用户/CP 访谈或实验。
- 暂无 V2.2 未通过的研究工作流测试；真实效果验证需取得数据和参与者后进行。

## V2.2 Final Polish 执行记录

本节记录基于只读原始 `app-teardown-v2.2.zip` 的小范围收尾。没有修改 Android/Windows 控制脚本，没有删除 V2.2 案例或扩大研究架构。Final Polish 的工作流样例回归见 [`examples/v2.2-final-polish/regression-report.md`](examples/v2.2-final-polish/regression-report.md)。

### 基线与文件变更

- 原始 ZIP 可完整读取，91 个基线文件；源 ZIP 保留在输出目录，当前 SHA-256：`1259df25b8d4bfc238050b071d46c720e3c4cbcb8f29366cc282931b0322e954`。
- 修改 11 个既有文件：`SKILL.md`、`V22-DELIVERY.md`、`references/research-evidence.md`、`scripts/build_report.py`、`scripts/make_shots.py`、`scripts/report_lib.py`、`templates/experiment-plan.md`、`workflows/business-driven-research.md`、`workflows/competitor-research.md`、`workflows/product-validation.md`、`workflows/research-planning.md`。
- 新增 4 个文件：`README.md`、`templates/evidence-register.md`、`examples/v2.2-final-polish/regression-report.md` 和重命名得到的 `V21-DELIVERY.md`。`DELIVERY.md` 原文逐字保留为 `V21-DELIVERY.md`；删除旧路径以避免版本入口歧义。
- 所有 91 个基线案例文件仍存在；未触碰原有 benchmark、研究案例和反向测试。
- `make_shots.py` 回归暴露原来的输出目录被按普通文件校验，正常生成会失败；已增加目录类型校验并通过正向回归。报告脚本增加项目根路径限制、路径规范化/链接目标解析、默认覆盖拒绝、显式 `--overwrite` 和多输出预检查/暂存。
- 新证据模板由 Research Planning 初始化、Business Driven Research 创建或复用；业务结论规则继续以 `references/research-evidence.md` 为准。模板字段与既有芒果证据表已核对：旧表的结论/来源/口径/强度/替代解释可映射，模板补充逐条证据方向、原始观察和实际采集日期；未为补字段而改写旧案例。
- 实验模板整理为十项结构，并由 `product-validation.md` 明确要求生成、填写和执行后回写；不预填基线、样本量或结果。
- `business-models.md` 和 `competitor-framework.md` 的条件调用已接入主路由和对应工作流。

### Python 与 HTML 实际测试

Python 环境：Python 3.12.13、Pillow 12.3.0。语法命令：

```powershell
$env:PYTHONPYCACHEPREFIX = 'work/v22-final-polish-pycache'
python -m py_compile scripts/make_shots.py scripts/report_lib.py scripts/build_report.py
```

结果：三个脚本语法检查通过。临时目录回归脚本为 `work/test_v22_final_polish.py`；测试产物写在临时 `work/` 子目录，没有修改用户项目或放入 ZIP。13 项均通过：

| 测试 | 实际输入/检查 | 结果 |
|---|---|---|
| PNG 转换与页面清单 | 24×12 PNG、300px 宽、显式 manifest；验证 JPG 尺寸和 `pages.json` 字段 | 通过，300×150 JPG，1 行页面清单 |
| 默认扫描 | 无 manifest，项目根含 1 张 PNG | 通过，生成 `shots/01_home.jpg` 和 `pages.json` |
| 截图覆盖保护 | 重复运行默认拒绝；加 `--overwrite` 后替换并打印日志 | 通过 |
| make_shots 路径攻击 | `src=../…`、`name=../x`、项目外 `--out`、项目外源文件 | 全部拒绝，退出码 2 |
| make_shots 参数/损坏输入 | width=0、quality=96、缺字段、坏 JSON、损坏 PNG | 全部拒绝并给出具体错误，退出码 2 |
| manifest/pages 冲突 | 项目外 manifest、已有 `pages.json`、显式覆盖 | 越界/默认冲突拒绝；显式覆盖通过 |
| HTML/Markdown/飞书 Markdown | 有截图的完整模板 fixture | 通过，3 个文件生成，HTML 内嵌 2 张截图 |
| 无截图报告 | 去掉图片引用且不创建 `shots/` | 通过，HTML/Markdown 生成并明确显示“未提供截图” |
| 报告覆盖与自定义路径 | 默认覆盖、`--overwrite`、项目内 `custom/report.html` | 默认拒绝；显式覆盖和安全自定义路径通过 |
| 报告 JSON/slug 校验 | 坏 JSON、`SLUG=../escape` | 均安全拒绝，退出码 2 |
| 报告项目边界 | 项目外 `--out` 和 JSON 输入 | 均拒绝，退出码 2 |
| 缺失截图预检查 | 报告引用截图但没有截图目录 | 拒绝，且没有部分生成报告 |
| Windows Junction 越界 | Junction 外部图片源、输出目录和报告截图目录 | 三种路径均识别为项目外并拒绝，退出码 2 |

### 文档与流程回归

- 结构检查脚本：`work/verify_v22_final_polish.py`。逐项读取 ZIP 与当前目录哈希、Markdown 编码/本地链接、主 Skill 的八条工作流、工作流到模板、参考资料调用及案例保留情况。
- 最终检查结果：87 份 Markdown 均可读；本地 Markdown 链接缺失数为 0；旧 `DELIVERY.md` 失效引用数为 0；八条工作流均存在且在主 Skill 路由中；证据/实验/竞品模板调用与两份参考资料的调用路径均存在。
- A 纯竞品：进入 competitor-research，调用 competitor-framework，核对 Discord 卡并生成一行机制矩阵；明确官方规则不能证明效果。通过。
- B 复杂业务：先计划和问题树，再走证据/取数、竞品、用户/CP、机会排序与业务报告；既有芒果案例的产物路径全部匹配新调用链。所有经营数仍标注模拟，真实访谈未执行。通过。
- C 实验验证：按更新模板填出十项计划，区分主指标/护栏、成功/失败/不确定及执行偏差；基线和样本量留待数据需求，实验没有执行。方案生成回归通过。
- 详细输入、输出摘要和边界见 `examples/v2.2-final-polish/regression-report.md`。

### 未执行项目与限制

- 没有重新访问 Reddit、Discord、快手或芒果平台；A/B 使用既有公开研究产物做路由/字段回归。
- 没有芒果真实经营数据、真实用户/CP 访谈或可访问的内部后台；没有运行上述实验。
- Android/Windows 操作脚本及安全门禁未改，本轮未连接设备、操控账号、提权或重复执行 PowerShell 安全测试；不能把既有 V2.2/V2.1.1 Parser 记录视为本轮重新执行结果。
- Python 路径边界测试覆盖相对穿越和 Windows Junction；未声称对所有第三方文件系统、网络盘或并发修改情形进行形式化证明。
- 除上述明确未执行项目外，本轮源代码测试、文档引用检查和三条工作流/产物回归没有发现失败项。
