# 校园信息广场 V1.0设计与工程资料

本仓库资料依据首轮100项实际选择整理。第100项选择C：V1.0冻结、受控变更、M0–M6分阶段交付。首版为完整核心版，只交付P0/P1；P2保留后续。原分享对话来源及每项问答见来源证据。

这是设计资料和可复制工程文档，未包含已实现小程序、后端、数据库、CI或实际GitHub任务，未进行业务测试、部署或取得上线资格。Word检查只是文档排版检查。

## 阅读顺序

1. [正式PRD](docs/PRD.md)与[100项决策矩阵](docs/requirements/DECISION_MATRIX.md)。
2. [技术架构](docs/TECHNICAL_ARCHITECTURE.md)、[数据库设计](docs/DATABASE_DESIGN.md)。
3. [工程规范](docs/ENGINEERING_STANDARDS.md)、[AGENTS](AGENTS.md)与[变更管理](docs/decisions/CHANGE_CONTROL.md)。
4. [Codex分阶段方案](docs/CODEX_DEVELOPMENT_PLAN.md)、[工程任务](docs/tasks/TASK_BACKLOG.md)、[任务模板](docs/tasks/TASK_TEMPLATE.md)及[实际进度](PROJECT_PROGRESS.md)。
5. [UI交互](docs/design/UI_AND_INTERACTION.md)、[测试计划](docs/testing/TEST_PLAN.md)、[发布门禁](docs/deployment/RELEASE_CHECKLIST.md)及[M0输入核实](docs/requirements/OPEN_ITEMS.md)。

## 使用方式

将repository目录中的内容复制到实际代码仓库根目录，保留AGENTS.md和PROJECT_PROGRESS.md。它不会自动创建任何外部Issue、启动服务或部署。代码目录、依赖及检查入口在M0依据已授权项目建立，所有占位参数在真实使用时填写。

Word与Markdown内容对应，Word用于编辑和评审，仓库Markdown用于持续维护；任一格式实质变化应同步另一格式并登记版本。D001–D100记录原决定，任务编号是工程拆分，不重新编号原决定。原文推荐项不等于用户选项。

非关键字段、路径和内部实现依D100细化，核心范围、匿名隐私、审批与生产安全改变先做影响分析再取得用户批准。保留旧版本及来源。不得把文档存在、计划或测试模板当作实现、审核通过或上线资格。

## 资料来源与版本

[来源证据](docs/requirements/SOURCE_EVIDENCE.md)保存用户选择、所选方案、确认细节、原消息ID和源HTML哈希。D029题号笔误按原对话说明处理，D028保持A；D100重复C只计一项。整理日期为2026年10月14日，属于资料编制日期，不伪造原对话发生时间。

包内manifest_sha256.txt用于核验交付文件完整性，不证明内容已获人工验收或产品通过测试。
