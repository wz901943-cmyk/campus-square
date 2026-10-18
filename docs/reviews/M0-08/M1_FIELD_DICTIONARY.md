# M0-08｜首批M1字段字典

字段、空值、默认和约束为可审查设计。`server_now/server_maintained`是服务端职责符号，`无`表示无隐式默认；不是可执行DDL。所有主键/唯一/外键默认NO ACTION，清理按受控流程，不能自动级联删除隐私证据。CHECK采用[evidence/model_catalog.json](evidence/model_catalog.json)的结构化记法，真实PostgreSQL语法、触发器与迁移由后续独立阶段落实。

## admin_accounts
阶段：M1基础控制面；用途：后台主体独立，角色名不自动授权敏感调阅。数据类别：DC-17；期限：RT-06；来源：D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| account_state | text | 否 | disabled；枚举=disabled,active,revoked | account_state；control_only；引入批次10 |
| mfa_state | text | 否 | unconfigured；枚举=unconfigured,enrolled,revoked | mfa_state；control_only；引入批次10 |
| authorization_epoch | integer | 否 | 1 | authorization_epoch；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次10 |

主键：`id`。
- CHECK设计：`positive(authorization_epoch)`；批次10。
- CHECK设计：`enum(account_state) {"values": ["disabled", "active", "revoked"]}`；批次10。
- CHECK设计：`enum(mfa_state) {"values": ["unconfigured", "enrolled", "revoked"]}`；批次10。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-AUTH。
实施门禁：G-ADMIN。

## admin_role_grants
阶段：M1基础控制面；用途：最小后台能力按明确审批/期限配置，不预填人员。数据类别：DC-17；期限：RT-06；来源：D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| admin_id | uuid | 否 | 无 | admin_id；control_only；引入批次10 |
| capability_code | text | 否 | 无 | capability_code；control_only；引入批次10 |
| scope_code | text | 否 | 无 | scope_code；control_only；引入批次10 |
| approved_by | uuid | 是 | 无 | approved_by；control_only；引入批次10 |
| reviewed_by | uuid | 是 | 无 | reviewed_by；control_only；引入批次10 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次10 |
| revoked_at | timestamptz | 是 | 无 | revoked_at；control_only；引入批次10 |
| state | text | 否 | pending；枚举=pending,approved,revoked | state；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |

主键：`id`。
- 外键：`(admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(approved_by) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(reviewed_by) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`all_present_when(state, approved_by, reviewed_by) {"when": ["approved"]}`；批次10。
- CHECK设计：`enum(state) {"values": ["pending", "approved", "revoked"]}`；批次10。
- 索引候选：`admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`approved_by`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`reviewed_by`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-AUTH。
实施门禁：G-ADMIN; high-risk assignment requires actual independent approval。

## audit_events
阶段：M1基础控制面；用途：敏感审计限必要引用/理由类别，禁止正文/凭证/链接副本。数据类别：DC-17；期限：RT-06；来源：D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| actor_admin_id | uuid | 否 | 无 | actor_admin_id；control_only；引入批次10 |
| task_kind | text | 否 | 无 | task_kind；control_only；引入批次10 |
| task_ref | uuid | 否 | 无 | task_ref；control_only；引入批次10 |
| resource_kind | text | 否 | 无 | resource_kind；control_only；引入批次10 |
| resource_ref | uuid | 否 | 无 | resource_ref；control_only；引入批次10 |
| reason_kind | text | 否 | 无 | reason_kind；control_only；引入批次10 |
| action_code | text | 否 | 无 | action_code；control_only；引入批次10 |
| result_code | text | 否 | 无 | result_code；control_only；引入批次10 |
| approval_ref | uuid | 是 | 无 | approval_ref；control_only；引入批次10 |
| review_ref | uuid | 是 | 无 | review_ref；control_only；引入批次10 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次10 |

主键：`id`。
- 外键：`(actor_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`actor_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-AUDIT, TX-REGISTRY。
实施门禁：G-ADMIN; reference fields do not grant access。

