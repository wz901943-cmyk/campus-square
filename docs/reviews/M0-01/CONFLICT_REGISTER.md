# M0-01 冲突、歧义与来源缺口登记

日期：2026-10-15（Asia/Shanghai）。登记基准：`ddd80c01f4442d820593e961e6999f77894e0aad`；任务分支：`docs/m0-01-baseline-trace`。本文件只登记已有证据、当前时点差异和后续归属，不改写冻结决定，不实施 M0-02 及以后任务。

机器可读权威登记为 [evidence/conflicts.json](evidence/conflicts.json)，本文按同一数据生成，二者应同步更新。历史原文见 [M0-00 审查报告](../M0-00/REVIEW_REPORT.md)、[风险清单](../M0-00/RISK_REGISTER.md)和[任务顺序](../M0-00/TASK_EXECUTION_ORDER.md)。

## 当前批准边界

[真实后续批准记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)记录了用户于 2026-10-15 明确确认 M0-00 审查材料验收通过，同意任务拆分作为后续工作依据，并单独授权 M0-01。评论作者 `wz901943-cmyk`，评论记录时间为 `2026-10-15T14:26:51Z`（北京时间 `22:26:51+08:00`）；这是交接记录，不是 GitHub PR Review，也不把评论时间冒充未给出的用户原话精确发出时间。批准范围与原文另见 [approval_record.json](evidence/approval_record.json)。

该事件不批准全部候选产品方案，不关闭 R01–R17，不代表 M0 整体完成，不批准 M0-01 本身验收、M0-02+、业务验证、部署或上线。M0-00 历史验收空字段保留为当时记录，本次只追加当前事件。PR #3 的合并事件（`2026-10-15T13:06:54Z` / 北京时间 `21:06:54`）与后来材料验收分别记录。

## 登记口径与状态

共 **37 项**：F01–F13 共 13 项、R01–R17 共 17 项、当前补充 CF-H01–CF-H07 共 7 项。当前状态：`open` 33 项、`registered` 3 项、`current_status_corrected` 1 项。17 项历史风险全部为 `open`。发现与风险可以指向同一底层问题，但保留各自历史编号，不用去重抹去原记录。

- `open`：产品、设计、依赖、权限或真实外部证据仍待处理；不等于阻断所有文档任务。
- `registered`：本次完成来源/时点/歧义的真实登记；不表示相关产品设计或风险已解决。
- `current_status_corrected`：仅在活动文档已实际同步并有验证证据后用于当前状态修正，不用于关闭历史产品或设计风险。
- `resolved`：仅在所需后续交付、验证与必要人工批准真实齐备后使用，必须附关闭证据；本次没有任何一项标为该值。

严重度 `critical/high/medium/low` 是工程审查分类，不改写 P0/P1/P2。责任人、审批人、期限、未产生的 Issue/PR 不推定；未指定字段应为 `null`。`source_A/source_B` 分清来源角色；活动文档历史行号必须绑定基准提交；历史报告的行号仍指向不变文件。

## 历史发现 F01–F13

### F01｜open｜high

**问题：** 评价有决定、无明确首版清单，不能直接编码

**关联：** D014, D035, D059, D098；受影响阶段 M0, M4。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:135 的原文证据：PRD:84；矩阵:24；范围:11；任务:35

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:135 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-02 出子范围与影响单，用户确认；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用户对首版评价/信用子范围及影响明确批准；工程验收另记。

