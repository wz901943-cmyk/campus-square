# M0-02 合并前最终复验（2026-10-16）

- 任务 `M0-02-PREMERGE-VERIFY`：最新远端起点 `deedf8c99bb943a0c80f9933ca85d4249c6ed307`，main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；仅复验、派生知识包必要修复及既有PR #5证据交付。
- 本次重新运行已取得14/14组适用文档检查、22/22组隔离文档负例和18/18知识源正文/索引一致，另9组当前任务验收门禁负例通过；初测/换行修复中间失败与旧M0-01实际exit1单独保留。最终准备文件再次完整检查，见[本次复验报告](docs/reviews/M0-02/PREMERGE_VERIFY_20261016.md)，实际命令/退出码见其新证据。
- 当前任务human_acceptance=accepted、六组产品scope=approved；原14候选11P1/3P2/0pending、35ID/来源及业务not_started/not_run不变。历史scope_approval_record中的not_reviewed按原事件保留；pr_merge_authorization与next_task_authorization仍null。
- 现有Windows生成器恢复知识快照CRLF序列化，修复LF快照导致原有四行Markdown换行空格被当新增空白的问题；原18源正文、生成器、检查脚本、原件、旧证据均不改写。必要修复提交 `532067612c5c586c22baa0e22efafe7d367d74e2`；最终证据提交以PR实时HEAD为准。
- PR #5继续Draft/未合并，结论ready_for_merge_review仅供用户决定是否合并。PR #6五份共享管理文件均有临时文本合并探针冲突，未改其分支；客户端方向及APP-DEC-02仍走独立受控处理。M0整体/业务/平台/上线未通过，本轮停止，不合并、不启动M0-03及后续。

---

以下为复验前各时点记录，旧未重跑/待验收状态不覆盖上方当前复验与已有用户验收。

# 最新交接：M0-02 已获用户最终人工验收（2026-10-16）