## cleanup_receipts
阶段：M1基础控制面；用途：逐副本清理回执与未知状态，失败不算已删除。数据类别：DC-22；期限：RT-11；来源：D044 / D065 / D080 / D082。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| deletion_event_id | uuid | 否 | 无 | deletion_event_id；control_only；引入批次10 |
| copy_kind | text | 否 | 无 | copy_kind；control_only；引入批次10 |
| copy_ref | uuid | 否 | 无 | copy_ref；control_only；引入批次10 |
| state | text | 否 | pending；枚举=pending,done,failed,unknown | state；control_only；引入批次10 |
| last_attempt_at | timestamptz | 是 | 无 | last_attempt_at；control_only；引入批次10 |
| done_at | timestamptz | 是 | 无 | done_at；control_only；引入批次10 |

主键：`id`。
- 唯一：`deletion_event_id, copy_kind, copy_ref`；NULLS DISTINCT。
- 外键：`(deletion_event_id) → deletion_events(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(state) {"values": ["pending", "done", "failed", "unknown"]}`；批次10。
事务/权限：TX-DELETE, TX-RESTORE。

## data_rights_requests
阶段：M1基础控制面；用途：查阅复制/更正/删除等最小请求事实，不提供任意批量导出。数据类别：DC-15 / DC-24；期限：RT-05 / RT-09；来源：D044 / D082 / D083 / D084 / D086。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次10 |
| request_kind | text | 否 | 无；枚举=access,copy,correct,delete,restrict | request_kind；control_only；引入批次10 |
| state | text | 否 | requested；枚举=requested,verified,processing,completed,rejected | state；control_only；引入批次10 |
| scope_code | text | 否 | 无 | scope_code；control_only；引入批次10 |
| result_code | text | 是 | 无 | result_code；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |
| closed_at | timestamptz | 是 | 无 | closed_at；control_only；引入批次10 |

主键：`id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(request_kind) {"values": ["access", "copy", "correct", "delete", "restrict"]}`；批次10。
- CHECK设计：`enum(state) {"values": ["requested", "verified", "processing", "completed", "rejected"]}`；批次10。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-RIGHTS。
实施门禁：G-DATA/G-IDENTITY。

## deletion_events
阶段：M1基础控制面；用途：独立持久删除抑制账本，不保存正文/真实匿名映射。数据类别：DC-22；期限：RT-11；来源：D044 / D065 / D080 / D082。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| sequence | bigint | 否 | 无 | 单调持久源事件序号；断口/水位不足不能恢复发布；control_only；引入批次10 |
| request_id | uuid | 是 | 无 | request_id；control_only；引入批次10 |
| resource_kind | text | 否 | 无 | resource_kind；control_only；引入批次10 |
| resource_ref | uuid | 否 | 无 | resource_ref；control_only；引入批次10 |
| scope_code | text | 否 | 无 | scope_code；control_only；引入批次10 |
| policy_version_id | uuid | 否 | 无 | policy_version_id；control_only；引入批次10 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次10 |
| stream_key | text | 否 | primary；枚举=primary | stream_key；control_only；引入批次10 |