**后续任务：** M0-02, M0-06, M0-08, M0-10, M4。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:135](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F02｜open｜high

**问题：** 评论八项未映射；任务只有评论回复，不能覆盖完整选择

**关联：** D024, D059, D098；受影响阶段 M0, M3。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:136 的原文证据：矩阵:34；数据库:37/47；任务:19

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:136 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-02 逐项列入 P1/P2/待定并验收；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用户逐项确认评论八类能力首版/后续；匿名与内容安全P0不得下调。

**后续任务：** M0-02, M0-06, M0-08, M0-10, M3。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:136](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F03｜open｜high

**问题：** 视觉规范“初稿待最终确认”，又称参考图已确认；固定兔子形象与无专属吉祥物存在解释风险，尚不能判定已违约

**关联：** D029, D040, D089；受影响阶段 M0, M2, M3, M4。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:137 的原文证据：UI设计:3–5/51–53；D040 矩阵:50；UI交互:19

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:137 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-03 核验参考图版本/来源；确认兔子仅普通装饰，若要专属角色则需变更批准；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用户确认具体UI版本及普通插画定位；素材权利依据需可核验；专属角色变化须D040变更批准。

**后续任务：** M0-03, M2, M3, M4。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:137](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F04｜open｜high

**问题：** M1 认证依赖文件，文件主模型和安全实现标在 M2

**关联：** D010, D054, D081；受影响阶段 M0, M1。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:138 的原文证据：数据库:27/33/68；任务:12/17

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:138 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-08/10 明确 M1 必需文件元数据、私有证据及安全能力；M2 扩展帖子图片；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 未来模型/依赖评审及任务验收；真实敏感资料收集另依政策与授权。

**后续任务：** M0-08, M0-10, M0-14, M1。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:138](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F05｜open｜high

**问题：** 公告、基础反馈有 P1 目标，但缺明确持久化模型和权限

**关联：** D019, D033, D058；受影响阶段 M0, M2, M4。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:139 的原文证据：数据库表清单；任务:25；矩阵:43/68

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:139 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-08 补领域设计，后续分配真实实施任务；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 未来模型及权限评审；新增数据用途或权限变化须用户批准。

**后续任务：** M0-08, M0-10, M0-14, M2, M4。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:139](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F06｜open｜critical

**问题：** M2 含举报；后台举报在 M4；POST 依赖顺序早于 MOD，P0 容易晚到

**关联：** D012, D046, D047, D081；受影响阶段 M0, M2, M3, M4。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:140 的原文证据：方案:29；任务:16–17/25

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:140 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-10 区分开发顺序与验收依赖：发帖放行必须有审核；M2/M3 有最小举报处理能力，M4 汇总治理；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用户确认受影响阶段承诺变化；必要审核/举报门禁不可因排期绕过。

**后续任务：** M0-06, M0-10, M2, M3, M4。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:140](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F07｜open｜high

**问题：** 分享卡片、小程序码、海报为 P1，泛称“分享”易遗漏具体产物；阶段映射 M2/M6 与任务 M3 不一致

**关联：** D020, D099；受影响阶段 M0, M2, M3, M6。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:141 的原文证据：矩阵 D020:30；任务:15–22

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:141 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-02/10 补三种产物与平台条件；M2准备，M3联通社交，M6验证传播；不自动改既定里程碑；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 三种分享产物和平台条件需任务明确；阶段承诺变化由用户批准。

**后续任务：** M0-02, M0-10, M2, M3, M6。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:141](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F08｜open｜high

**问题：** 私信图片在已选方案中，但基础聊天任务未明确是否首版，不能当作已读等增强一起延期

**关联：** D017, D045, D081；受影响阶段 M0, M3。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:142 的原文证据：矩阵 D017:27；架构:67；任务:20–21

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:142 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-02 明确图片子范围；若首版补文件、权限、审核与测试；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用户明确私信图片首版子范围；不得套用增强聊天P2结论。

**后续任务：** M0-02, M0-06, M0-07, M3。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:142](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F09｜open｜medium

**问题：** 基础反馈记 M6，另文档记 M4；实现时间与试用运营没有区分

**关联：** D058, D099；受影响阶段 M0, M4, M6。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:143 的原文证据：矩阵 D058:68；方案:41；任务:25

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:143 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-10 建议明确 M4 提供基础反馈闭环、M6收集处理；建议投票仍 P2，若改变阶段承诺则审批；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用户确认涉及阶段承诺变化的结论；建议投票仍保留P2。

**后续任务：** M0-10, M4, M6。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:143](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F10｜open｜high

**问题：** 字段字典未逐分类闭合；活动/报名混行，发布排序字段不明；拼车剩余名额可能误导为自动预订

**关联：** D006, D013, D025, D050, D051；受影响阶段 M0, M2, M4。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:144 的原文证据：数据库:44–45；UI设计:123/136；查询索引:104

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:144 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-08 分实体、基数、必填及状态；未批准前不承诺拼车自动占座；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 字段与实体可在未来工程授权内细化；新增拼车占座/订单功能必须用户明确批准。

**后续任务：** M0-06, M0-08, M2, M4。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:144](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F11｜open｜high

**问题：** 生命周期主要任务排 M5，但 M1 已接触敏感资料；不能等 M5才考虑用途权限及删除

**关联：** D044, D065, D082, D083；受影响阶段 M0, M1, M5。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:145 的原文证据：任务:26；方案:23/47；D082

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:145 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-07 先定政策，M1起落实相关钩子，M5验收恢复与清理全链路；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 用途、期限及删除政策需真实责任人/用户批准；不得编造法定天数。

**后续任务：** M0-07, M0-08, M0-10, M1, M5。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:145](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F12｜open｜medium

**问题：** M0 交付初始迁移、环境、质量入口，但四个粗任务缺独立归属和退出证据

**关联：** D068, D069, D071, D092, D099；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:146 的原文证据：M0方案:17；任务:7–10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:146 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** 按新任务表拆为 M0-01–15；保持对原四任务的映射；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** M0-00任务拆分已被用户接受作为后续依据；每项实施仍须单独授权并验收，尚未完成依赖和退出证据。

**后续任务：** M0-01, M0-04, M0-09, M0-10, M0-11, M0-12, M0-13, M0-14, M0-15。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:146](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

### F13｜open｜medium

**问题：** 原包清单未含 UI 新规范，参考图与确认记录未随资料提供；不能推断其确认效力

**关联：** D029, D040, D071, D092；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/REVIEW_REPORT.md:147 的原文证据：README:19；原包manifest；UI设计:3–5

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md:147 的审查判定与建议；任务归属见 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md，不是已实施结论。

**本次处理与拟解决：** M0-01/03 建版本和来源登记；若实质更新五份设计需安排 Word/Markdown 同步及实际渲染核验；M0-01仅登记原问题、证据与归属，没有执行后续设计/实现。

**必要批准：** 本次只登记版本及来源；具体UI和素材批准在M0-03，实质改Word另行确认范围并渲染。

**后续任务：** M0-01, M0-03, M0-12。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:147](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:27–43](../M0-00/TASK_EXECUTION_ORDER.md)。

