# M0-01 工程状态与审批记录规则

日期：2026-10-15（Asia/Shanghai）。依据：D069、D071、D072、D092、D093、D099、D100，以及 [AGENTS](../../../AGENTS.md)、[同步政策](../../../SYNC_POLICY.md)、[M0-00 执行与证据规则](../M0-00/TASK_EXECUTION_ORDER.md)。本规则属于 M0-01 的文档追踪约定，不新增产品决定，不改变 P0/P1/P2，不表示 M0-02+ 已授权。

## 七个独立字段

每条记录绑定一个明确对象和范围，例如某任务、某交付物或某版本。七字段分别报告，禁止用一个 `completed` 表示文档、实现、验证、人工验收、审批和部署同时完成。

| 字段 | 含义与允许值 | 证据与使用限制 |
| --- | --- | --- |
| `documentation_status` | `not_started` 未编制；`in_progress` 编制中；`blocked` 文档输入/冲突阻断；`completed` 约定文档已交付；`not_applicable` 该对象无文档交付 | `completed` 绑定文件、版本和完整性检查，不代表人工验收；文档完成不证明业务已实现。 |
| `implementation_status` | `not_started` 尚未实施；`in_progress` 实施中；`blocked` 实施受阻；`completed` 约定实现已交付；`not_applicable` 本对象不包含实现 | M0-01 文档任务为 `not_applicable`；其他阶段不能以“文件存在”代替实现闭环，需真实代码/构建或适用交付证据。 |
| `validation_status` | `not_run` 适用检查尚未运行；`in_progress` 正在运行；`blocked` 无法执行适用检查；`passed` 约定适用检查实际通过；`failed` 实际失败；`not_applicable` 该检查确实不适用 | 必须关联命令、环境、时间、预期、实际、退出码及证据。结构检查只证明其覆盖范围；失败历史保留，修复后另记复验。未跑不填 `passed`。 |
| `human_acceptance_status` | `not_reviewed` 尚无人工结论；`in_review` 人工实际开始审查；`approved` 指定范围验收通过；`changes_requested` 人工要求修改；`rejected` 人工明确不通过 | 只有用户/真实指定评审的明确结论才改变。`approved` 必须有范围、批准人、真实日期/时间、可核验原文来源；PR 合并、普通 PR Review、脚本通过均不自动改变该字段。 |
| `approval_status` | `not_requested` 尚未提出所需批准；`pending` 已申请未结论；`approved` 指定操作/范围获准；`rejected` 明确未获准；`revoked` 明确撤销；`not_applicable` 无该项独立批准要求 | 必填 `approval_target`：任务启动、产品变更、敏感操作或发布等。获准启动与交付验收分别建记录；M0-01 启动批准不批准 M0 整体、M0-02+ 或上线。 |
| `deployment_status` | `not_run` 未执行部署；`in_progress` 部署进行中；`blocked` 部署条件不具备；`failed` 实际部署失败；`deployed` 实际版本已部署；`rolled_back` 实际回退已执行；`not_applicable` 该独立对象不含部署 | 本次 M0-01 任务统一记 `not_run`，不得以 PR 已合并、测试环境存在或设计方案完成替代部署；部署版本、配置、环境和上线批准另绑定证据。 |
| `blocker_status` | `none` 本记录明确范围内无执行阻断；`open` 存在阻断；`partially_blocked` 仅部分范围受阻；`cleared` 原阻断已由实际证据解除；`unknown` 尚未核验 | 必须写 `blocked_scope`、原因、关联风险和解除条件。`none` 只说明当前任务范围，不声明下游风险已关闭；`cleared` 保留原阻断与后续解除事件。 |

`completed` 仅适用于文档/实现，不是验证或人工结论值；`failed` 用于真实执行失败；`not_run` 不是失败，也不是通过；`not_applicable` 必须说明不适用理由。`blocked` 是某一维度无法推进，不能用来覆盖其他维度已交付的事实。

业务测试、UI 设备预览、数据库迁移、微信平台联调对本次 M0-01 文档交付均为 `not_applicable`，原因是本任务没有对应实现或外部操作范围。部署为 `not_run`，未部署、未连接生产。文档验证单独使用 `validation_status`，不能把这些不适用项计为业务通过。

## 记录对象、身份、版本与证据

每条状态记录至少包含以下键；没有真实值时使用 JSON `null`、空数组或明确的 `not_started/not_run`，不用 `TBD` 代替真实审批，也不虚构编号、URL、负责人或时间。

| 分组 | 必备记录 |
| --- | --- |
| 对象与追踪 | `record_id`、`task_id`、`requirement_ids`（D/子 REQ）、`stage`、`priority`、`scope`、七独立状态字段 |
| Git 与工作区 | `repository_url`、`branch`、`baseline_commit`、`checked_out_head`、`change_commit`、`working_tree_has_uncommitted_changes`、`pr_url`；完整 SHA 来自真实 Git/PR，不填写预期最终提交 |
| 人员与时间 | `owner` 仅真实已指定者；`recorded_by` 写记录者角色与来源；`recorded_at` 带时区；`reviewer`、`accepted_by`、`accepted_at`、`acceptance_evidence` 只在对应人工事件真实发生后填写 |
| 验证 | `validation_scope`、`validation_results`（命令/版本/环境/预期/实际/退出码/证据）、`not_run_reasons`、`not_applicable_reasons`；不同检查分项保存 |
| 批准与风险 | `approval_target`、`approval_scope`、`approved_by`、`approval_date`、`approval_recorded_at`、`approval_evidence`、`excluded_scope`、`risk_ids`、`blocked_scope`、`next_steps` |

