# M0-08｜来源、需求及工程差异

基准为PR #21合并提交 `f3d228e14f151037c3d24a2d4c1d185103fbbbb0`。精确原文件字节哈希和行摘录见[evidence/source_register.json](evidence/source_register.json)，不改写旧资料。

## 原数据库初稿到本轮设计

| 原文/缺口 | 本轮处理 |
|---|---|
| files原列M2，但M1认证依赖私有证明 | 文件控制面前置20，认证证据在30；不得先收真实材料再补安全 |
| 评论丰富交互/mentions模型待核定 | 本轮仅P1文本/点赞；@、图片评论等P2不落首批表 |
| 评价仅候选/未展开 | 按已批SC-01/06建立合格响应、两方局部身份、独立确认和有效评价 |
| 公告/反馈缺独立归属 | announcements及feedback/tasks/replies明确；回复同任务同反馈复合FK |
| 先有文件字节的隐含假设 | 元数据阶段可空真实大小/指纹且隔离；ready条件显式要求接收/检测信息 |
| 报名和组织者仅独立FK存在 | 组织者同activity/post、报名同activity/participant/applicant由复合FK辅助限制 |
| 通用resource_type/id容易误当外键 | 业务关系类型化；仅控制面注册资源校验，明确不是数据库多态FK |
| 删除/备份固定数值未定的旧文本 | 本轮沿用已确认M0-07政策和未解门禁，不重批/改写旧证据 |

## 35项稳定子REQ

| 子需求 | 原P级/阶段 | 模型关联 |
|---|---|---|
| REQ-D014-01 | P1 / M2/M4 | completion_records, completion_parties, completion_confirmations, reviews |
| REQ-D014-02 | P1 / M4 | completion_records, completion_parties, completion_confirmations, reviews |
| REQ-D014-03 | P1 / M4 | completion_records, completion_parties, completion_confirmations, reviews |
| REQ-D014-04 | P1 / M4 | completion_records, completion_parties, completion_confirmations, reviews |
| REQ-D014-05 | P1 / M4 | completion_records, completion_parties, completion_confirmations, reviews |
| REQ-D014-06 | P0 / M4/M5 | completion_records, completion_parties, completion_confirmations, reviews |
| REQ-D014-07 | P2 / 后续 | P2仅路线，不建首版表 |
| REQ-D017-01 | P1 / M3 | conversations, conversation_participants, conversation_participant_accounts, messages, message_attachments, message_requests, user_blocks |
| REQ-D017-02 | P1 / M3 | conversations, conversation_participants, conversation_participant_accounts, messages, message_attachments, message_requests, user_blocks |
| REQ-D017-03 | P0 / M3 | conversations, conversation_participants, conversation_participant_accounts, messages, message_attachments, message_requests, user_blocks |
| REQ-D017-04 | P0/P1 / M3 | conversations, conversation_participants, conversation_participant_accounts, messages, message_attachments, message_requests, user_blocks |
| REQ-D017-05 | P1 / M3 | conversations, conversation_participants, conversation_participant_accounts, messages, message_attachments, message_requests, user_blocks |
| REQ-D017-06 | P0/P1 / M3/M5 | conversations, conversation_participants, conversation_participant_accounts, messages, message_attachments, message_requests, user_blocks |
| REQ-D020-01 | P1 / M2/M3/M6 | posts, post_owners |
| REQ-D020-02 | P1 / M2/M3/M6 | posts, post_owners |
| REQ-D020-03 | P1 / M2/M3/M6 | posts, post_owners |
| REQ-D024-01 | P1 / M3 | comments, comment_owners, comment_likes |
| REQ-D024-02 | P1 / M3 | comments, comment_owners, comment_likes |
| REQ-D024-03 | P2 / 后续 | P2仅路线，不建首版表 |
| REQ-D024-04 | P2 / 后续 | P2仅路线，不建首版表 |
| REQ-D024-05 | P0/P1 / M3 | comments, comment_owners, comment_likes |
| REQ-D024-06 | P1 / M3 | comments, comment_owners, comment_likes |
| REQ-D024-07 | P1 / M3 | comments, comment_owners, comment_likes |
| REQ-D024-08 | P0/P1 / M3 | comments, comment_owners, comment_likes |
| REQ-D035-01 | P1 / M3/M4 | profiles, reviews |
| REQ-D058-01 | P1 / M4/M6 | feedback, feedback_tasks, feedback_replies |
| REQ-D058-02 | P1 / M4/M6 | feedback, feedback_tasks, feedback_replies |
| REQ-D058-03 | P1 / M6 | feedback, feedback_tasks, feedback_replies |
| REQ-D058-04 | P2 / 后续 | P2仅路线，不建首版表 |
| REQ-D045-01 | P0/P1 / M3 | posts, post_owners |
| REQ-D045-02 | P2 / 后续 | P2仅路线，不建首版表 |
| REQ-D011-01 | P0 / M2–M5 | posts, post_owners, comment_owners, conversation_participant_accounts |
| REQ-D059-01 | P0/P1/P2 / M0–M6 | posts, post_owners |
| REQ-D098-01 | P0 / M0–M6 | posts, post_owners |
| REQ-D100-01 | P0 / M0–M6 | posts, post_owners |