## 历史风险 R01–R17

### R01｜open｜high

**问题：** D014、D024 子范围待定；PRD评价描述、矩阵和任务颗粒度未闭合，可能擅自延期或扩范围；原阻断位置：受影响合同、模型定稿及M3/M4对应开发验收

**关联：** D014, D024, D059, D098；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:9，原级别高；原任务：M0-02、06、08、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 逐子功能P映射、影响分析、用户明确结论；D014/D024原选择保留；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-02, M0-06, M0-08, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:9](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R02｜open｜critical

**问题：** 匿名上下文标识、DTO、私信、@、评价统计和敏感身份解封尚无完整可验合同；功能间可反向关联；原阻断位置：匿名/敏感权限合同验收、相关业务发布

**关联：** D011, D017, D024, D043, D084；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:10，原级别严重；原任务：M0-05–08、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 用户/角色/资源/状态矩阵；匿名数据流、拒绝场景和测试映射；敏感授权独立审计；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-05, M0-06, M0-07, M0-08, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:10](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R03｜open｜high

**问题：** UI规范称第二版首页已确认，但原图/确认记录未随工作区资产提供；固定白兔是否为专属吉祥物不明；原阻断位置：素材使用、首页视觉定稿

**关联：** D029, D040, D089；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:11，原级别高；原任务：M0-03

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 来源/版本/授权记录，普通插画边界确认；专属IP需求须D040变更批准；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-03。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:11](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R04｜open｜high

**问题：** M1认证证明引用文件；files主模型/安全实现却主要标M2；原阻断位置：M1认证闭环

**关联：** D010, D054, D081；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:12，原级别高；原任务：M0-08、10、14

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** M1可用私有文件、隔离审核、权限和清理模型；任务先后修正；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-08, M0-10, M0-14。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:12](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R05｜open｜high

**问题：** 公告、基础反馈缺明确模型；响应双向确认、分类表单、活动/报名字典未闭合；原阻断位置：数据库评审与相应迁移

**关联：** D006, D013, D014, D033, D050, D051, D058；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:13，原级别高；原任务：M0-08、14

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 需求→实体→字段→权限→状态→测试映射；明确外键/基数、首批/后续迁移清单；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-08, M0-14。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:13](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R06｜open｜critical

**问题：** POST在MOD前；M2举报与M4治理任务存在时间差，易形成审核/举报未就绪的阶段闭环；原阻断位置：M2发帖与M3社交可用性验收

**关联：** D012, D046, D047, D081；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:14，原级别严重；原任务：M0-06、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 审核作为放行依赖；M2/M3最小举报受理及人工处理；M4整合完整治理，开发中未审核内容隔离；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-06, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:14](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R07｜open｜high

**问题：** 生命周期主任务在M5，M1已接触证明与个人资料；缺期限、用途、删除及备份政策；原阻断位置：真实敏感数据使用、M0政策验收和M5发布门禁

**关联：** D044, D065, D082, D083；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:15，原级别高；原任务：M0-07、08、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 分类数据政策及批准；M1起的权限/删除/撤回落地任务；M5清理和恢复重放实证；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-07, M0-08, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:15](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R08｜open｜high

**问题：** 微信主体/AppID、合法域名、内容安全权限、订阅模板、私有存储和恶意扫描能力未核验；原阻断位置：相应真实平台联调、功能/发布门禁

**关联：** D009, D012, D064, D081；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:16，原级别高；原任务：M0-04、09、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 授权目标、接口资格、脱敏核验记录；明确模拟/真实差异与失败路径；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-04, M0-09, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:16](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R09｜open｜medium

**问题：** 当前目录非Git仓库；远端owner/repo/Projects、成员及CI权限未知；原阻断位置：GitHub任务/PR/CI验收、M0整体退出 已核实当前仓库、main和PR真实存在，但历史审查时非Git目录事实保留；Projects、CI和成员/保护设置的全部关闭证据未建立，不因仓库存在而关闭整项。

**关联：** D069, D070, D071, D092；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:17，原级别中；原任务：M0-09、11–13

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 授权仓库链接、真实Issue/Project映射、CI运行及人工审核配置；本地草稿不可当外部完成；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-09, M0-11, M0-12, M0-13。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:17](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R10｜open｜high

**问题：** 版本/锁文件/测试工具、中文检索、队列、上传与会话参数未确定；原阻断位置：构建复现、合同和数据模型定稿

**关联：** D062, D063, D068, D079, D087, D088；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:18，原级别高；原任务：M0-04、06、08、11

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 技术决策记录、兼容版本锁定、配置校验；后续实际构建和所需技术探针，结果如实记录；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-04, M0-06, M0-08, M0-11。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:18](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R11｜open｜high

**问题：** 管理员名单、身份审核员MFA、敏感访问批准人和独立复核未配置；原阻断位置：敏感后台使用及阶段人工验收

**关联：** D072, D084, D085, D086；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:19，原级别高；原任务：M0-05、09

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 最小权限矩阵、人员真实授权、MFA与再次验证方案；不得共享学生会话或自批；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-05, M0-09。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:19](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R12｜open｜high

**问题：** 设备支持、性能/容量、覆盖率、RPO/RTO、备份与告警阈值未锁定；原阻断位置：测试计划定稿、M5真实验收

**关联：** D065, D066, D067, D077, D089；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:20，原级别高；原任务：M0-04、09、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 参数含单位、场景、测法、批准状态；测试数据与报告，不从演示抽取数值；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-04, M0-09, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:20](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R13｜open｜critical

**问题：** 主体类目、备案、微信审核、独立运营声明、校方品牌/接口授权未核验；原阻断位置：正式上线和M6放量

**关联：** D093, D094, D095, D099；受影响阶段 M0, M5, M6。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:21，原级别严重；原任务：M0-09登记；M5/M6核验

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 实际适用条件与官方现行依据、账户审核结论、责任人和最终用户版本批准；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-09, M5-RELEASE, M6-PILOT。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:21](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R14｜open｜high

**问题：** “已有操作制度”易误当具体生产授权；AI自批PR/阶段、自动回滚误恢复数据库；原阻断位置：合并人工审核、生产/数据/敏感权限操作 M0-00材料验收和M0-01启动授权已有独立真实评论，不授予生产或后续阶段权限。

**关联：** D069, D072, D075, D076, D080, D091, D093；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:22，原级别高；原任务：M0-05、09、15

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 对象/版本/操作/审批人/时间/证据齐全；应用与数据兼容独立；无预授权不自动执行；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-05, M0-09, M0-15。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:22](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R15｜open｜medium

**问题：** 原包manifest未含新增UI规范，Word与Markdown版本同步要求未对应到UI来源；审查后进度/日志哈希发生变化；原阻断位置：资料溯源、后续基线交付一致性验收 本轮补来源/版本和差异登记；UI原图/许可与未来实质Word同步仍未闭合。

**关联：** D029, D040, D071, D092；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:23，原级别中；原任务：M0-01、03、12

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 保留原manifest与输入哈希/原件；登记UI及参考图来源；审查输出独立manifest；实质变更按需同步Word并真实渲染；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-01, M0-03, M0-12。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:23](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R16｜open｜high

**问题：** D017私信图片、D020三类分享物料、D058基础反馈的阶段映射不够具体；UI剩余名额易产生未定义占座承诺；原阻断位置：对应范围/任务定稿、M2–M4验收

**关联：** D006, D013, D017, D020, D058；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:24，原级别高；原任务：M0-02、03、06、08、10

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 子能力逐项归属、平台条件和验收；拼车剩余人数明确来源，不自造订单系统；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-02, M0-03, M0-06, M0-08, M0-10。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:24](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### R17｜open｜high

**问题：** 目标学校暂未配置，实际证明材料可接受标准未知；“本校”不能作为真实身份核验依据；原阻断位置：真实校园认证

**关联：** D003, D004, D010, D054, D095；受影响阶段 M0。

**来源 A：** docs/reviews/M0-00/RISK_REGISTER.md:25，原级别高；原任务：M0-04、05、09

**来源 B：** docs/reviews/M0-00/REVIEW_REPORT.md 和 docs/reviews/M0-00/TASK_EXECUTION_ORDER.md 的相关审查/依赖；M0-01当前事实另登记，不覆盖历史快照。

**本次处理与拟解决：** 学校配置来源、材料核验规则、管理员责任及独立运营文案；无校方接口授权不对接；本次仅保留风险、来源及后续映射，没有产出所需设计/业务/外部关闭实证。

**必要批准：** 后续任务须在明确授权范围执行；核心范围、匿名隐私、敏感权限或阶段承诺变化须用户明确批准；阶段/发布验收由用户或实际指定人员给出。责任人未指定时为null。

**后续任务：** M0-04, M0-05, M0-09。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/RISK_REGISTER.md:25](../M0-00/RISK_REGISTER.md)；[docs/reviews/M0-00/TASK_EXECUTION_ORDER.md:7–14](../M0-00/TASK_EXECUTION_ORDER.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

## 当前补充歧义与状态登记

### CF-H01｜registered｜high

**问题：** 历史原文与当前配置指示属于不同时点，不删除D003，不将“本校”当真实认证依据。

**关联：** D003, D004, D010, D095；受影响阶段 M0, M1。

**来源 A：** D003历史选择A与来源中的具体校名。

**来源 B：** 2026-10-14补充指示：正式产品暂写“本校”，真实校名待配置。

**本次处理与拟解决：** 登记两种来源角色：原D003原文保留；当前目标显示为“本校”，单校范围不变；未来配置/认证规则由对应任务补证。

**必要批准：** 现有“本校”指示已见冻结来源；真实学校配置、证明标准和任何校方接口/标识使用仍需可核验依据。

**后续任务：** M0-01, M0-04, M0-05, M0-09, M1。登记任务归属不等于授权启动。

**证据：** [docs/requirements/SOURCE_EVIDENCE.md:69–104](../../requirements/SOURCE_EVIDENCE.md)；[docs/requirements/SOURCE_EVIDENCE.md:4643](../../requirements/SOURCE_EVIDENCE.md)；[AGENTS.md:46–48](https://github.com/wz901943-cmyk/campus-square/blob/ddd80c01f4442d820593e961e6999f77894e0aad/AGENTS.md#L46-L48)；[docs/reviews/M0-00/REVIEW_REPORT.md:87–93](../M0-00/REVIEW_REPORT.md)。

### CF-H02｜registered｜medium

**问题：** 题号笔误属于历史歧义，不是授权覆盖D028基础编辑。

**关联：** D028, D029；受影响阶段 M0, M2。

**来源 A：** D028用户S085明确选择A。

**来源 B：** D029用户S088误写第28题，但谈UI选择C；S090按29 C并保留28 A。

**本次处理与拟解决：** 原始编号和回答原文都保留，稳定映射D028=A、D029=C；不重新编号、不纠正原始用户消息。

**必要批准：** 本轮无新增产品决策；如果将来出现不能由原文解释的新冲突，停止受影响部分并由用户裁决。

**后续任务：** M0-01, M0-03, M2。登记任务归属不等于授权启动。

**证据：** [docs/requirements/SOURCE_EVIDENCE.md:1206–1227](../../requirements/SOURCE_EVIDENCE.md)；[docs/requirements/SOURCE_EVIDENCE.md:1254–1274](../../requirements/SOURCE_EVIDENCE.md)；[docs/requirements/DECISION_MATRIX.md:7](../../requirements/DECISION_MATRIX.md)。

### CF-H03｜open｜high

**问题：** Word/Markdown需按来源与版本对应，段落提取不证明语义完全相等；UI没有对应Word或随库原始参考图/确认/权利证据。五份Word无内嵌媒体不能替代UI原图。

**关联：** D029, D040, D071, D092；受影响阶段 M0。

**来源 A：** 五份Word原件及各自Markdown正文；UI_DESIGN_SYSTEM独立初稿。

**来源 B：** M0-00 F13/R15与本次Word/Markdown映射、来源比较。

**本次处理与拟解决：** 本轮登记五对来源、原始字节哈希、Word文本/媒体实查及semantic_equivalence=not_established。保留UI原图、版本确认、素材/字体许可缺口；不生成图、不修改Word、不把版式差异直接解释为产品冲突。

**必要批准：** M0-03确认具体UI/素材；若需实质同步Word，先批准范围和影响，保留历史并另交新版本，真实渲染核验后再报告。

**后续任务：** M0-01, M0-03, M0-12。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:41–43](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/REVIEW_REPORT.md:147](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/RISK_REGISTER.md:23](../M0-00/RISK_REGISTER.md)；[docs/design/UI_DESIGN_SYSTEM.md:3–5](../../design/UI_DESIGN_SYSTEM.md)；[docs/design/UI_DESIGN_SYSTEM.md:49–57](../../design/UI_DESIGN_SYSTEM.md)；[docs/sync/evidence/pr3_source_comparison.json](../../sync/evidence/pr3_source_comparison.json)；[docs/reviews/M0-01/evidence/word_markdown_mapping.json](evidence/word_markdown_mapping.json)。

### CF-H04｜current_status_corrected｜medium

**问题：** 活动工程状态落后于真实合并及后续验收/授权事件；PR#3正文和PR3_MANAGEMENT_INTEGRATION为当时描述，保留时点区别。

**关联：** D069, D071, D092, D099；受影响阶段 M0。

**来源 A：** baseline commit中的AGENTS/PROJECT_PROGRESS/HANDOFF/SYNC_POLICY仍写PR#3未合并、M0-00待验收。

**来源 B：** GitHub实时PR#3 merged_at=2026-10-15T13:06:54Z；后来批准评论6194460372 created_at=2026-10-15T14:26:51Z。

**本次处理与拟解决：** 本轮已实际核对并同步AGENTS、README、PROJECT_PROGRESS、HANDOFF、CHANGELOG、SYNC_POLICY活动状态，分别记录PR#3已合并、后来M0-00材料验收、M0-01单独授权；M0-01自身人工验收仍not_reviewed，文档/验证状态以真实执行记录分别报告。历史M0-00报告/evidence和PR3整合证据按原基准保留；本次修正不等于M0整体或下游任务通过。最终文件检查与哈希以validation_results.json为准。

**必要批准：** 用户已批准M0-01更新活动管理状态；没有批准新产品范围或后续任务。

**后续任务：** M0-01。登记任务归属不等于授权启动。

**证据：** [AGENTS.md](../../../AGENTS.md)；[README.md](../../../README.md)；[PROJECT_PROGRESS.md](../../../PROJECT_PROGRESS.md)；[HANDOFF.md](../../../HANDOFF.md)；[CHANGELOG.md](../../../CHANGELOG.md)；[SYNC_POLICY.md](../../../SYNC_POLICY.md)；[AGENTS.md:58](https://github.com/wz901943-cmyk/campus-square/blob/ddd80c01f4442d820593e961e6999f77894e0aad/AGENTS.md#L58)；[PROJECT_PROGRESS.md:8–10](https://github.com/wz901943-cmyk/campus-square/blob/ddd80c01f4442d820593e961e6999f77894e0aad/PROJECT_PROGRESS.md#L8-L10)；[HANDOFF.md:8–10](https://github.com/wz901943-cmyk/campus-square/blob/ddd80c01f4442d820593e961e6999f77894e0aad/HANDOFF.md#L8-L10)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)；[docs/reviews/M0-01/evidence/approval_record.json](evidence/approval_record.json)。

### CF-H05｜open｜high

**问题：** confirmed、draft、candidate不能因同文件、报告验收或PR合并互相升级；“9张图”等建议不能当冻结参数。

**关联：** D014, D017, D024, D029, D040, D059, D098, D100；受影响阶段 M0。

**来源 A：** DECISION_LOG已确认基线与UI视觉方向；D001-D100原选择。

**来源 B：** UI详细规范/发布表单是draft；M0-00评价评论图片分层是candidate；本次M0-00材料验收未批准所有候选。

**本次处理与拟解决：** 按对象分别登记：产品D原选择confirmed，UI视觉方向基准confirmed（继承既有记录），详细视觉规范draft/待最终确认，发布表单draft，候选子范围candidate/未批准；状态词不证明实现、测试或人工验收。

**必要批准：** M0-02逐子范围、M0-03具体UI/素材批准；本次材料批准只允许以任务拆分为后续依据。

**后续任务：** M0-01, M0-02, M0-03, M0-04。登记任务归属不等于授权启动。

**证据：** [DECISION_LOG.md:6–15](../../../DECISION_LOG.md)；[docs/design/UI_DESIGN_SYSTEM.md:3–5](../../design/UI_DESIGN_SYSTEM.md)；[docs/design/PUBLISH_FORM_COMMON_SPEC.md:3–10](../../design/PUBLISH_FORM_COMMON_SPEC.md)；[docs/reviews/M0-00/REVIEW_REPORT.md:101–112](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/REVIEW_REPORT.md:118–129](../M0-00/REVIEW_REPORT.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。

### CF-H06｜registered｜medium

**问题：** 历史待验收与后来材料验收/单独启动授权不矛盾；不得回填历史、冒称GitHub PR Review或将记录时间等同于未给出的用户原话精确时间。

**关联：** D071, D072, D092, D099, D100；受影响阶段 M0。

**来源 A：** M0-00历史报告验收字段为空，描述2026-10-15审查时状态。

**来源 B：** 用户随后明确确认；GitHub PR#3评论6194460372为可核验交接记录，作者wz901943-cmyk，2026-10-15T14:26:51Z / 22:26:51+08:00。

**本次处理与拟解决：** 追加登记真实事件：用户确认日期2026-10-15 Asia/Shanghai；M0-00报告/风险/任务顺序及相关证据材料验收通过，同意任务拆分为后续依据；M0-01获单独启动授权。R01-R17、候选范围、M0整体、M0-01验收、M0-02+、业务验证、部署上线分别保持原门禁。

**必要批准：** 仅用户真实后续验收能改变M0-01 human_acceptance_status；本次尚无该结论，审批人和时间字段为null。

**后续任务：** M0-01, M0-15。登记任务归属不等于授权启动。

**证据：** [docs/reviews/M0-00/REVIEW_REPORT.md:3–7](../M0-00/REVIEW_REPORT.md)；[docs/reviews/M0-00/REVIEW_REPORT.md:229–233](../M0-00/REVIEW_REPORT.md)；[真实远端记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)；[docs/reviews/M0-01/evidence/approval_record.json](evidence/approval_record.json)。

### CF-H07｜open｜medium

**问题：** 原100项决定不等于100项首版功能；现有粗任务缺部分显式D关联，有已批准P2、约束及工程方向，不能将缺引用误报为产品取消或任务已实现。 将TASK_BACKLOG与M0-00任务“依据/性质”联合检查后，仍无显式D任务引用的9项为D001、D003、D021、D022、D045、D055、D056、D057、D090；路线入口不是逐D追踪证据。

**关联：** D001, D003, D014, D020, D021, D022, D027, D029, D030, D037, D038, D039, D040, D041, D042, D045, D055, D056, D057, D061, D072, D075, D090, D091；受影响阶段 M0, M1, M2, M3, M4, M5, M6。

**来源 A：** DECISION_MATRIX中完整D001-D100与SOURCE_EVIDENCE原始回答。

**来源 B：** docs/tasks/TASK_BACKLOG.md现有任务的显式D引用仅覆盖76项；其余24项未显式引用。

**本次处理与拟解决：** M0-01保留全部100项原D和真实已有任务；未显式映射的24项分别写建议后续归属或暂无显式任务，不虚构Issue/PR/负责人。子范围/依赖与外部体系只在M0-02/M0-10/M0-13单独授权后闭合；P2不纳入首版完成率。

**必要批准：** 本轮建议映射不等于新的产品决定；首版范围和阶段承诺变化须用户批准，真实GitHub任务操作按M0-13授权执行。

**后续任务：** M0-02, M0-10, M0-13。登记任务归属不等于授权启动。

**证据：** [docs/requirements/DECISION_MATRIX.md:9–110](../../requirements/DECISION_MATRIX.md)；[docs/tasks/TASK_BACKLOG.md:5–35](../../tasks/TASK_BACKLOG.md)；[docs/reviews/M0-01/REQUIREMENT_TRACEABILITY.md](REQUIREMENT_TRACEABILITY.md)。

## 后续维护和停止规则

1. 新证据只追加当前事实；不更改 M0-00 原报告、历史清单、原始 Word、D001–D100 原选择或 Git 历史。旧状态以对应提交和时间解释。
2. 首版评价、评论八项、私信图片与分享颗粒度留在 M0-02；具体 UI 版本、原图/素材/字体权利与普通兔子定位留在 M0-03；数据政策、权限、模型和依赖分别进入已登记后续任务。
3. 发现无法由原始证据解释的冻结核心决定冲突，停止受影响部分，列出原文、影响和候选方案，由用户裁决。缺口不得静默转成实现方案或降低匿名、隐私、安全优先级。
4. 只有范围、实际交付、真实验证、必要审批及关闭链接齐备才改变问题关闭状态。M0-00 材料验收和 M0-01 文档检查不能替代后续风险关闭证据。
5. 本任务验收仍为 `not_reviewed`；所有业务验证 `not_applicable`，部署 `not_run`。具体字段见 [状态记录规则](STATUS_RECORD_RULES.md)。
