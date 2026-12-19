# App Teardown｜Product Research Workbench

**当前版本：**V2.2（Final Polish 收尾版）  
**定位：**供产品经理使用的产品研究工作台，以业务决策为起点，按需组合业务诊断、竞品研究、用户/合作伙伴研究、数据分析、产品拆解和验证设计。

V2.2 已完成公开资料研究与研究准备能力的阶段性验收。**真实业务价值仍未完成验证**：研究环境是否有内部数据、真实用户/合作伙伴访问和实际产品权限，取决于具体项目；本 Skill 不承诺自动取得这些证据或替代业务决策人。

## 适用场景

- 需要先定义业务决策，再诊断供给、分发、转化、留存、收入或合作伙伴经营问题。
- 比较直接竞品、用户替代方案、商业模式标杆或可迁移机制。
- 规划 C 端用户、B 端 CP/合作伙伴访谈与行为观察。
- 在授权环境中拆解 Android App 或 Windows 客户端的页面、状态、交互和可见机制。
- 设计机会优先级、指标、验证试点或实验计划。

用户只要求页面拆解时走拆解路径；纯竞品问题不强制执行完整业务计划。复杂业务研究先生成计划，按需组合工作流。

## 核心能力

- 业务简报、Research Plan、Problem Tree 和证据/数据需求。
- 事实、推断、假设、机会分开记录；关键结论可追溯到证据 ID。
- 竞品卡、竞品矩阵、访谈提纲/记录、指标口径和证据登记。
- Opportunity Map、Experiment Plan 和 Business Report；页面拆解报告继续独立使用 `report.md` / `report.json`。
- Android adb 截图/观察、Windows 窗口捕获、截图整理和 HTML/Markdown 页面报告生成。

## 使用入口

安装时保留压缩包内唯一的 `app-teardown-v2.2/` 根目录，并从 [`SKILL.md`](SKILL.md) 进入。Skill 会根据任务路由到 `workflows/`，再按需读取 `references/` 和 `templates/`。

目录结构：

```text
app-teardown-v2.2/
├── SKILL.md
├── README.md
├── workflows/       # 8 条研究工作流
├── references/      # 研究方法、指标、证据和安全边界
├── templates/       # 研究产物与页面报告模板
├── scripts/         # Android/Windows 操作辅助、截图与报告构建
├── examples/        # Benchmark、案例和反向测试
├── V21-DELIVERY.md  # V2.1.1 历史交付记录
└── V22-DELIVERY.md  # V2.2 交付记录与 Final Polish 说明
```

## 环境要求

- **Android 研究：**Windows + PowerShell、Android Debug Bridge（adb）和用户授权的测试设备/账号。只在授权设备上执行；先读 `references/android.md`。
- **Windows 客户端研究：**Windows PowerShell 5.1。窗口捕获/点击和管理员辅助脚本有独立确认开关；提权还需用户确认 Windows UAC。先读 `references/windows.md`。
- **截图/报告工具：**Python 3 和 Pillow；按需用 `scripts/make_shots.py` 将项目 PNG 转为 JPEG，再用 `scripts/build_report.py` 构建 HTML 和 Markdown。Python 依赖未随 ZIP 安装。
- **只做桌面资料研究：**无需 Android 设备或 Windows 客户端权限；浏览器/数据权限由研究者按组织规则管理。

## 安全使用

- 只使用用户授权的测试项目、设备和数据。不要读取或导出密码、Cookie、令牌等认证信息。
- 不在真实账号执行支付、发验证码、注销/改账号、授予系统权限或生产发布等操作。
- `cap.ps1`、`win_ctl.ps1` 和 `win_admin.ps1` 的开关与安全门禁按对应参考文档使用；不得绕过门禁。
- Python 报告脚本的输入和输出路径必须位于所选项目目录内。已有 JPG、`pages.json`、HTML 或 Markdown 默认拒绝覆盖；只有明确传入 `--overwrite` 才会替换，运行前先检查目标文件。
- 访谈须获得相应同意；使用最小必要字段并脱敏。未执行的访谈不能生成虚构记录。

## 如何阅读案例与 Benchmark

- [`examples/benchmark-results.md`](examples/benchmark-results.md)：A 普通 App 拆解、B 小游戏竞品机制、C 芒果小游戏双端增长的汇总。
- `examples/benchmark-b/`、`examples/mango-mini-game/`：竞品卡、矩阵及芒果案例填写产物。
- `examples/v2.2-evaluation/README.md`：Reddit、Trello、芒果小游戏三案例，以及“错误假设、缺失数据、目标冲突”三项反向测试。
- 案例中的模拟数据与示例输出只用于验证工作流，不代表真实企业数据或 Skill 对所有研究结果的保证。

- [`examples/v2.2-final-polish/regression-report.md`](examples/v2.2-final-polish/regression-report.md)：本次纯竞品、复杂业务诊断、实验验证三条流程的路由与产物回归记录。

## 能力边界

- Skill 提供研究设计、结构和执行辅助，不会自动获得内部数据、账号、后台、客户访谈或真机权限。
- 官方资料可证明公开声明或文档机制，不单独证明用户采用、经营效果或因果关系。
- 竞品机制不能脱离本产品用户、流量、供给、组织和成本条件直接迁移。
- V2.2 的真实业务价值仍需在获得授权和真实证据后验证；对样本、统计口径和未执行步骤应明确披露。

## 版本记录

- [`V21-DELIVERY.md`](V21-DELIVERY.md)：保留的 V2.1.1 历史交付记录。
- [`V22-DELIVERY.md`](V22-DELIVERY.md)：V2.2 基线与本次 Final Polish 修改/测试记录。