来源路径和行号应能复核；会被更新的活动文档同时绑定 Git 提交或保留输入快照。外部事件记录原始 URL、作者、真实时间和原文。本地路径存在不等于已在 main 生效；PR 已创建、已合并和人工验收分别由对应 API/批准证据确认。

原始字节 SHA-256、规范化换行后的 UTF-8 文本 SHA-256、Git blob SHA-1 属于不同口径，分别命名，不互相比较后宣称文件损坏。快照生成时 HEAD 是检出基准；正文可能含未提交工作树内容，最终提交在发生后再由 PR/Git 回读。提交前 `change_commit=null`，不能为自身预填最终 SHA。

## 本次真实事件与当前任务口径

| 对象/事件 | 可记录状态及范围 | 不包含的结论 |
| --- | --- | --- |
| PR #3 合并 | `merged=true`，merge commit `ddd80c01f4442d820593e961e6999f77894e0aad`；`2026-10-15T13:06:54Z` / 北京时间 `21:06:54` | 不自动等于 M0-00 材料验收、M0 整体或 M0-01 通过。 |
| M0-00 材料人工验收 | 用户于 2026-10-15 明确验收三份报告及相关证据，同意任务拆分作为后续依据；`human_acceptance_status=approved` 仅适用于该材料范围 | R01–R17 未关闭，候选产品方案未自动批准；不回填 M0-00 历史空字段。 |
| M0-01 单独启动授权 | `approval_target=start_m0_01`、`approval_status=approved`，由同一真实评论保留明确授权原文 | 不是对 M0-01 交付的人工验收，不批准 M0-02+、生产、部署或上线。 |
| M0-01 当前交付过程 | `documentation_status=completed`；`implementation_status=not_applicable`；适用文档检查实际通过后 `validation_status=passed`，命令与首轮失败/复验见验证报告；`human_acceptance_status=not_reviewed`；`deployment_status=not_run` | 不能因本文、其他登记文档或检查脚本存在而预填文档全部完成或验证通过。最后状态以实际验证报告/进度记录为准。 |
| M0-02 及以后任务 | 未获本轮启动授权；任务实施 `not_started`，验证 `not_run`，人工验收 `not_reviewed`；未发生的负责人/审批字段 `null` | 建议归属、追踪 ID 和风险映射不是启动或完成。 |

批准证据为 [PR #3 评论 6194460372](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)，本地存证见 [approval_record.json](evidence/approval_record.json)。评论作者 `wz901943-cmyk`，记录时间 `2026-10-15T14:26:51Z` / `2026-10-15T22:26:51+08:00`。用户确认日期为 2026-10-15；用户原话精确发出时间未单独给出，保持 `null`，不借用评论时间补造。该评论是用户原话的交接记录，`pull_request_review_id=null`，不能写成 GitHub PR Review 审批。

本次分支 `docs/m0-01-baseline-trace`，基准/开始时 HEAD 为上述 merge SHA。记录本轮未提交改动时，`change_commit` 与尚未创建的 `pr_url` 保持 `null`；提交或 PR 实际创建后再回读填写。文档任务可以没有当前执行阻断，同时下游 R01–R17 全部为 `open`；应把本次文档登记范围与下游受阻范围写清楚。

M0-01 尚无用户人工验收结论：`reviewer=null`、`accepted_by=null`、`accepted_at=null`、`acceptance_evidence=null`。已获启动授权的批准字段独立保存，不能复制到上述验收字段。PR 人工审核、M0-01 任务验收、M0 整体退出和正式发布分别绑定对象/版本/范围，不互相继承。

## 更新和转换规则

1. 写入状态前先确定对象与范围，再读取当前 Git/API/实际日志。先保存失败或阻断证据，修复后追加复验及状态变更；不删除失败历史来制造全通过。
2. 活动进度、交接、变更日志与知识包按授权同步；历史 M0-00 报告/evidence、原始 Word 和原始来源不改写。新事件纠正当前状态，不让旧证据重新“匹配”新现实。
3. `human_acceptance_status=approved` 或 `approval_status=approved` 必须同时有批准范围、真实批准者、已知日期/时间和可核验来源。只知日期时记录日期，精确时间 `null`；评论发布者与原话批准主体分别说明。
4. 未解决的范围、匿名隐私、安全、权限、参数或外部条件登记风险和对应后续门禁；必要阻断未清不得变更为相关实现/发布已通过。17 项风险不会因本次材料验收或登记完成统一关闭。
5. 真正无法解释的冻结决定冲突由用户裁决；Codex 可在本任务范围建立规则、验证、提出建议，不能自批人工验收、降级 P0 或自动启动下一任务。