- 当前`human_acceptance_status=accepted`，是用户在当前ChatGPT会话明确确认的结果。[验收事件](docs/reviews/M0-02/HUMAN_ACCEPTANCE_20261016.md) · [结构化记录](docs/reviews/M0-02/evidence/human_acceptance_20261016.json) · [PR #5会话证据](https://github.com/wz901943-cmyk/campus-square/pull/5#issuecomment-6215375249)。此评论是ChatGPT依据用户原话登记，不冒充GitHub原生Review；用户原消息精确时刻/永久URL未知。
- 35条子需求、SC-01～06、14项候选的11P1/3P2、原100项D及历史Word不变；原14/14文档检查、22/22负例仍是以前运行的记录，新批准状态不是新的业务或设备测试。
- 仅在既有分支`docs/m0-02-v1-scope-closure`登记；[PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)继续Draft未合并。**禁止未经用户另行授权合并PR #5、修改main、启动M0-03/后续任务或部署。** Flutter CR-APP-001 PR #6保持独立待审批；新的平台特定决定不可通过此次人验偷换。

---

以下为人工验收前的活动/历史状态快照，以上方新增记录为当前依据。

# M0-02 当前交接：六组产品范围已批准，任务仍待人工验收

2026-10-16登记；仓库wz901943-cmyk/campus-square；既有分支 `docs/m0-02-v1-scope-closure` / [Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)。启动main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`，本轮起点 `06775ecc02c9fd3b8a26d3b8e6f1b9daa8eb52df`，最终HEAD以实时PR/Git为准。

- 用户当前指令转述ChatGPT完整方案后的“全部同意”，并完整重申SC-01～SC-06及本次登记授权。产品批准已记录，不再将六组当pending；未知原批准时间/日期/独立链接仍null，不冒称独立读取外部原消息。详见[批准来源](docs/reviews/M0-02/evidence/scope_approval_record.json)。
- 原14候选现14approved（11P1/3P2，0pending），35ID不变；全部六组规则见[决策登记](docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)和[机器规则](docs/reviews/M0-02/evidence/scope_decisions.json)。SC-06每人每合格记录至多一条有效对方评价；无效后重评/修改工作流不自动允许或禁止，留后续合同且不得破坏有效唯一性。P0底线、普通帖完成与残余来源能力均不变。
- 主文档和35条范围记录已更新，PRD/优先级/决策日志仅追加批准层，旧Word/原件/历史证据不改。[后续映射](docs/reviews/M0-02/APPROVED_TASK_MAPPING.md)明确M2实现主要分享/M3联动/M6真实验证及M4反馈开发/M6运营，没有启动这些任务。
- 本轮真实文档验证14/14组、22/22隔离负例及18源知识包正文/索引已通过；最终文档状态更新后再复验，最新结果见[验证报告](docs/reviews/M0-02/VALIDATION_REPORT.md)及[任务状态](docs/reviews/M0-02/evidence/task_record.json)。旧13组通过/失败与14pending快照属于此前HEAD，不能代表本轮已验证或当前产品仍待批准。ChatGPT附件未替换。
- 独立目录 `D:\suyin\m0-02-scope-closure`，启动工作区干净，其他任务未提交内容不动。只更新既有分支/PR，不强推main，不自批验收/合并，不启动M0-03/业务代码/迁移/部署。
- 停止点：用户人工审查本轮交付并单独给M0-02最终验收。human_acceptance仍not_reviewed，验收人/时间/证据null；产品scope_approval为approved。后续合同、争议/生命周期、平台真机和残余原子项边界保留，不把范围批准当业务或上线通过。

## 下方是06775ecc及更早的历史交接

原“等待SC-01～SC-06范围确认”“14pending”等历史文字不覆盖上方本次批准记录；不据旧交接重复发起M0-02或索取已给出的批准。

# 新 ChatGPT / Codex 会话交接

## 当前最新交接补记：M0-02 独立续验（2026-10-16）

- 最新核验：main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；PR #4 merged，合并提交同main；用户已明确M0-01人工验收通过。旧“PR #4 open/M0-01待验收”段落仅是原M0-01的历史交接快照。
- 用户当前会话明确授权 **继续M0-02文档编制、检查、修复及既有PR交付**；分支 `docs/m0-02-v1-scope-closure`。未批准任何候选P1/P2取舍、M0-03/外部生产操作、合并或本任务人工验收。
- 新登记：`docs/reviews/M0-02/` 的子REQ矩阵/候选范围/影响分析/验收条件/结构预检。首版是否纳入最小评价、@/图评、私信图片及反馈阶段承诺，等待逐项批准；D020三种传播物料保留原决定。
- 已在独立目录 `D:\suyin\m0-02-scope-closure`续验，原检出HEAD为 `a7c69f9cc56c6b6442c4fd31b584a5ed43a22c4d`；沿用[Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)。Git TLS/凭据直连失败，用已连接GitHub读取精确blob/tree/commit并校验原SHA后检出，保留原5个M0-02提交；`git fsck`通过。最终SHA由Git/PR回读，不填造自身提交SHA。
- 原始34份资料、五Word、冻结产品文件和M0-00/01历史文件保留；其他分支未提交工程内容不动。35条子REQ/14条pending已独立复核并修正文档歧义；独立AI复核不代表用户人工验收。[逐条复核](docs/reviews/M0-02/INDEPENDENT_REVIEW.md)、[范围决策](docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)、[真实验证](docs/reviews/M0-02/VALIDATION_REPORT.md)、[任务状态](docs/reviews/M0-02/evidence/task_record.json)分别记录。
- 适用本地文档验证13/13组、18项知识源正文/索引及12类隔离负例已真实通过，知识包已用原脚本生成；初次失败/修复/复验均留存。文档交付completed、验证passed；范围批准pending、人工验收not_reviewed。ChatGPT附件未上传/替换，未运行任何业务功能测试、设备/微信联调、迁移或部署。
- 停止点：等用户逐REQ确认SC-01～SC-06（含好评口径、分享/反馈阶段）并人工验收M0-02。D045等未完全拆解的原子项继续保留并记录缺口；不自批范围、不合并、不执行M0-03及后续任务。后续只读最新PR head恢复，勿从下方旧交接重复创建M0-02。

## 以下为M0-01交付及更早时点的历史交接

下方“PR #4 open/待验收、M0-02未授权”等只描述当时，不覆盖上方后续事件；原始审查证据不回填。


**日期：2026-10-16｜仓库：wz901943-cmyk/campus-square**

- M0-02当前远端审阅入口：[Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)（open，未合并）；后续同分支执行本地验证、用户决策和人工验收。

## 已确定
- V1.0 产品决策 D001–D100 与五份 Word 已归档。
- 私有GitHub仓库已存在；知识库整理PR #1已合并，main核对基准为 `25ce87f5c78bcd4c0fa96eae7febb4583a066ea5`。
- [PR #3](https://github.com/wz901943-cmyk/campus-square/pull/3)已合并，merge及M0-01起点为 `ddd80c01f4442d820593e961e6999f77894e0aad`；原样导入为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`。M0-00材料于2026-10-15获用户明确人工验收，并有[M0-01单独授权记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。本轮开始已回读作者、原文、评论时间及远端状态，见[批准快照](docs/reviews/M0-01/evidence/approval_record.json)。
- 当前独立克隆为 `D:\suyin\m0-01-baseline-trace`，分支 `docs/m0-01-baseline-trace`。原共享worktree及 `D:\Projects\campus-square` 的其他分支和未提交工程内容不修改、不混入；独立克隆避免改写共享Git管理目录。其他设备使用自己的Git根目录。
- 原始34份资料位于 `D:\suyin\campus_square_v1`；原件、五份Word和M0-00三份报告/五份证据保持不变。本轮重新登记[来源](docs/reviews/M0-01/BASELINE_SOURCE_REGISTER.md)、[需求追踪](docs/reviews/M0-01/REQUIREMENT_TRACEABILITY.md)、[冲突](docs/reviews/M0-01/CONFLICT_REGISTER.md)与[独立状态字段](docs/reviews/M0-01/STATUS_RECORD_RULES.md)。17项历史风险继续保留，候选方案不因材料验收自动获批。
- M0-01文档已交付、适用验证通过，自身人工验收为 `not_reviewed`；M0整体未通过，M0-02～15及M1–M6未启动，无业务实现、业务测试、线上部署或上线批准记录。真实执行结果以[验证报告](docs/reviews/M0-01/VALIDATION_REPORT.md)为准。

## 待确认设计资料
- 《校园信息广场 V1.0 · 发布表单公共规范》已入库至 docs/design/PUBLISH_FORM_COMMON_SPEC.md，状态：**设计初稿，待确认**。包含公共字段、八步发布流程、匿名与审核等约束。
- 不要将该初稿等同于新审批通过的冻结范围；进入 M2 发布模块开发前，需按正式需求/历史 D001–D100 核对并取得用户确认。

## 下一步（按顺序）
1. 获准M0-01文档和适用检查已交付，独立[PR #4](https://github.com/wz901943-cmyk/campus-square/pull/4)已创建并回读，状态open、未合并；已知内容提交 `212c016aebc43cc5208e10dea91048f8cbe5f2dc`，其后仅补本交接，最终HEAD由Git/PR实时回读。等待用户人工审查和M0-01验收，不自批或合并。
2. 完成后停止。M0-00的后来验收已生效，旧历史材料中的待验收不再作为启动阻断；M0-02及后续任务仍未授权，不自行启动工程骨架。
3. 新会话按AGENTS顺序读取，核对分支/HEAD/工作树及实际PR状态，查看[M0-01任务记录](docs/reviews/M0-01/evidence/task_record.json)和[命令日志](docs/reviews/M0-01/evidence/command_runs.json)。知识包生成时HEAD仅代表检出基准，不是最终提交；完整M0-01交付文件以真实PR head读取，不用旧知识包替代。
4. ChatGPT项目指令和附件不会自动更新；仅在用户授权相应外部操作时替换，未操作前保持未同步外部附件状态。

## 会话结束时必须更新
- 时间、作者/会话；仓库、分支和 HEAD SHA；
- 对应 Issue/PR/CR、改动文件；
- 实际执行的命令/测试/证据，失败和风险；
- 未提交修改、未做事项、下一任务与所需审批。

## 停止条件
不得把设计文档当作业务实现。重大需求变更、正式部署、真实数据删除、破坏性数据库操作和生产资源变更须先获用户明确批准。

本轮验证仅为文档、链接、快照、来源与敏感信息检查；业务测试、构建、迁移、UI预览不适用/未运行。M0-01人工验收人、时间及通过证据为空，M0-00真实后来验收单独登记。知识包可用现有脚本从指定工作区刷新，本轮不自动替换ChatGPT附件，M0-00历史证据及原始Word不更新。