## 精确来源索引

| ID | 路径与起始行 |
|---|---|
| D004 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第14行起 |
| D006 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第16行起 |
| D009 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第19行起 |
| D010 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第20行起 |
| D011 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第21行起 |
| D012 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第22行起 |
| D013 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第23行起 |
| D014 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第24行起 |
| D015 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第25行起 |
| D017 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第27行起 |
| D024 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第34行起 |
| D028 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第38行起 |
| D033 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第43行起 |
| D035 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第45行起 |
| D043 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第53行起 |
| D044 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第54行起 |
| D046 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第56行起 |
| D049 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第59行起 |
| D050 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第60行起 |
| D051 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第61行起 |
| D052 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第62行起 |
| D053 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第63行起 |
| D054 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第64行起 |
| D058 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第68行起 |
| D063 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第73行起 |
| D065 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第75行起 |
| D073 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第83行起 |
| D080 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第90行起 |
| D081 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第91行起 |
| D082 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第92行起 |
| D083 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第93行起 |
| D084 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第94行起 |
| D085 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第95行起 |
| D086 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第96行起 |
| D087 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第97行起 |
| D094 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第104行起 |
| D100 | [docs/requirements/DECISION_MATRIX.md](../../../docs/requirements/DECISION_MATRIX.md)，第110行起 |
| ORDER-M008 | [docs/reviews/M0-00/TASK_EXECUTION_ORDER.md](../../../docs/reviews/M0-00/TASK_EXECUTION_ORDER.md)，第90行起 |
| BASE-DB | [docs/DATABASE_DESIGN.md](../../../docs/DATABASE_DESIGN.md)，第17行起 |
| BASE-COMPOSITE | [docs/DATABASE_DESIGN.md](../../../docs/DATABASE_DESIGN.md)，第66行起 |
| M004-PG | [docs/reviews/M0-04/TECHNICAL_DECISIONS.md](../../../docs/reviews/M0-04/TECHNICAL_DECISIONS.md)，第37行起 |
| M005-ANON | [docs/reviews/M0-05/ANONYMITY_DATA_FLOW.md](../../../docs/reviews/M0-05/ANONYMITY_DATA_FLOW.md)，第7行起 |
| M005-AUDIT | [docs/reviews/M0-05/SENSITIVE_ACCESS_AND_SESSION_RULES.md](../../../docs/reviews/M0-05/SENSITIVE_ACCESS_AND_SESSION_RULES.md)，第42行起 |
| M006-STATES | [docs/reviews/M0-06/STATE_AND_TRANSACTION_CONTRACT.md](../../../docs/reviews/M0-06/STATE_AND_TRANSACTION_CONTRACT.md)，第39行起 |
| M006-COMPLETION | [docs/reviews/M0-06/STATE_AND_TRANSACTION_CONTRACT.md](../../../docs/reviews/M0-06/STATE_AND_TRANSACTION_CONTRACT.md)，第47行起 |
| M006-GATES | [docs/reviews/M0-06/STAGE_EXIT_REPORT.md](../../../docs/reviews/M0-06/STAGE_EXIT_REPORT.md)，第7行起 |
| M007-APPROVAL | [docs/reviews/M0-07/evidence/owner_policy_approval.json](../../../docs/reviews/M0-07/evidence/owner_policy_approval.json)，第14行起 |
| M007-POLICY | [docs/reviews/M0-07/POLICY_PROPOSAL.md](../../../docs/reviews/M0-07/POLICY_PROPOSAL.md)，第1行起 |
| M007-RESTORE | [docs/reviews/M0-07/BACKUP_AND_RESTORE_CONTRACT.md](../../../docs/reviews/M0-07/BACKUP_AND_RESTORE_CONTRACT.md)，第17行起 |
| M007-PRIVATE | [docs/reviews/M0-07/RIGHTS_AND_DELETION_CONTRACT.md](../../../docs/reviews/M0-07/RIGHTS_AND_DELETION_CONTRACT.md)，第21行起 |
| APP-PENDING | [docs/reviews/CR-APP-001/PENDING_DECISIONS.md](../../../docs/reviews/CR-APP-001/PENDING_DECISIONS.md)，第39行起 |
| UIC-P01 | [docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md](../../../docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)，第13行起 |
| UIC-P02 | [docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md](../../../docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)，第21行起 |
| UIC-P03 | [docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md](../../../docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)，第31行起 |
| SC-01 | [docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md](../../../docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)，第11行起 |
| SC-02 | [docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md](../../../docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)，第12行起 |
| SC-03 | [docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md](../../../docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)，第13行起 |
| SC-04 | [docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md](../../../docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)，第14行起 |
| SC-05 | [docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md](../../../docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)，第15行起 |
| SC-06 | [docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md](../../../docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)，第16行起 |
| UIB-F01 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第26行起 |
| UIB-F02 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第41行起 |
| UIB-F03 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第56行起 |
| UIB-F04 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第72行起 |
| UIB-F05 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第88行起 |
| UIB-F06 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第104行起 |
| UIB-F07 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第120行起 |
| UIB-F08 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第136行起 |
| UIB-F09 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第151行起 |
| UIB-F10 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第166行起 |
| UIB-F11 | [docs/design/M0_03B_FORM_FIELD_SPEC.md](../../../docs/design/M0_03B_FORM_FIELD_SPEC.md)，第181行起 |

## 官方资料

- [PG-CONSTRAINT](https://www.postgresql.org/docs/17/ddl-constraints.html)：CHECK的NULL语义、复合外键、非partial候选键和FK侧索引须明确；跨行/跨表当前业务事实另用事务/恰当约束。 本项目状态：design only; not PostgreSQL execution。
- [PG-ISOLATION](https://www.postgresql.org/docs/17/transaction-iso.html)：隔离级别不能代替业务规则；锁/CAS方案和完整事务重试须以后在真实DB验证。 本项目状态：not_run。
- [PG-RLS](https://www.postgresql.org/docs/17/ddl-rowsecurity.html)：RLS不能作为所有者/特权角色一律受限的假设；DB存在性约束也不授予应用权限。 本项目状态：RLS not installed or claimed。
- [PG-SEQUENCE](https://www.postgresql.org/docs/17/functions-sequence.html)：原生sequence可能因回滚/冲突有跳号；删除账本采用已提交事务水位设计，不把分配值当连续完成事实。 本项目状态：design only; no sequence created。

官方资料核验日期2026-10-18；模型/迁移设计属于工程细化，未改用户用途、期限、优先级或敏感权限。索引/事务建议没有真实执行计划、并发、恢复或权限证明，需后续真实环境逐项验证。