主键：`id`。
- 唯一：`sequence`；NULLS DISTINCT。
- 唯一：`request_id, resource_kind, resource_ref, scope_code`；NULLS DISTINCT。
- 外键：`(request_id) → deletion_requests(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(policy_version_id) → policy_versions(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(stream_key) → deletion_stream_state(stream_key)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(sequence)`；批次10。
- CHECK设计：`enum(stream_key) {"values": ["primary"]}`；批次10。
- 索引候选：`policy_version_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`stream_key`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-DELETE, TX-RESTORE, TX-REGISTRY。

## deletion_requests
阶段：M1基础控制面；用途：保存D044明确选择和真实清理进展，未完成不伪报。数据类别：DC-15 / DC-22；期限：RT-05 / RT-11；来源：D044 / D065 / D080 / D082 / D083。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次10 |
| policy_version_id | uuid | 否 | 无 | policy_version_id；control_only；引入批次10 |
| public_content_choice | text | 否 | 无；枚举=delete,deidentify | public_content_choice；control_only；引入批次10 |
| deidentify_consent | boolean | 否 | 无 | deidentify_consent；control_only；引入批次10 |
| state | text | 否 | requested；枚举=requested,verified,access_revoked,suppression_recorded,cleaning,online_cleaned,backup_expiry_pending,restricted_retention,fully_processed | state；control_only；引入批次10 |
| requested_at | timestamptz | 否 | server_now | requested_at；control_only；引入批次10 |
| online_cleaned_at | timestamptz | 是 | 无 | online_cleaned_at；control_only；引入批次10 |
| fully_processed_at | timestamptz | 是 | 无 | fully_processed_at；control_only；引入批次10 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次10 |

主键：`id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(policy_version_id) → policy_versions(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`implies_value(public_content_choice, deidentify_consent) {"when": "deidentify", "then": true}`；批次10。
- CHECK设计：`positive(resource_version)`；批次10。
- CHECK设计：`enum(public_content_choice) {"values": ["delete", "deidentify"]}`；批次10。
- CHECK设计：`enum(state) {"values": ["requested", "verified", "access_revoked", "suppression_recorded", "cleaning", "online_cleaned", "backup_expiry_pending", "restricted_retention", "fully_processed"]}`；批次10。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`policy_version_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-DELETE。
实施门禁：B06 blocks deidentify branch; G-DATA/G-IDENTITY remain。

## deletion_stream_state
阶段：M1基础控制面；用途：删除账本提交水位，事务内锁定更新，不把原生sequence当无缺口日志。数据类别：DC-22；期限：RT-11；来源：D044 / D065 / D080 / D082。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| stream_key | text | 否 | primary；枚举=primary | stream_key；control_only；引入批次10 |
| minimum_retained_sequence | bigint | 否 | 1 | minimum_retained_sequence；control_only；引入批次10 |
| last_committed_sequence | bigint | 否 | 0 | last_committed_sequence；control_only；引入批次10 |

主键：`stream_key`。
- CHECK设计：`positive(minimum_retained_sequence)`；批次10。
- CHECK设计：`nonnegative(last_committed_sequence)`；批次10。
- CHECK设计：`enum(stream_key) {"values": ["primary"]}`；批次10。
事务/权限：TX-DELETE, TX-RESTORE。

## idempotency_operations
阶段：M1基础控制面；用途：操作键绑定主体/授权范围与请求指纹；不存响应正文。数据类别：DC-01；期限：RT-01；来源：D004 / D073 / D086。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| user_id | uuid | 是 | 无 | user_id；control_only；引入批次10 |
| admin_id | uuid | 是 | 无 | admin_id；control_only；引入批次10 |
| subject_kind | text | 否 | 无；枚举=user,admin | subject_kind；control_only；引入批次10 |
| subject_ref | uuid | 否 | 无 | subject_ref；control_only；引入批次10 |
| operation_code | text | 否 | 无 | operation_code；control_only；引入批次10 |
| scope_ref | text | 否 | 无 | scope_ref；control_only；引入批次10 |
| operation_key | text | 否 | 无 | operation_key；control_only；引入批次10 |
| request_fingerprint | bytea | 否 | 无 | request_fingerprint；control_only；引入批次10 |
| fingerprint_key_version | text | 否 | 无 | fingerprint_key_version；control_only；引入批次10 |
| state | text | 否 | started；枚举=started,committed,failed | state；control_only；引入批次10 |
| result_kind | text | 是 | 无 | result_kind；control_only；引入批次10 |
| result_ref | uuid | 是 | 无 | result_ref；control_only；引入批次10 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |

主键：`id`。
- 唯一：`subject_kind, subject_ref, operation_code, scope_ref, operation_key`；NULLS DISTINCT。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`exactly_one_nonnull(user_id, admin_id)`；批次10。
- CHECK设计：`typed_subject_match(subject_kind, subject_ref, user_id, admin_id)`；批次10。
- CHECK设计：`time_after(expires_at, created_at)`；批次10。
- CHECK设计：`enum(subject_kind) {"values": ["user", "admin"]}`；批次10。
- CHECK设计：`enum(state) {"values": ["started", "committed", "failed"]}`；批次10。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-IDEMPOTENCY。
实施门禁：PAR idempotency expiry remains candidate; subject_ref must match typed subject。

## identity_bindings
阶段：M1基础控制面；用途：提供方绑定的受限工程形状，提供方仍待APP-DEC-01。数据类别：DC-01；期限：RT-01；来源：D004 / D073 / D086。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次10 |
| provider_code | text | 否 | 无 | provider_code；control_only；引入批次10；APP-DEC-01 |
| subject_ciphertext | bytea | 否 | 无 | subject_ciphertext；control_only；引入批次10 |
| subject_lookup_digest | bytea | 否 | 无 | subject_lookup_digest；control_only；引入批次10 |
| key_version | text | 否 | 无 | key_version；control_only；引入批次10 |
| revoked_at | timestamptz | 是 | 无 | revoked_at；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次10 |

主键：`id`。
- 唯一：`provider_code, subject_lookup_digest`；NULLS DISTINCT。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-AUTH。
实施门禁：APP-DEC-01; lookup/key rotation design must be reviewed before use。

## outbox_events
阶段：M1基础控制面；用途：业务事实与投递意图同一事务，不把正文复制到队列。数据类别：DC-15 / DC-22 / DC-07；期限：RT-03 / RT-05 / RT-11；来源：D017 / D043 / D044 / D065 / D080 / D082 / D083 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| event_key | text | 否 | 无 | event_key；control_only；引入批次10 |
| event_kind | text | 否 | 无 | event_kind；control_only；引入批次10 |
| resource_kind | text | 否 | 无 | resource_kind；control_only；引入批次10 |
| resource_ref | uuid | 否 | 无 | resource_ref；control_only；引入批次10 |
| resource_version | integer | 否 | 无 | resource_version；control_only；引入批次10 |
| state | text | 否 | pending；枚举=pending,delivered,failed | state；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |

主键：`id`。
- 唯一：`event_key`；NULLS DISTINCT。
- CHECK设计：`positive(resource_version)`；批次10。
- CHECK设计：`enum(state) {"values": ["pending", "delivered", "failed"]}`；批次10。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-OUTBOX, TX-REGISTRY。

## policy_versions
阶段：M1基础控制面；用途：登记负责人已确认政策版本；不自动选择法定处理依据。数据类别：DC-15 / DC-25；期限：RT-05 / RT-12；来源：D044 / D082 / D083 / D084 / D094。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| policy_code | text | 否 | 无 | policy_code；control_only；引入批次10 |
| version_code | text | 否 | 无 | version_code；control_only；引入批次10 |
| approval_evidence_ref | text | 否 | 无 | approval_evidence_ref；control_only；引入批次10 |
| effective_at | timestamptz | 是 | 无 | effective_at；control_only；引入批次10 |
| legal_applicability_state | text | 否 | pending；枚举=pending,verified | legal_applicability_state；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |

主键：`id`。
- 唯一：`policy_code, version_code`；NULLS DISTINCT。
- CHECK设计：`enum(legal_applicability_state) {"values": ["pending", "verified"]}`；批次10。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-POLICY。
实施门禁：G-DATA。

## privacy_settings
阶段：M1基础控制面；用途：仅已批准的默认私密可见性与联系设置，不建兴趣字典。数据类别：DC-04 / DC-10；期限：RT-01；来源：D011 / D015 / D017 / D043。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次10 |
| follows_visibility | text | 否 | private；枚举=private,public | follows_visibility；control_only；引入批次10 |
| likes_visibility | text | 否 | private；枚举=private,public | likes_visibility；control_only；引入批次10 |
| contact_policy_code | text | 否 | policy_unconfigured | contact_policy_code；control_only；引入批次10；PM-14 contact policy mapping |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次10 |

主键：`user_id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`positive(resource_version)`；批次10。
- CHECK设计：`enum(follows_visibility) {"values": ["private", "public"]}`；批次10。
- CHECK设计：`enum(likes_visibility) {"values": ["private", "public"]}`；批次10。
事务/权限：TX-AUTH。

## purpose_authorizations
阶段：M1基础控制面；用途：按目的记录告知/同意/撤回，不复制处理正文。数据类别：DC-15；期限：RT-05；来源：D044 / D082 / D083。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次10 |
| policy_version_id | uuid | 否 | 无 | policy_version_id；control_only；引入批次10 |
| purpose_code | text | 否 | 无 | purpose_code；control_only；引入批次10 |
| action | text | 否 | 无；枚举=granted,denied,withdrawn | action；control_only；引入批次10 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次10 |
| notice_version | text | 否 | 无 | notice_version；control_only；引入批次10 |

主键：`id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(policy_version_id) → policy_versions(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(action) {"values": ["granted", "denied", "withdrawn"]}`；批次10。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`policy_version_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POLICY。
实施门禁：G-DATA; no substitute for lawful basis。

## retention_holds
阶段：M1基础控制面；用途：有据留置只保全明确对象，不能空值无限续存。数据类别：DC-13 / DC-22；期限：RT-04 / RT-11；来源：D017 / D044 / D046 / D065 / D080 / D082 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| policy_version_id | uuid | 否 | 无 | policy_version_id；control_only；引入批次10 |
| resource_kind | text | 否 | 无 | resource_kind；control_only；引入批次10 |
| resource_ref | uuid | 否 | 无 | resource_ref；control_only；引入批次10 |
| basis_ref | text | 否 | 无 | basis_ref；control_only；引入批次10 |
| approved_by | uuid | 是 | 无 | approved_by；control_only；引入批次10 |
| reviewed_by | uuid | 是 | 无 | reviewed_by；control_only；引入批次10 |
| starts_at | timestamptz | 否 | 无 | starts_at；control_only；引入批次10 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次10 |
| review_due_at | timestamptz | 否 | 无 | review_due_at；control_only；引入批次10 |
| state | text | 否 | pending；枚举=pending,approved,expired,released | state；control_only；引入批次10 |
| purpose_code | text | 否 | 无 | purpose_code；control_only；引入批次10 |

主键：`id`。
- 外键：`(policy_version_id) → policy_versions(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(approved_by) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(reviewed_by) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`time_after(expires_at, starts_at)`；批次10。
- CHECK设计：`all_present_when(state, approved_by, reviewed_by) {"when": ["approved"]}`；批次10。
- CHECK设计：`enum(state) {"values": ["pending", "approved", "expired", "released"]}`；批次10。
- 索引候选：`policy_version_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`approved_by`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`reviewed_by`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
事务/权限：TX-HOLD, TX-REGISTRY。
实施门禁：G-ADMIN/G-DATA; generic resource is registry checked, not a cross-table FK。

## security_events
阶段：M1基础控制面；用途：最小安全事件，不记录token或任意异常对象。数据类别：DC-16；期限：RT-06；来源：D073 / D082 / D086。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| event_kind | text | 否 | 无 | event_kind；control_only；引入批次10 |
| result_code | text | 否 | 无 | result_code；control_only；引入批次10 |
| request_ref | uuid | 否 | 无 | request_ref；control_only；引入批次10 |
| subject_user_id | uuid | 是 | 无 | subject_user_id；control_only；引入批次10 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次10 |
| network_reference | text | 是 | 无 | network_reference；control_only；引入批次10；professional log-field applicability |

主键：`id`。
- 外键：`(subject_user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 索引候选：`subject_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-AUDIT。
实施门禁：RT-06 applies only to verified log categories。

## sessions
阶段：M1基础控制面；用途：学生或后台会话恰一个主体；不选择JWT或登录提供方。数据类别：DC-01；期限：RT-01；来源：D004 / D073 / D086。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| user_id | uuid | 是 | 无 | user_id；control_only；引入批次10 |
| admin_id | uuid | 是 | 无 | admin_id；control_only；引入批次10 |
| token_digest | bytea | 否 | 无 | token_digest；control_only；引入批次10 |
| token_key_version | text | 否 | 无 | token_key_version；control_only；引入批次10 |
| authorization_epoch | integer | 否 | 无 | authorization_epoch；control_only；引入批次10 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次10 |
| revoked_at | timestamptz | 是 | 无 | revoked_at；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |

主键：`id`。
- 唯一：`token_digest`；NULLS DISTINCT。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次10；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`exactly_one_nonnull(user_id, admin_id)`；批次10。
- CHECK设计：`positive(authorization_epoch)`；批次10。
- CHECK设计：`time_after(expires_at, created_at)`；批次10。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-AUTH。
实施门禁：G-IDENTITY/G-ADMIN; candidate TTL not frozen。

## users
阶段：M1基础控制面；用途：账号状态和校园资格分离；不放姓名/全学号/证件影像。数据类别：DC-01 / DC-03；期限：RT-01；来源：D004 / D010 / D053 / D054 / D073 / D086。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次10 |
| account_state | text | 否 | active；枚举=active,frozen,deletion_pending,deleted | account_state；control_only；引入批次10 |
| campus_identity | text | 否 | unverified；枚举=unverified,student,alumni | campus_identity；control_only；引入批次10 |
| authorization_epoch | integer | 否 | 1 | authorization_epoch；control_only；引入批次10 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次10 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次10 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次10 |

主键：`id`。
- CHECK设计：`positive(authorization_epoch, resource_version)`；批次10。
- CHECK设计：`enum(account_state) {"values": ["active", "frozen", "deletion_pending", "deleted"]}`；批次10。
- CHECK设计：`enum(campus_identity) {"values": ["unverified", "student", "alumni"]}`；批次10。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-AUTH, TX-DELETE。

## file_artifacts
阶段：M1私有文件；用途：原件、派生件、缩略图及对象版本均可追踪删除。数据类别：DC-02 / DC-06 / DC-08 / DC-23；期限：RT-01 / RT-02 / RT-03 / RT-09；来源：D010 / D012 / D017 / D043 / D054 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次20 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次20 |
| artifact_kind | text | 否 | 无；枚举=quarantined_original,sanitized,thumbnail | artifact_kind；control_only；引入批次20 |
| private_storage_key | text | 否 | 无 | private_storage_key；control_only；引入批次20 |
| storage_version | text | 否 | 无 | storage_version；control_only；引入批次20 |
| fingerprint | bytea | 否 | 无 | fingerprint；control_only；引入批次20 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次20 |
| purge_due_at | timestamptz | 是 | 无 | purge_due_at；control_only；引入批次20 |
| purged_at | timestamptz | 是 | 无 | purged_at；control_only；引入批次20 |

主键：`id`。
- 唯一：`private_storage_key, storage_version`；NULLS DISTINCT。
- 外键：`(file_id) → files(id)`；MATCH SIMPLE；引入批次20；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(artifact_kind) {"values": ["quarantined_original", "sanitized", "thumbnail"]}`；批次20。
- 索引候选：`file_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`purge_due_at`；有限清理扫描候选；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-FILE, TX-DELETE。

## file_processing_events
阶段：M1私有文件；用途：检测/审核绑定文件版本与指纹，旧结果不覆盖。数据类别：DC-02 / DC-23；期限：RT-02 / RT-09；来源：D010 / D054 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次20 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次20 |
| content_version | integer | 否 | 无 | content_version；control_only；引入批次20 |
| fingerprint | bytea | 否 | 无 | fingerprint；control_only；引入批次20 |
| step | text | 否 | 无；枚举=decode,malware_scan,metadata_strip,moderation | step；control_only；引入批次20 |
| result | text | 否 | 无；枚举=pending,passed,rejected,unavailable | result；control_only；引入批次20 |
| event_key | text | 否 | 无 | event_key；control_only；引入批次20 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次20 |

主键：`id`。
- 唯一：`event_key`；NULLS DISTINCT。
- 外键：`(file_id) → files(id)`；MATCH SIMPLE；引入批次20；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(content_version)`；批次20。
- CHECK设计：`enum(step) {"values": ["decode", "malware_scan", "metadata_strip", "moderation"]}`；批次20。
- CHECK设计：`enum(result) {"values": ["pending", "passed", "rejected", "unavailable"]}`；批次20。
- 索引候选：`file_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-FILE, TX-MODERATION。

## file_uploads
阶段：M1私有文件；用途：先有本人暂存范围，再绑定尚未创建的认证申请/帖子。数据类别：DC-23；期限：RT-09；来源：D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次20 |
| owner_user_id | uuid | 否 | 无 | owner_user_id；control_only；引入批次20 |
| context_kind | text | 否 | 无；枚举=self_verification,new_post,post,conversation | context_kind；control_only；引入批次20 |
| purpose | text | 否 | 无；枚举=verification,public_image,message_image,report_evidence,feedback_evidence | purpose；control_only；引入批次20 |
| state | text | 否 | reserved；枚举=reserved,receiving,closed,expired | state；control_only；引入批次20 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次20 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次20 |

主键：`id`。
- 唯一：`id, owner_user_id, purpose`；NULLS DISTINCT。
- 外键：`(owner_user_id) → users(id)`；MATCH SIMPLE；引入批次20；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(context_kind) {"values": ["self_verification"], "until_phase": 40, "interim": true}`；批次20。
- CHECK设计：`enum(purpose) {"values": ["verification"], "until_phase": 40, "interim": true}`；批次20。
- CHECK设计：`enum(context_kind) {"values": ["self_verification", "new_post", "post"], "until_phase": 50, "interim": true}`；批次40。
- CHECK设计：`enum(context_kind) {"values": ["self_verification", "new_post", "post", "conversation"]}`；批次20。
- CHECK设计：`enum(purpose) {"values": ["verification", "public_image", "message_image", "report_evidence", "feedback_evidence"]}`；批次20。
- CHECK设计：`enum(state) {"values": ["reserved", "receiving", "closed", "expired"]}`；批次20。
- 索引候选：`owner_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-FILE。
实施门禁：M1 permits self_verification only; existing post/conversation bind tables enter M2/M3。

## files
阶段：M1私有文件；用途：所有权/用途绑定上传会话；状态不是可下载授权。数据类别：DC-02 / DC-06 / DC-08 / DC-23；期限：RT-01 / RT-02 / RT-03 / RT-09；来源：D010 / D012 / D017 / D043 / D054 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次20 |
| upload_id | uuid | 否 | 无 | upload_id；control_only；引入批次20 |
| owner_user_id | uuid | 否 | 无 | owner_user_id；control_only；引入批次20 |
| purpose | text | 否 | 无；枚举=verification,public_image,message_image,report_evidence,feedback_evidence | purpose；control_only；引入批次20 |
| state | text | 否 | quarantined；枚举=quarantined,validating,sanitized,awaiting_moderation,ready,rejected,deletion_pending,purged | state；control_only；引入批次20 |
| received_size_bytes | bigint | 是 | 无 | received_size_bytes；control_only；引入批次20 |
| detected_mime | text | 是 | 无 | detected_mime；control_only；引入批次20 |
| content_fingerprint | bytea | 是 | 无 | content_fingerprint；control_only；引入批次20 |
| content_version | integer | 否 | 1 | content_version；control_only；引入批次20 |
| permission_epoch | integer | 否 | 1 | permission_epoch；control_only；引入批次20 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次20 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次20 |

主键：`id`。
- 唯一：`upload_id`；NULLS DISTINCT。
- 唯一：`id, owner_user_id, purpose`；NULLS DISTINCT。
- 唯一：`id, upload_id, owner_user_id, purpose`；NULLS DISTINCT。
- 外键：`(upload_id, owner_user_id, purpose) → file_uploads(id, owner_user_id, purpose)`；MATCH SIMPLE；引入批次20；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`positive(received_size_bytes, content_version, permission_epoch, resource_version)`；批次20。
- CHECK设计：`all_present_when(state, received_size_bytes, content_fingerprint, detected_mime) {"when": ["sanitized", "awaiting_moderation", "ready"]}`；批次20。
- CHECK设计：`enum(purpose) {"values": ["verification", "public_image", "message_image", "report_evidence", "feedback_evidence"]}`；批次20。
- CHECK设计：`enum(state) {"values": ["quarantined", "validating", "sanitized", "awaiting_moderation", "ready", "rejected", "deletion_pending", "purged"]}`；批次20。
- 索引候选：`upload_id, owner_user_id, purpose`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-FILE, TX-DELETE。

## profiles
阶段：M1私有文件；用途：真实公开资料与匿名映射分离；公开profile_ref不同于内部账号键。数据类别：DC-04；期限：RT-01；来源：D011 / D043。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次20 |
| profile_ref | uuid | 否 | 无 | profile_ref；control_only；引入批次20 |
| nickname | text | 否 | 无 | nickname；candidate_public；引入批次20 |
| bio | text | 是 | 无 | bio；candidate_public；引入批次20 |
| avatar_file_id | uuid | 是 | 无 | avatar_file_id；control_only；引入批次20 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次20 |

主键：`user_id`。
- 唯一：`profile_ref`；NULLS DISTINCT。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次20；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(avatar_file_id) → files(id)`；MATCH SIMPLE；引入批次20；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 索引候选：`avatar_file_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-PROJECTION, TX-FILE。
实施门禁：Avatar allowed-purpose/context and current safety checked transactionally; no evidence promotion。

## identity_review_events
阶段：M1认证申请；用途：审核事件和资格状态变更关联同一任务/版本。数据类别：DC-03 / DC-17；期限：RT-01 / RT-06；来源：D010 / D053 / D054 / D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次30 |
| task_id | uuid | 否 | 无 | task_id；control_only；引入批次30 |
| request_version | integer | 否 | 无 | request_version；control_only；引入批次30 |
| event_key | text | 否 | 无 | event_key；control_only；引入批次30 |
| decision | text | 否 | 无；枚举=approve,reject | decision；control_only；引入批次30 |
| reviewer_admin_id | uuid | 否 | 无 | reviewer_admin_id；control_only；引入批次30 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次30 |

主键：`id`。
- 唯一：`event_key`；NULLS DISTINCT。
- 外键：`(task_id) → identity_review_tasks(id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(reviewer_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(request_version)`；批次30。
- CHECK设计：`enum(decision) {"values": ["approve", "reject"]}`；批次30。
- 索引候选：`task_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`reviewer_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-VERIFICATION, TX-OUTBOX。

## identity_review_tasks
阶段：M1认证申请；用途：有归属的身份审核任务；不是全库材料浏览权。数据类别：DC-03 / DC-17；期限：RT-01 / RT-06；来源：D010 / D053 / D054 / D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次30 |
| request_id | uuid | 否 | 无 | request_id；control_only；引入批次30 |
| assigned_admin_id | uuid | 是 | 无 | assigned_admin_id；control_only；引入批次30 |
| request_version | integer | 否 | 无 | request_version；control_only；引入批次30 |
| state | text | 否 | unassigned；枚举=unassigned,assigned,closed,revoked | state；control_only；引入批次30 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次30 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次30 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次30 |

主键：`id`。
- 外键：`(request_id) → verification_requests(id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(assigned_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(request_version)`；批次30。
- CHECK设计：`enum(state) {"values": ["unassigned", "assigned", "closed", "revoked"]}`；批次30。
- 索引候选：`request_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`assigned_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-VERIFICATION, TX-AUTH。

## verification_evidence
阶段：M1认证申请；用途：请求和文件均绑定同一本人，私密认证用途为常量。数据类别：DC-02；期限：RT-02；来源：D010 / D054 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| request_id | uuid | 否 | 无 | request_id；control_only；引入批次30 |
| owner_user_id | uuid | 否 | 无 | owner_user_id；control_only；引入批次30 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次30 |
| purpose | text | 否 | verification；枚举=verification | purpose；control_only；引入批次30 |
| added_at | timestamptz | 否 | server_now | added_at；control_only；引入批次30 |

主键：`request_id, file_id`。
- 外键：`(request_id, owner_user_id) → verification_requests(id, user_id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(file_id, owner_user_id, purpose) → files(id, owner_user_id, purpose)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(purpose) {"values": ["verification"]}`；批次30。
- 索引候选：`request_id, owner_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`file_id, owner_user_id, purpose`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-VERIFICATION, TX-FILE。

## verification_requests
阶段：M1认证申请；用途：最小证明人工审核与身份转换，不凭schema即认证。数据类别：DC-03；期限：RT-01；来源：D010 / D053 / D054。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次30 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次30 |
| kind | text | 否 | 无；枚举=student,alumni,alumni_conversion | kind；control_only；引入批次30 |
| state | text | 否 | pending；枚举=pending,approved,rejected,withdrawn | state；control_only；引入批次30 |
| reason_code | text | 是 | 无 | reason_code；control_only；引入批次30 |
| reviewer_admin_id | uuid | 是 | 无 | reviewer_admin_id；control_only；引入批次30 |
| reviewed_at | timestamptz | 是 | 无 | reviewed_at；control_only；引入批次30 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次30 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次30 |

主键：`id`。
- 唯一：`id, user_id`；NULLS DISTINCT。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(reviewer_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次30；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`all_or_none(reviewer_admin_id, reviewed_at)`；批次30。
- CHECK设计：`positive(resource_version)`；批次30。
- CHECK设计：`all_present_when(state, reviewer_admin_id, reviewed_at) {"when": ["approved", "rejected"]}`；批次30。
- CHECK设计：`enum(kind) {"values": ["student", "alumni", "alumni_conversion"]}`；批次30。
- CHECK设计：`enum(state) {"values": ["pending", "approved", "rejected", "withdrawn"]}`；批次30。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`reviewer_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-VERIFICATION。
实施门禁：G-IDENTITY/G-DATA/G-FILE。
