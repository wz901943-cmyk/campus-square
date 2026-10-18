# M0-12｜本地质量检查与CI入口

**当前：本地检查通过；远端发布待明确授权，尚无PR/远端CI。** 详见 [当前验证状态](VALIDATION_REPORT.md)。

本轮由负责人“那你开始吧”启动，基准为已合并PR #26的 `4e4fdd87b6306ae744cec3bd4f8c7d471d70f998`，独立分支 `feat/m0-12-quality-ci`。仅工程质量保障，未进入M0-13～15或M1。

统一入口：`uv run --locked --all-packages python scripts/quality.py`；首次依赖准备为 `uv sync --locked --all-packages`、根目录与apps/admin分别 `npm ci --ignore-scripts`，以及apps/mobile中 `flutter pub get --enforce-lockfile`。Windows沿用M0-11的隔离工具目录，先按原 `scripts/use-toolchain.ps1` 选择会话工具，不改系统PATH或代理。Python 3.13.16、uv 0.13.1、Node 24.22.0、npm 11.19.1、Flutter 3.47.5 / Dart 3.13.4；工具新增依赖精确锁定。

| 入口 | 实际保障范围 |
|---|---|
| `--group guards` | 当前文件秘密识别、需求D/任务与代码关联、68个设计schema及合成正负例、匿名/公开身份白名单、CI权限和完整18源知识快照 |
| `--group python` | Ruff格式/静态、Mypy严格类型、既有骨架6例与临时材料门禁测试 |
| `--group admin` | Prettier、TypeScript严格检查与Vue/Vite空壳构建 |
| `--group mobile` | Dart格式、Flutter分析与既有1个空壳组件用例；无原生构建 |
| `--group security` | uv共享锁Windows/Linux目标审计、两份npm锁审计、Pub托管依赖OSV查询；有漏洞、服务失败/不完整即阻断 |
| 默认 `--group all` | 顺序执行上述全部；首次失败非零退出，锁前后哈希核对 |

六层用例组织见 [tests范围](../../../tests/README.md) 与 [.quality映射](../../../.quality/requirements.json)。241条业务用例仍全部not_run；无业务覆盖率和空用例100%声明。合同检查使用M0-06的设计产物及合成输入，既非真实API测试也不补齐3项开放业务合同。

CI由 `.github/workflows/quality.yml` 提供：既有仓库的main目标PR及main推送，单个ubuntu-24.04标准临时runner、30分钟上限，只有contents:read；官方Actions固定完整提交、checkout不持久保存凭据。无Secrets引用、OIDC、部署、私有runner、环境权限、Apple账户、付费采购或外部项目自动化。Flutter从既有批准的精确framework提交检出到runner临时目录。未修改main保护、套餐或账单；本轮读取main protected=false，故检查失败会使workflow失败，但未声称GitHub已经强制禁止绕过合并。

[验证与失败记录](VALIDATION_REPORT.md)、[证据规则](EVIDENCE_AND_LIMITS.md)、[授权记录](evidence/task_record.json)。远端实际运行状态另按GitHub回读记录，配置文件存在不等于CI已通过。交付中文Draft PR，不代作独立人工APPROVE，不合并；最终远端HEAD和PR编号在创建后记录。
