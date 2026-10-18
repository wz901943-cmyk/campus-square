# M0-10｜测试设计与M1–M6依赖修正

状态：测试与依赖设计通过委托助手验收；业务用例全部not_run。基准为实时核验PR #23合并提交 `b7309f22e539f0ed290f40e571dcc6a3dc4729d1`；分支 `docs/m0-10-test-design`。负责人“开始下一步吧”启动本轮，沿用委托验收和检查/审查通过后普通合并指令，仅当前准备设计。

交付241条六层计划用例、原35扩展子REQ与100D的追踪路线、18原关键用例对应、57节点依赖图、7阶段门禁、8类环境/合成fixture及8项测量/待批阈值。35条不是全项目需求分母，100D映射不是功能覆盖率或实现率。所有业务用例未执行，实际结果、执行人、证据均空。

| 入口 | 用途 |
|---|---|
| [需求任务测试矩阵](REQUIREMENT_TASK_TEST_MATRIX.md) | 原REQ/P级/阶段及六层适用说明 |
| [用例目录](CASE_CATALOG.md) | 每条计划的步骤、预期、门禁与未来证据 |
| [依赖修正](DEPENDENCY_CORRECTIONS.md) | responses基础前移M2，原文件保留 |
| [任务依赖](TASK_DEPENDENCY_PLAN.md) | 私有文件/审核/举报/反馈等前置 |
| [阶段门禁](STAGE_GATES.md) | 真实闭环与负责人结论，不能自动推进 |
| [环境与数据](ENVIRONMENT_AND_FIXTURES.md) | 合成/模拟/真实条件分列 |
| [设备性能恢复](DEVICE_PERFORMANCE_RECOVERY_METHODS.md) | 测法/分母/候选与待批目标 |
| [证据规则](EXECUTION_AND_EVIDENCE_RULES.md) | 未来执行记录、失败/阻断与防伪 |
| [合同缺口](CONTRACT_GAPS.md) | 搜索、公告、处罚申诉接口需先补齐 |
| [来源](SOURCE_TRACEABILITY.md) | 132项原字节/精确行与官方资料 |
| [验证](VALIDATION_REPORT.md) / [最终验收](FINAL_ACCEPTANCE.md) / [阶段出口](STAGE_EXIT_REPORT.md) | 设计审计与真实业务执行分开 |

M0-09的20外部缺口、6APP待决、14平台风险及M0-06门禁保留。M0-07用途期限批准不改；没有阈值、设备/预算、供应商、敏感权限或新阶段承诺批准。无运行环境/CI/业务代码、真实数据、迁移、采购或生产操作。静态图/表审计不能替代功能、数据库并发或设备验收。
