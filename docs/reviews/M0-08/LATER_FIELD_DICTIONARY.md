# M0-08｜后续M2–M5字段字典

字段、空值、默认和约束为可审查设计。`server_now/server_maintained`是服务端职责符号，`无`表示无隐式默认；不是可执行DDL。所有主键/唯一/外键默认NO ACTION，清理按受控流程，不能自动级联删除隐私证据。CHECK采用[evidence/model_catalog.json](evidence/model_catalog.json)的结构化记法，真实PostgreSQL语法、触发器与迁移由后续独立阶段落实。

## announcements
阶段：M2内容及必要治理；用途：独立公告实体与版本；不借公告创建组织管理系统。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044 / D033。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| title | text | 否 | 无 | title；candidate_public；引入批次40 |
| body | text | 否 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次40 |
| state | text | 否 | unpublished；枚举=unpublished,published,withdrawn | state；control_only；引入批次40 |
| created_by_admin_id | uuid | 否 | 无 | created_by_admin_id；control_only；引入批次40 |
| content_version | integer | 否 | 1 | content_version；control_only；引入批次40 |
| reviewed_version | integer | 是 | 无 | reviewed_version；control_only；引入批次40 |
| published_at | timestamptz | 是 | 无 | published_at；control_only；引入批次40 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次40 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次40 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次40 |

主键：`id`。
- 外键：`(created_by_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(content_version, resource_version)`；批次40。
- CHECK设计：`equal_when(state, reviewed_version, content_version) {"when": "published"}`；批次40。
- CHECK设计：`enum(state) {"values": ["unpublished", "published", "withdrawn"]}`；批次40。
- 索引候选：`created_by_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-ANNOUNCEMENT, TX-MODERATION。
实施门禁：Approved announcement capability/MFA/current visibility; no school endorsement implied。

## categories
阶段：M2内容及必要治理；用途：固定七主类，失物/活动不是新增一级分类。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| code | text | 否 | 无；枚举=errand,secondhand,carpool,group_purchase,partner,help,campus_life | code；control_only；引入批次40 |
| display_name | text | 否 | 无 | display_name；candidate_public；引入批次40 |

主键：`code`。
- CHECK设计：`enum(code) {"values": ["errand", "secondhand", "carpool", "group_purchase", "partner", "help", "campus_life"]}`；批次40。
事务/权限：。

## locations
阶段：M2内容及必要治理；用途：常用地点字典；自填位置按当前表单另存，不取持续定位。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| code | text | 否 | 无 | code；control_only；引入批次40 |
| label | text | 否 | 无 | label；candidate_public；引入批次40 |
| enabled | boolean | 否 | True | enabled；control_only；引入批次40 |

主键：`id`。
- 唯一：`code`；NULLS DISTINCT。
事务/权限：。

## moderation_events
阶段：M2内容及必要治理；用途：审核适配器事件按源事实去重，不直接改业务完成状态。数据类别：DC-05 / DC-17；期限：RT-01 / RT-06；来源：D006 / D011 / D024 / D028 / D044 / D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| task_id | uuid | 否 | 无 | task_id；control_only；引入批次40 |
| content_version | integer | 否 | 无 | content_version；control_only；引入批次40 |
| fingerprint | bytea | 否 | 无 | fingerprint；control_only；引入批次40 |
| event_key | text | 否 | 无 | event_key；control_only；引入批次40 |
| decision | text | 否 | 无；枚举=approve,reject | decision；control_only；引入批次40 |
| recorded_at | timestamptz | 否 | server_now | recorded_at；control_only；引入批次40 |

主键：`id`。
- 唯一：`event_key`；NULLS DISTINCT。
- 外键：`(task_id) → moderation_tasks(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(content_version)`；批次40。
- CHECK设计：`enum(decision) {"values": ["approve", "reject"]}`；批次40。
- 索引候选：`task_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-MODERATION, TX-OUTBOX。

## moderation_tasks
阶段：M2内容及必要治理；用途：内容审核任务绑定具体资源/版本/指纹，后续目标FK分期添加。数据类别：DC-05 / DC-17；期限：RT-01 / RT-06；来源：D006 / D011 / D024 / D028 / D044 / D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| target_kind | text | 否 | 无；枚举=post,file,comment,message | target_kind；control_only；引入批次40 |
| post_id | uuid | 是 | 无 | post_id；control_only；引入批次40 |
| file_id | uuid | 是 | 无 | file_id；control_only；引入批次40 |
| comment_id | uuid | 是 | 无 | comment_id；control_only；引入批次50 |
| message_id | uuid | 是 | 无 | message_id；control_only；引入批次50 |
| content_version | integer | 否 | 无 | content_version；control_only；引入批次40 |
| fingerprint | bytea | 否 | 无 | fingerprint；control_only；引入批次40 |
| assigned_admin_id | uuid | 是 | 无 | assigned_admin_id；control_only；引入批次40 |
| state | text | 否 | pending；枚举=pending,assigned,approved,rejected,revoked | state；control_only；引入批次40 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次40 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次40 |

主键：`id`。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(file_id) → files(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(assigned_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(comment_id) → comments(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(message_id) → messages(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`typed_target(target_kind, post_id, file_id, comment_id, message_id) {"mapping": {"post": "post_id", "file": "file_id", "comment": "comment_id", "message": "message_id"}}`；批次50。
- CHECK设计：`positive(content_version, resource_version)`；批次40。
- CHECK设计：`typed_target(target_kind, post_id, file_id) {"mapping": {"post": "post_id", "file": "file_id"}, "until_phase": 50, "interim": true}`；批次40。
- CHECK设计：`enum(target_kind) {"values": ["post", "file", "comment", "message"]}`；批次40。
- CHECK设计：`enum(state) {"values": ["pending", "assigned", "approved", "rejected", "revoked"]}`；批次40。
- 索引候选：`post_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`file_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`assigned_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`comment_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`message_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
事务/权限：TX-MODERATION。

## post_carpool_details
阶段：M2内容及必要治理；用途：类型化分类字段，不开放无限JSON容器。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| category_code | text | 否 | carpool；枚举=carpool | category_code；control_only；引入批次40 |
| origin | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| destination | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| departure_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| total_capacity | integer | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| cost_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |

主键：`post_id`。
- 外键：`(post_id, category_code) → posts(id, category_code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`at_least(total_capacity) {"value": 1}`；批次40。
- CHECK设计：`enum(category_code) {"values": ["carpool"]}`；批次40。
- 索引候选：`post_id, category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POST。
实施门禁：G-FORM/G-SCENE; nullable storage is not permission to publish incomplete forms。

## post_errand_details
阶段：M2内容及必要治理；用途：类型化分类字段，不开放无限JSON容器。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| category_code | text | 否 | errand；枚举=errand | category_code；control_only；引入批次40 |
| pickup | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| dropoff | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| reward_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| finish_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |

主键：`post_id`。
- 外键：`(post_id, category_code) → posts(id, category_code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`enum(category_code) {"values": ["errand"]}`；批次40。
- 索引候选：`post_id, category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POST。
实施门禁：G-FORM/G-SCENE; nullable storage is not permission to publish incomplete forms。

## post_group_purchase_details
阶段：M2内容及必要治理；用途：类型化分类字段，不开放无限JSON容器。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| category_code | text | 否 | group_purchase；枚举=group_purchase | category_code；control_only；引入批次40 |
| subtype | text | 是 | 无；枚举=buy_request,carry_offer,group_order | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| goods | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| quantity_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| purchase_place | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| deadline_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| cost_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| target_people | integer | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |

主键：`post_id`。
- 唯一：`post_id, subtype`；NULLS DISTINCT。
- 外键：`(post_id, category_code) → posts(id, category_code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`at_least(target_people) {"value": 1}`；批次40。
- CHECK设计：`enum(category_code) {"values": ["group_purchase"]}`；批次40。
- CHECK设计：`enum(subtype) {"values": ["buy_request", "carry_offer", "group_order"]}`；批次40。
- 索引候选：`post_id, category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POST。
实施门禁：G-FORM/G-SCENE; nullable storage is not permission to publish incomplete forms。

## post_help_details
阶段：M2内容及必要治理；用途：类型化分类字段，不开放无限JSON容器。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| category_code | text | 否 | help；枚举=help | category_code；control_only；引入批次40 |
| subtype | text | 是 | 无；枚举=general,lost,found | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| item_type | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| event_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| location | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| public_description | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| custody_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| deadline_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |

主键：`post_id`。
- 唯一：`post_id, subtype`；NULLS DISTINCT。
- 外键：`(post_id, category_code) → posts(id, category_code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`enum(category_code) {"values": ["help"]}`；批次40。
- CHECK设计：`enum(subtype) {"values": ["general", "lost", "found"]}`；批次40。
- 索引候选：`post_id, category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POST。
实施门禁：G-FORM/G-SCENE; nullable storage is not permission to publish incomplete forms。

## post_images
阶段：M2内容及必要治理；用途：作者与文件所有者及公开图片用途均一致。数据类别：DC-06；期限：RT-01；来源：D012 / D043 / D081。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| owner_user_id | uuid | 否 | 无 | owner_user_id；control_only；引入批次40 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次40 |
| purpose | text | 否 | public_image；枚举=public_image | purpose；control_only；引入批次40 |
| position | integer | 否 | 无 | position；control_only；引入批次40 |

主键：`post_id, file_id`。
- 唯一：`post_id, position`；NULLS DISTINCT。
- 外键：`(post_id, owner_user_id) → post_owners(post_id, user_id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(file_id, owner_user_id, purpose) → files(id, owner_user_id, purpose)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`nonnegative(position)`；批次40。
- CHECK设计：`enum(purpose) {"values": ["public_image"]}`；批次40。
- 索引候选：`post_id, owner_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`file_id, owner_user_id, purpose`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-FILE, TX-POST。

## post_locations
阶段：M2内容及必要治理；用途：自填与字典位置分开，关联不证明现场资格。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| location_id | uuid | 是 | 无 | location_id；control_only；引入批次40 |
| custom_label | text | 是 | 无 | custom_label；candidate_public；引入批次40 |

主键：`post_id`。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(location_id) → locations(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`exactly_one_nonnull(location_id, custom_label)`；批次40。
- 索引候选：`location_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：。
实施门禁：G-FORM location requiredness/precision remains scenario-specific。

## post_owners
阶段：M2内容及必要治理；用途：受保护作者映射，默认不联结到公开DTO。数据类别：DC-09；期限：RT-01；来源：D011 / D017 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次40 |

主键：`post_id`。
- 唯一：`post_id, user_id`；NULLS DISTINCT。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-PROJECTION, TX-DELETE。

## post_partner_details
阶段：M2内容及必要治理；用途：类型化分类字段，不开放无限JSON容器。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| category_code | text | 否 | partner；枚举=partner | category_code；control_only；引入批次40 |
| subtype | text | 是 | 无；枚举=partner,activity | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| activity_name | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| start_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| end_at | timestamptz | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| location | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| total_capacity | integer | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| admission | text | 是 | 无；枚举=direct,review | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| target_people | integer | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |

主键：`post_id`。
- 唯一：`post_id, subtype`；NULLS DISTINCT。
- 外键：`(post_id, category_code) → posts(id, category_code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`at_least(total_capacity) {"value": 1}`；批次40。
- CHECK设计：`at_least(target_people) {"value": 1}`；批次40。
- CHECK设计：`enum(category_code) {"values": ["partner"]}`；批次40。
- CHECK设计：`enum(subtype) {"values": ["partner", "activity"]}`；批次40。
- CHECK设计：`enum(admission) {"values": ["direct", "review"]}`；批次40。
- 索引候选：`post_id, category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POST。
实施门禁：G-FORM/G-SCENE; nullable storage is not permission to publish incomplete forms。

## post_secondhand_details
阶段：M2内容及必要治理；用途：类型化分类字段，不开放无限JSON容器。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |
| category_code | text | 否 | secondhand；枚举=secondhand | category_code；control_only；引入批次40 |
| price_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| condition_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| handover_text | text | 是 | 无 | M0-06允许字段；必填/金额/场景门禁不由存储列取消；candidate_public；引入批次40；G-FORM/G-SCENE |
| price_amount | numeric | 是 | 无 | price_amount；control_only；引入批次40；G-FORM numeric normalization/currency not approved |
| currency_code | text | 是 | 无 | currency_code；control_only；引入批次40；G-FORM |

主键：`post_id`。
- 外键：`(post_id, category_code) → posts(id, category_code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`enum(category_code) {"values": ["secondhand"]}`；批次40。
- 索引候选：`post_id, category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-POST。
实施门禁：G-FORM/G-SCENE; nullable storage is not permission to publish incomplete forms。

## post_upload_contexts
阶段：M2内容及必要治理；用途：已有帖子上传范围的真实类型化绑定，不允许M1前向引用。数据类别：DC-06 / DC-23；期限：RT-01 / RT-09；来源：D012 / D043 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| upload_id | uuid | 否 | 无 | upload_id；control_only；引入批次40 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次40 |

主键：`upload_id`。
- 外键：`(upload_id) → file_uploads(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`post_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-FILE。

## posts
阶段：M2内容及必要治理；用途：内容业务状态/审核状态/版本各自独立，表内无真实作者字段。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| category_code | text | 否 | 无；枚举=errand,secondhand,carpool,group_purchase,partner,help,campus_life | category_code；control_only；引入批次40 |
| title | text | 是 | 无 | title；candidate_public；引入批次40 |
| body | text | 否 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次40 |
| is_anonymous | boolean | 否 | 无 | is_anonymous；control_only；引入批次40 |
| topic | text | 是 | 无；枚举=校园日常,校园美食,学习生活,校园风景,今日心情 | topic；candidate_public；引入批次40 |
| business_state | text | 否 | active；枚举=active,completed,expired,deleted | business_state；control_only；引入批次40 |
| moderation_state | text | 否 | pending；枚举=pending,approved,rejected | moderation_state；control_only；引入批次40 |
| content_version | integer | 否 | 1 | content_version；control_only；引入批次40 |
| reviewed_version | integer | 是 | 无 | reviewed_version；control_only；引入批次40 |
| expires_at | timestamptz | 是 | 无 | expires_at；control_only；引入批次40 |
| deleted_at | timestamptz | 是 | 无 | deleted_at；control_only；引入批次40 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次40 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次40 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次40 |

主键：`id`。
- 唯一：`id, category_code`；NULLS DISTINCT。
- 外键：`(category_code) → categories(code)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(content_version, resource_version)`；批次40。
- CHECK设计：`title_by_category(category_code, title)`；批次40。
- CHECK设计：`topic_by_category(category_code, topic)`；批次40。
- CHECK设计：`equal_when(moderation_state, reviewed_version, content_version) {"when": "approved"}`；批次40。
- CHECK设计：`enum(category_code) {"values": ["errand", "secondhand", "carpool", "group_purchase", "partner", "help", "campus_life"]}`；批次40。
- CHECK设计：`enum(topic) {"values": ["校园日常", "校园美食", "学习生活", "校园风景", "今日心情"]}`；批次40。
- CHECK设计：`enum(business_state) {"values": ["active", "completed", "expired", "deleted"]}`；批次40。
- CHECK设计：`enum(moderation_state) {"values": ["pending", "approved", "rejected"]}`；批次40。
- 索引候选：`category_code`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-POST, TX-MODERATION, TX-PROJECTION。

## report_evidence
阶段：M2内容及必要治理；用途：案件仅保存获准必要片段或私密文件，不复制完整会话。数据类别：DC-13；期限：RT-04；来源：D017 / D046 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| report_id | uuid | 否 | 无 | report_id；control_only；引入批次40 |
| file_id | uuid | 是 | 无 | file_id；control_only；引入批次40 |
| necessary_excerpt | text | 是 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次40 |
| policy_version_id | uuid | 否 | 无 | policy_version_id；control_only；引入批次40 |
| purge_due_at | timestamptz | 是 | 无 | purge_due_at；control_only；引入批次40 |

主键：`id`。
- 外键：`(report_id) → reports(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(file_id) → files(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(policy_version_id) → policy_versions(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`exactly_one_nonnull(file_id, necessary_excerpt)`；批次40。
- 索引候选：`report_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`file_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`policy_version_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`purge_due_at`；有限清理扫描候选；未测执行计划。
事务/权限：TX-REPORT, TX-HOLD。
实施门禁：Evidence file purpose/safety and excerpt minimization require case authorization。

## report_tasks
阶段：M2内容及必要治理；用途：举报处置任务有案件归属，随M2举报建立，不后置到M4。数据类别：DC-13 / DC-17；期限：RT-04 / RT-06；来源：D017 / D046 / D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| report_id | uuid | 否 | 无 | report_id；control_only；引入批次40 |
| assigned_admin_id | uuid | 是 | 无 | assigned_admin_id；control_only；引入批次40 |
| state | text | 否 | unassigned；枚举=unassigned,assigned,closed,revoked | state；control_only；引入批次40 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次40 |

主键：`id`。
- 外键：`(report_id) → reports(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(assigned_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(state) {"values": ["unassigned", "assigned", "closed", "revoked"]}`；批次40。
- 索引候选：`report_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`assigned_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
事务/权限：TX-REPORT, TX-AUTH。
实施门禁：Actual task assignment/capability approval still required。

## reports
阶段：M2内容及必要治理；用途：举报有类型化目标，不因举报获得全历史调阅权。数据类别：DC-13；期限：RT-04；来源：D017 / D046 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次40 |
| reporter_user_id | uuid | 否 | 无 | reporter_user_id；control_only；引入批次40 |
| target_kind | text | 否 | 无；枚举=post,comment,message | target_kind；control_only；引入批次40 |
| post_id | uuid | 是 | 无 | post_id；control_only；引入批次40 |
| comment_id | uuid | 是 | 无 | comment_id；control_only；引入批次50 |
| conversation_id | uuid | 是 | 无 | conversation_id；control_only；引入批次50 |
| message_id | uuid | 是 | 无 | message_id；control_only；引入批次50 |
| reason_code | text | 否 | 无 | reason_code；control_only；引入批次40 |
| necessary_statement | text | 是 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次40 |
| state | text | 否 | submitted；枚举=submitted,assigned,closed | state；control_only；引入批次40 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次40 |

主键：`id`。
- 外键：`(reporter_user_id) → users(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次40；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(comment_id) → comments(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- 外键：`(conversation_id, message_id) → messages(conversation_id, id)`；MATCH FULL；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`typed_target(target_kind, post_id, comment_id, message_id) {"mapping": {"post": "post_id", "comment": "comment_id", "message": "message_id"}}`；批次50。
- CHECK设计：`all_or_none(conversation_id, message_id)`；批次50。
- CHECK设计：`typed_target(target_kind, post_id) {"mapping": {"post": "post_id"}, "until_phase": 50, "interim": true}`；批次40。
- CHECK设计：`enum(target_kind) {"values": ["post", "comment", "message"]}`；批次40。
- CHECK设计：`enum(state) {"values": ["submitted", "assigned", "closed"]}`；批次40。
- 索引候选：`reporter_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`post_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`comment_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`conversation_id, message_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-REPORT。
实施门禁：M2 post-only targets; M3 extends schema/FK and permitted target kinds。

## comment_likes
阶段：M3社交与消息；用途：批准P1评论点赞去重，行为名单受隐私限制。数据类别：DC-10；期限：RT-01；来源：D015 / D017 / D043。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| comment_id | uuid | 否 | 无 | comment_id；control_only；引入批次50 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |

主键：`comment_id, user_id`。
- 外键：`(comment_id) → comments(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-SOCIAL。

## comment_owners
阶段：M3社交与消息；用途：评论真实作者仅受保护域，匿名作者由同帖关系推导。数据类别：DC-09；期限：RT-01；来源：D011 / D017 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| comment_id | uuid | 否 | 无 | comment_id；control_only；引入批次50 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次50 |

主键：`comment_id`。
- 外键：`(comment_id) → comments(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-COMMENT, TX-PROJECTION。

## comments
阶段：M3社交与消息；用途：楼中楼文本，同帖复合外键；不建@/图片评论表。数据类别：DC-05；期限：RT-01；来源：D006 / D011 / D024 / D028 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次50 |
| parent_id | uuid | 是 | 无 | parent_id；control_only；引入批次50 |
| body | text | 否 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次50 |
| moderation_state | text | 否 | pending；枚举=pending,approved,rejected | moderation_state；control_only；引入批次50 |
| content_version | integer | 否 | 1 | content_version；control_only；引入批次50 |
| reviewed_version | integer | 是 | 无 | reviewed_version；control_only；引入批次50 |
| deleted_at | timestamptz | 是 | 无 | deleted_at；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次50 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次50 |

主键：`id`。
- 唯一：`post_id, id`；NULLS DISTINCT。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(post_id, parent_id) → comments(post_id, id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(content_version, resource_version)`；批次50。
- CHECK设计：`not_equal_if_present(id, parent_id)`；批次50。
- CHECK设计：`equal_when(moderation_state, reviewed_version, content_version) {"when": "approved"}`；批次50。
- CHECK设计：`enum(moderation_state) {"values": ["pending", "approved", "rejected"]}`；批次50。
- 索引候选：`post_id, parent_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-COMMENT, TX-MODERATION。
实施门禁：Root parent_id NULL intentionally uses MATCH SIMPLE; post_id must remain NOT NULL。

## conversation_files
阶段：M3社交与消息；用途：文件上传范围、文件所有者与会话成员一致。数据类别：DC-08；期限：RT-03；来源：D017 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| conversation_id | uuid | 否 | 无 | conversation_id；control_only；引入批次50 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次50 |
| upload_id | uuid | 否 | 无 | upload_id；control_only；引入批次50 |
| owner_user_id | uuid | 否 | 无 | owner_user_id；control_only；引入批次50 |
| purpose | text | 否 | message_image；枚举=message_image | purpose；control_only；引入批次50 |

主键：`conversation_id, file_id, owner_user_id`。
- 外键：`(file_id, upload_id, owner_user_id, purpose) → files(id, upload_id, owner_user_id, purpose)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(upload_id, conversation_id) → conversation_upload_contexts(upload_id, conversation_id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(conversation_id, owner_user_id) → conversation_participant_accounts(conversation_id, user_id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(purpose) {"values": ["message_image"]}`；批次50。
- 索引候选：`file_id, upload_id, owner_user_id, purpose`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`upload_id, conversation_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`conversation_id, owner_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-FILE, TX-MESSAGE。

## conversation_participant_accounts
阶段：M3社交与消息；用途：参与者到账号的受保护映射，严格属于同一会话。数据类别：DC-09；期限：RT-01；来源：D011 / D017 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| conversation_id | uuid | 否 | 无 | conversation_id；control_only；引入批次50 |
| participant_id | uuid | 否 | 无 | participant_id；control_only；引入批次50 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次50 |

主键：`conversation_id, participant_id`。
- 唯一：`conversation_id, user_id`；NULLS DISTINCT。
- 唯一：`conversation_id, participant_id, user_id`；NULLS DISTINCT。
- 外键：`(conversation_id, participant_id) → conversation_participants(conversation_id, id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-CONTACT, TX-PROJECTION, TX-DELETE。

## conversation_participants
阶段：M3社交与消息；用途：会话内局部身份不存真实账号；公开引用不跨会话复用。数据类别：DC-07 / DC-09；期限：RT-01 / RT-03；来源：D011 / D017 / D043 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| conversation_id | uuid | 否 | 无 | conversation_id；control_only；引入批次50 |
| display_ref | uuid | 否 | 无 | display_ref；control_only；引入批次50 |
| display_kind | text | 否 | 无；枚举=real,anonymous | display_kind；control_only；引入批次50 |
| state | text | 否 | active；枚举=active,revoked | state；control_only；引入批次50 |
| joined_at | timestamptz | 否 | server_now | joined_at；control_only；引入批次50 |

主键：`id`。
- 唯一：`conversation_id, id`；NULLS DISTINCT。
- 唯一：`display_ref`；NULLS DISTINCT。
- 外键：`(conversation_id) → conversations(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(display_kind) {"values": ["real", "anonymous"]}`；批次50。
- CHECK设计：`enum(state) {"values": ["active", "revoked"]}`；批次50。
事务/权限：TX-CONTACT, TX-PROJECTION。

## conversation_upload_contexts
阶段：M3社交与消息；用途：已有会话的上传范围，类型化FK而非任意resource_type/id。数据类别：DC-08 / DC-23；期限：RT-03 / RT-09；来源：D017 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| upload_id | uuid | 否 | 无 | upload_id；control_only；引入批次50 |
| conversation_id | uuid | 否 | 无 | conversation_id；control_only；引入批次50 |

主键：`upload_id`。
- 唯一：`upload_id, conversation_id`；NULLS DISTINCT。
- 外键：`(upload_id) → file_uploads(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(conversation_id) → conversations(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`conversation_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-FILE。

## conversations
阶段：M3社交与消息；用途：匿名会话绑定帖子；普通会话独立，不共用跨域身份。数据类别：DC-07；期限：RT-03；来源：D017 / D043 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| context_kind | text | 否 | 无；枚举=real,anonymous_post | context_kind；control_only；引入批次50 |
| post_id | uuid | 是 | 无 | post_id；control_only；引入批次50 |
| state | text | 否 | open；枚举=open,blocked,revoked | state；control_only；引入批次50 |
| last_sequence | bigint | 否 | 0 | last_sequence；control_only；引入批次50 |
| permission_epoch | integer | 否 | 1 | permission_epoch；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次50 |

主键：`id`。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`required_when(context_kind, post_id) {"when": "anonymous_post"}`；批次50。
- CHECK设计：`nonnegative(last_sequence)`；批次50。
- CHECK设计：`positive(permission_epoch)`；批次50。
- CHECK设计：`enum(context_kind) {"values": ["real", "anonymous_post"]}`；批次50。
- CHECK设计：`enum(state) {"values": ["open", "blocked", "revoked"]}`；批次50。
- 索引候选：`post_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-MESSAGE, TX-CONTACT。

## device_push_bindings
阶段：M3社交与消息；用途：推送token最小化并可撤回；未选择服务商不初始化SDK。数据类别：DC-19；期限：RT-08；来源：D009 / D073 / D083。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次50 |
| provider_code | text | 否 | 无 | provider_code；control_only；引入批次50 |
| token_ciphertext | bytea | 否 | 无 | token_ciphertext；control_only；引入批次50 |
| permission_scope | text | 否 | 无 | permission_scope；control_only；引入批次50 |
| authorization_epoch | integer | 否 | 无 | authorization_epoch；control_only；引入批次50 |
| revoked_at | timestamptz | 是 | 无 | revoked_at；control_only；引入批次50 |
| purge_due_at | timestamptz | 是 | 无 | purge_due_at；control_only；引入批次50 |

主键：`id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(authorization_epoch)`；批次50。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`purge_due_at`；有限清理扫描候选；未测执行计划。
事务/权限：TX-NOTIFY, TX-POLICY。
实施门禁：APP-DEC-04; provider/SDK/location not selected。

## follows
阶段：M3社交与消息；用途：真实公开资料关注，不将匿名上下文解封为账号。数据类别：DC-10；期限：RT-01；来源：D015 / D017 / D043。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| follower_user_id | uuid | 否 | 无 | follower_user_id；control_only；引入批次50 |
| followee_user_id | uuid | 否 | 无 | followee_user_id；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |

主键：`follower_user_id, followee_user_id`。
- 外键：`(follower_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(followee_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`followee_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-SOCIAL, TX-PROJECTION。

## message_attachments
阶段：M3社交与消息；用途：同会话消息、发送参与者、文件所有者和图片用途一致。数据类别：DC-08；期限：RT-03；来源：D017 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| conversation_id | uuid | 否 | 无 | conversation_id；control_only；引入批次50 |
| message_id | uuid | 否 | 无 | message_id；control_only；引入批次50 |
| sender_participant_id | uuid | 否 | 无 | sender_participant_id；control_only；引入批次50 |
| owner_user_id | uuid | 否 | 无 | owner_user_id；control_only；引入批次50 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次50 |

主键：`message_id, file_id`。
- 外键：`(conversation_id, message_id, sender_participant_id) → messages(conversation_id, id, sender_participant_id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(conversation_id, sender_participant_id, owner_user_id) → conversation_participant_accounts(conversation_id, participant_id, user_id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(conversation_id, file_id, owner_user_id) → conversation_files(conversation_id, file_id, owner_user_id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`conversation_id, message_id, sender_participant_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`conversation_id, sender_participant_id, owner_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`conversation_id, file_id, owner_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-MESSAGE, TX-FILE。

## message_requests
阶段：M3社交与消息；用途：未接受请求无正文/图片预览，不自动成为开放会话。数据类别：DC-07 / DC-10；期限：RT-01 / RT-03；来源：D015 / D017 / D043 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次50 |
| requester_user_id | uuid | 否 | 无 | requester_user_id；control_only；引入批次50 |
| recipient_user_id | uuid | 否 | 无 | recipient_user_id；control_only；引入批次50 |
| state | text | 否 | pending；枚举=pending,accepted,rejected | state；control_only；引入批次50 |
| conversation_id | uuid | 是 | 无 | conversation_id；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次50 |

主键：`id`。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(requester_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(recipient_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(conversation_id) → conversations(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`required_when(state, conversation_id) {"when": "accepted"}`；批次50。
- CHECK设计：`positive(resource_version)`；批次50。
- CHECK设计：`enum(state) {"values": ["pending", "accepted", "rejected"]}`；批次50。
- 索引候选：`post_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`requester_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`recipient_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`conversation_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-CONTACT。
实施门禁：G-HISTORY request reopening/history/preview branches remain unapproved。

## messages
阶段：M3社交与消息；用途：持久事实先于stored ACK，同会话发送者和幂等唯一。数据类别：DC-07；期限：RT-03；来源：D017 / D043 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| conversation_id | uuid | 否 | 无 | conversation_id；control_only；引入批次50 |
| sender_participant_id | uuid | 否 | 无 | sender_participant_id；control_only；引入批次50 |
| sequence | bigint | 否 | 无 | sequence；control_only；引入批次50 |
| operation_key | text | 否 | 无 | operation_key；control_only；引入批次50 |
| request_fingerprint | bytea | 否 | 无 | request_fingerprint；control_only；引入批次50 |
| kind | text | 否 | 无；枚举=text,image | kind；control_only；引入批次50 |
| body | text | 是 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |
| body_purged_at | timestamptz | 是 | 无 | body_purged_at；control_only；引入批次50 |

主键：`id`。
- 唯一：`conversation_id, id`；NULLS DISTINCT。
- 唯一：`conversation_id, id, sender_participant_id`；NULLS DISTINCT。
- 唯一：`conversation_id, sequence`；NULLS DISTINCT。
- 唯一：`conversation_id, sender_participant_id, operation_key`；NULLS DISTINCT。
- 外键：`(conversation_id, sender_participant_id) → conversation_participants(conversation_id, id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(sequence)`；批次50。
- CHECK设计：`enum(kind) {"values": ["text", "image"]}`；批次50。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-MESSAGE, TX-DELETE。
实施门禁：Text/image body shape, attachment presence and retained tombstone distinguish transactionally; no read receipt。

## notifications
阶段：M3社交与消息；用途：站内通知保存事实，匿名安全模板，不存私信预览副本。数据类别：DC-15；期限：RT-05；来源：D044 / D082 / D083。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次50 |
| recipient_user_id | uuid | 否 | 无 | recipient_user_id；control_only；引入批次50 |
| outbox_event_id | uuid | 否 | 无 | outbox_event_id；control_only；引入批次50 |
| template_code | text | 否 | 无 | template_code；control_only；引入批次50 |
| target_kind | text | 否 | 无 | target_kind；control_only；引入批次50 |
| target_ref | uuid | 否 | 无 | target_ref；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |
| read_at | timestamptz | 是 | 无 | read_at；control_only；引入批次50 |

主键：`id`。
- 唯一：`recipient_user_id, outbox_event_id`；NULLS DISTINCT。
- 外键：`(recipient_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(outbox_event_id) → outbox_events(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`outbox_event_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-NOTIFY, TX-REGISTRY。
实施门禁：target registry/current authorization; read_at is notification read, not chat read receipt。

## post_interactions
阶段：M3社交与消息；用途：点赞/收藏分别存目标状态，不采用反转命令。数据类别：DC-10；期限：RT-01；来源：D015 / D017 / D043。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次50 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次50 |
| kind | text | 否 | 无；枚举=like,bookmark | kind；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |

主键：`post_id, user_id, kind`。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(kind) {"values": ["like", "bookmark"]}`；批次50。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-SOCIAL。

## user_blocks
阶段：M3社交与消息；用途：反滥用关系仅内部判定，不向对方公开跨匿名关联。数据类别：DC-10；期限：RT-01；来源：D015 / D017 / D043。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| blocker_user_id | uuid | 否 | 无 | blocker_user_id；control_only；引入批次50 |
| blocked_user_id | uuid | 否 | 无 | blocked_user_id；control_only；引入批次50 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次50 |

主键：`blocker_user_id, blocked_user_id`。
- 外键：`(blocker_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(blocked_user_id) → users(id)`；MATCH SIMPLE；引入批次50；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`blocked_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-CONTACT。

## activities
阶段：M4参与和评价；用途：活动总容量包含发起人；正式占额与待审分开。数据类别：DC-11；期限：RT-01；来源：D013 / D050 / D051 / D052。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次60 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次60 |
| subtype | text | 否 | activity；枚举=activity | subtype；control_only；引入批次60 |
| total_capacity | integer | 否 | 无 | total_capacity；control_only；引入批次60 |
| occupied_people | integer | 否 | 1 | occupied_people；control_only；引入批次60 |
| admission | text | 否 | 无；枚举=direct,review | admission；control_only；引入批次60 |
| state | text | 否 | open；枚举=open,closed | state；control_only；引入批次60 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次60 |

主键：`id`。
- 唯一：`post_id`；NULLS DISTINCT。
- 唯一：`id, post_id`；NULLS DISTINCT。
- 外键：`(post_id, subtype) → post_partner_details(post_id, subtype)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`positive(total_capacity, resource_version)`；批次60。
- CHECK设计：`range(occupied_people) {"minimum": 1}`；批次60。
- CHECK设计：`less_or_equal(occupied_people, total_capacity)`；批次60。
- CHECK设计：`enum(subtype) {"values": ["activity"]}`；批次60。
- CHECK设计：`enum(admission) {"values": ["direct", "review"]}`；批次60。
- CHECK设计：`enum(state) {"values": ["open", "closed"]}`；批次60。
- 索引候选：`post_id, subtype`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-ACTIVITY。
实施门禁：G-SCENE; capacity bounds above approved positive minimum remain parameter contract。

## activity_applications
阶段：M4参与和评价；用途：待审不占正式名额，审核通过才绑定正式参与事实。数据类别：DC-11；期限：RT-01；来源：D013 / D050 / D051 / D052。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次60 |
| activity_id | uuid | 否 | 无 | activity_id；control_only；引入批次60 |
| applicant_user_id | uuid | 否 | 无 | applicant_user_id；control_only；引入批次60 |
| state | text | 否 | pending；枚举=pending,confirmed,rejected,cancelled | state；control_only；引入批次60 |
| participant_id | uuid | 是 | 无 | participant_id；control_only；引入批次60 |
| requested_people | integer | 否 | 1 | requested_people；control_only；引入批次60 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次60 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次60 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次60 |

主键：`id`。
- 唯一：`activity_id, applicant_user_id`；partial条件 {"field": "state", "in": ["pending", "confirmed"]}；NULLS DISTINCT。
- 外键：`(activity_id) → activities(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(applicant_user_id) → users(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(activity_id, participant_id, applicant_user_id) → activity_participants(activity_id, id, user_id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`required_when(state, participant_id) {"when": "confirmed"}`；批次60。
- CHECK设计：`positive(requested_people, resource_version)`；批次60。
- CHECK设计：`null_when(state, participant_id) {"when": "pending"}`；批次60。
- CHECK设计：`enum(state) {"values": ["pending", "confirmed", "rejected", "cancelled"]}`；批次60。
- 索引候选：`activity_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`applicant_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`activity_id, participant_id, applicant_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-ACTIVITY。
实施门禁：No automatic reopen; pending participant_id must be NULL enforced transactionally。

## activity_organizers
阶段：M4参与和评价；用途：活动组织者是该帖作者，受保护关系不公开证明。数据类别：DC-11 / DC-09；期限：RT-01；来源：D011 / D013 / D017 / D050 / D051 / D052 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| activity_id | uuid | 否 | 无 | activity_id；control_only；引入批次60 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次60 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次60 |

主键：`activity_id`。
- 外键：`(activity_id, post_id) → activities(id, post_id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- 外键：`(post_id, user_id) → post_owners(post_id, user_id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`activity_id, post_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`post_id, user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-ACTIVITY。
实施门禁：Activity.post_id equality checked in TX-ACTIVITY; mapping not public DTO。

## activity_participants
阶段：M4参与和评价；用途：只保存正式占额；发起人一次占额，不重复报名。数据类别：DC-11；期限：RT-01；来源：D013 / D050 / D051 / D052。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次60 |
| activity_id | uuid | 否 | 无 | activity_id；control_only；引入批次60 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次60 |
| role | text | 否 | 无；枚举=organizer,applicant | role；control_only；引入批次60 |
| state | text | 否 | confirmed；枚举=confirmed,released | state；control_only；引入批次60 |
| seats | integer | 否 | 1 | seats；control_only；引入批次60 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次60 |
| released_at | timestamptz | 是 | 无 | released_at；control_only；引入批次60 |

主键：`id`。
- 唯一：`activity_id, id`；NULLS DISTINCT。
- 唯一：`activity_id, user_id`；partial条件 {"field": "state", "in": ["confirmed"]}；NULLS DISTINCT。
- 唯一：`activity_id, role`；partial条件 {"field": "role", "in": ["organizer"]}；NULLS DISTINCT。
- 唯一：`activity_id, id, user_id`；NULLS DISTINCT。
- 外键：`(activity_id) → activities(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(seats)`；批次60。
- CHECK设计：`enum(role) {"values": ["organizer", "applicant"]}`；批次60。
- CHECK设计：`enum(state) {"values": ["confirmed", "released"]}`；批次60。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-ACTIVITY。
实施门禁：Current API self-single-person; proxy/companion fields remain gated。

## completion_confirmations
阶段：M4参与和评价；用途：每方独立确认同一记录，普通帖子完成不代替。数据类别：DC-12；期限：RT-01；来源：D014 / D035 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| completion_id | uuid | 否 | 无 | completion_id；control_only；引入批次60 |
| party_ref | uuid | 否 | 无 | party_ref；control_only；引入批次60 |
| confirmed_at | timestamptz | 否 | server_now | confirmed_at；control_only；引入批次60 |

主键：`completion_id, party_ref`。
- 外键：`(completion_id, party_ref) → completion_parties(completion_id, party_ref)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
事务/权限：TX-COMPLETION。

## completion_parties
阶段：M4参与和评价；用途：同一记录两方角色和独立局部身份；注销可按政策解除账号映射。数据类别：DC-12 / DC-09；期限：RT-01；来源：D011 / D014 / D017 / D035 / D044 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| completion_id | uuid | 否 | 无 | completion_id；control_only；引入批次60 |
| party_ref | uuid | 否 | 无 | party_ref；control_only；引入批次60 |
| user_id | uuid | 是 | 无 | user_id；control_only；引入批次60 |
| role | text | 否 | 无；枚举=requester,responder | role；control_only；引入批次60 |
| link_state | text | 否 | linked；枚举=linked,unlinked | link_state；control_only；引入批次60 |

主键：`completion_id, party_ref`。
- 唯一：`completion_id, role`；NULLS DISTINCT。
- 唯一：`completion_id, user_id`；NULLS DISTINCT。
- 外键：`(completion_id) → completion_records(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`required_when(link_state, user_id) {"when": "linked"}`；批次60。
- CHECK设计：`null_when(link_state, user_id) {"when": "unlinked"}`；批次60。
- CHECK设计：`enum(role) {"values": ["requester", "responder"]}`；批次60。
- CHECK设计：`enum(link_state) {"values": ["linked", "unlinked"]}`；批次60。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-COMPLETION, TX-DELETE。
实施门禁：Exactly two distinct linked real parties checked at creation; nullable only for policy unlink, not new eligibility。

## completion_records
阶段：M4参与和评价；用途：同一合格互助/交易响应的真实完成记录。数据类别：DC-12；期限：RT-01；来源：D014 / D035 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次60 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次60 |
| response_id | uuid | 否 | 无 | response_id；control_only；引入批次60 |
| state | text | 否 | awaiting_confirmations；枚举=awaiting_confirmations,mutually_confirmed,restricted | state；control_only；引入批次60 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次60 |

主键：`id`。
- 唯一：`response_id`；NULLS DISTINCT。
- 外键：`(post_id, response_id) → responses(post_id, id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`enum(state) {"values": ["awaiting_confirmations", "mutually_confirmed", "restricted"]}`；批次60。
- 索引候选：`post_id, response_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-COMPLETION。
实施门禁：Eligibility from real parties/current scene, not ordinary post completed flag。

## lost_private_features
阶段：M4参与和评价；用途：失物核验特征单独私密，不把证件号或完整特征公开。数据类别：DC-05 / DC-13；期限：RT-01 / RT-04；来源：D006 / D011 / D017 / D024 / D028 / D044 / D046 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次60 |
| subtype | text | 否 | 无；枚举=lost,found | subtype；control_only；引入批次60 |
| features_ciphertext | bytea | 否 | 无 | features_ciphertext；control_only；引入批次60 |
| purge_due_at | timestamptz | 是 | 无 | purge_due_at；control_only；引入批次60 |

主键：`post_id`。
- 外键：`(post_id, subtype) → post_help_details(post_id, subtype)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..1'}。
- CHECK设计：`enum(subtype) {"values": ["lost", "found"]}`；批次60。
- 索引候选：`post_id, subtype`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`purge_due_at`；有限清理扫描候选；未测执行计划。
事务/权限：TX-LOST。
实施门禁：G-SCENE minimal claim workflow; existing API subset is not all P1 endpoints。

## responses
阶段：M4参与和评价；用途：简单响应意向/确认/取消，不是订单或双方完成事实。数据类别：DC-11；期限：RT-01；来源：D013 / D050 / D051 / D052。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次60 |
| post_id | uuid | 否 | 无 | post_id；control_only；引入批次60 |
| responder_user_id | uuid | 否 | 无 | responder_user_id；control_only；引入批次60 |
| state | text | 否 | pending；枚举=pending,confirmed,rejected,cancelled | state；control_only；引入批次60 |
| requested_people | integer | 否 | 1 | requested_people；control_only；引入批次60 |
| allocated_people | integer | 否 | 0 | allocated_people；control_only；引入批次60 |
| confirmed_at | timestamptz | 是 | 无 | confirmed_at；control_only；引入批次60 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次60 |
| updated_at | timestamptz | 否 | server_maintained | updated_at；control_only；引入批次60 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次60 |

主键：`id`。
- 唯一：`post_id, id`；NULLS DISTINCT。
- 唯一：`post_id, responder_user_id`；partial条件 {"field": "state", "in": ["pending", "confirmed"]}；NULLS DISTINCT。
- 外键：`(post_id) → posts(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(responder_user_id) → users(id)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(requested_people, resource_version)`；批次60。
- CHECK设计：`nonnegative(allocated_people)`；批次60。
- CHECK设计：`enum(state) {"values": ["pending", "confirmed", "rejected", "cancelled"]}`；批次60。
- 索引候选：`responder_user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-RESPONSE。
实施门禁：G-SCENE: API current self-single-person path; carpool approved multi-person intent retained but proxy details gated。

## reviews
阶段：M4参与和评价；用途：同记录真实双方每方一次有效评价；不添加信用分算法。数据类别：DC-12；期限：RT-01；来源：D014 / D035 / D044。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次60 |
| completion_id | uuid | 否 | 无 | completion_id；control_only；引入批次60 |
| reviewer_party_ref | uuid | 否 | 无 | reviewer_party_ref；control_only；引入批次60 |
| reviewee_party_ref | uuid | 否 | 无 | reviewee_party_ref；control_only；引入批次60 |
| stars | integer | 否 | 无 | stars；control_only；引入批次60 |
| text | text | 是 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次60 |
| validity | text | 否 | effective；枚举=effective,invalid | validity；control_only；引入批次60 |
| dispute_state | text | 否 | none；枚举=none,pending,resolved | dispute_state；control_only；引入批次60 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次60 |

主键：`id`。
- 唯一：`completion_id, reviewer_party_ref`；partial条件 {"field": "validity", "in": ["effective"]}；NULLS DISTINCT。
- 外键：`(completion_id, reviewer_party_ref) → completion_parties(completion_id, party_ref)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(completion_id, reviewee_party_ref) → completion_parties(completion_id, party_ref)`；MATCH SIMPLE；引入批次60；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`range(stars) {"minimum": 1, "maximum": 5}`；批次60。
- CHECK设计：`not_equal(reviewer_party_ref, reviewee_party_ref)`；批次60。
- CHECK设计：`enum(validity) {"values": ["effective", "invalid"]}`；批次60。
- CHECK设计：`enum(dispute_state) {"values": ["none", "pending", "resolved"]}`；批次60。
- 索引候选：`completion_id, reviewer_party_ref`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`completion_id, reviewee_party_ref`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-REVIEW。
实施门禁：G-REVIEW: dispute/re-review/public aggregation rules not automatically approved。

## appeals
阶段：M4反馈申诉；用途：本人处罚申诉与受派处理；不开放匿名身份/全私信。数据类别：DC-13；期限：RT-04；来源：D017 / D046 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次70 |
| penalty_id | uuid | 否 | 无 | penalty_id；control_only；引入批次70 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次70 |
| necessary_statement | text | 否 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次70 |
| state | text | 否 | submitted；枚举=submitted,assigned,closed | state；control_only；引入批次70 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次70 |

主键：`id`。
- 外键：`(penalty_id) → penalties(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(state) {"values": ["submitted", "assigned", "closed"]}`；批次70。
- 索引候选：`penalty_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-PENALTY。
实施门禁：Secure appeal path after revoked credentials still requires identity design。

## feedback
阶段：M4反馈申诉；用途：SC-05基础反馈提交、存储、查询与回复归属。数据类别：DC-14；期限：RT-04；来源：D058 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次70 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次70 |
| body | text | 否 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次70 |
| state | text | 否 | submitted；枚举=submitted,assigned,closed | state；control_only；引入批次70 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次70 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次70 |

主键：`id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(resource_version)`；批次70。
- CHECK设计：`enum(state) {"values": ["submitted", "assigned", "closed"]}`；批次70。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-FEEDBACK。

## feedback_attachments
阶段：M4反馈申诉；用途：截图等残余能力保留有类型化归属的候选，不默认开放。数据类别：DC-14；期限：RT-04；来源：D058 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| feedback_id | uuid | 否 | 无 | feedback_id；control_only；引入批次70 |
| file_id | uuid | 否 | 无 | file_id；control_only；引入批次70 |

主键：`feedback_id, file_id`。
- 外键：`(feedback_id) → feedback(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(file_id) → files(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`file_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
事务/权限：TX-FEEDBACK, TX-FILE。
实施门禁：Feedback attachment requiredness/count/privacy not yet approved; exclude from first migration。

## feedback_replies
阶段：M4反馈申诉；用途：回复同时绑定任务和反馈，禁止跨任务借权。数据类别：DC-14；期限：RT-04；来源：D058 / D081 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次70 |
| feedback_id | uuid | 否 | 无 | feedback_id；control_only；引入批次70 |
| task_id | uuid | 否 | 无 | task_id；control_only；引入批次70 |
| author_admin_id | uuid | 否 | 无 | author_admin_id；control_only；引入批次70 |
| body | text | 否 | 无 | 按用途受控正文，不进入普通日志/审计副本；protected_content；引入批次70 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次70 |

主键：`id`。
- 外键：`(task_id, feedback_id) → feedback_tasks(id, feedback_id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(author_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 索引候选：`task_id, feedback_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`author_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-FEEDBACK, TX-OUTBOX。

## feedback_tasks
阶段：M4反馈申诉；用途：后台反馈受理任务绑定同一反馈。数据类别：DC-14 / DC-17；期限：RT-04 / RT-06；来源：D058 / D081 / D084 / D085。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次70 |
| feedback_id | uuid | 否 | 无 | feedback_id；control_only；引入批次70 |
| assigned_admin_id | uuid | 是 | 无 | assigned_admin_id；control_only；引入批次70 |
| state | text | 否 | unassigned；枚举=unassigned,assigned,closed,revoked | state；control_only；引入批次70 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次70 |

主键：`id`。
- 唯一：`id, feedback_id`；NULLS DISTINCT。
- 外键：`(feedback_id) → feedback(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(assigned_admin_id) → admin_accounts(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`enum(state) {"values": ["unassigned", "assigned", "closed", "revoked"]}`；批次70。
- 索引候选：`feedback_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`assigned_admin_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
事务/权限：TX-FEEDBACK, TX-AUTH。

## penalties
阶段：M4反馈申诉；用途：处罚类别/范围独立于冻结，保留本人说明和申诉。数据类别：DC-13；期限：RT-04；来源：D017 / D046 / D084。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次70 |
| user_id | uuid | 否 | 无 | user_id；control_only；引入批次70 |
| report_task_id | uuid | 是 | 无 | report_task_id；control_only；引入批次70 |
| restriction_code | text | 否 | 无 | restriction_code；control_only；引入批次70 |
| scope_code | text | 否 | 无 | scope_code；control_only；引入批次70 |
| reason_code | text | 否 | 无 | reason_code；control_only；引入批次70 |
| starts_at | timestamptz | 否 | 无 | starts_at；control_only；引入批次70 |
| expires_at | timestamptz | 是 | 无 | expires_at；control_only；引入批次70 |
| state | text | 否 | active；枚举=active,expired,revoked | state；control_only；引入批次70 |
| resource_version | integer | 否 | 1 | 服务端乐观并发版本，客户端不能覆写；control_only；引入批次70 |

主键：`id`。
- 外键：`(user_id) → users(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(report_task_id) → report_tasks(id)`；MATCH SIMPLE；引入批次70；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`positive(resource_version)`；批次70。
- CHECK设计：`enum(state) {"values": ["active", "expired", "revoked"]}`；批次70。
- 索引候选：`user_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`report_task_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
事务/权限：TX-PENALTY。
实施门禁：G-ADMIN; unfreeze/revocation not self-approved, exact penalty policy not invented。

## backup_copies
阶段：M5备份恢复元数据；用途：记录原始生成时间和副本谱系，复制不延长期限。数据类别：DC-21；期限：RT-10；来源：D065 / D073 / D080 / D082。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次80 |
| parent_copy_id | uuid | 是 | 无 | parent_copy_id；control_only；引入批次80 |
| original_created_at | timestamptz | 否 | 无 | original_created_at；control_only；引入批次80 |
| copied_at | timestamptz | 否 | 无 | copied_at；control_only；引入批次80 |
| expires_at | timestamptz | 否 | 无 | expires_at；control_only；引入批次80 |
| deletion_watermark | bigint | 否 | 无 | deletion_watermark；control_only；引入批次80 |
| state | text | 否 | isolated；枚举=isolated,verified,expired,purged,unknown | state；control_only；引入批次80 |
| environment_code | text | 否 | 无 | environment_code；control_only；引入批次80 |

主键：`id`。
- 外键：`(parent_copy_id) → backup_copies(id)`；MATCH SIMPLE；引入批次80；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`time_after(expires_at, original_created_at)`；批次80。
- CHECK设计：`nonnegative(deletion_watermark)`；批次80。
- CHECK设计：`enum(state) {"values": ["isolated", "verified", "expired", "purged", "unknown"]}`；批次80。
- 索引候选：`parent_copy_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`state, expires_at`；待办/过期扫描候选；未测执行计划。
事务/权限：TX-RESTORE。
实施门禁：M0-09/14 and M5 real backup/restore evidence required。

## restore_runs
阶段：M5备份恢复元数据；用途：隔离恢复与切流前水位/回执，不将旧session恢复有效。数据类别：DC-21 / DC-22；期限：RT-10 / RT-11；来源：D044 / D065 / D073 / D080 / D082。

| 字段 | 类型 | 可空 | 默认/枚举 | 用途/可见性/门禁 |
|---|---|---|---|---|
| id | uuid | 否 | 无 | id；control_only；引入批次80 |
| backup_copy_id | uuid | 否 | 无 | backup_copy_id；control_only；引入批次80 |
| target_deletion_watermark | bigint | 否 | 无 | target_deletion_watermark；control_only；引入批次80 |
| applied_deletion_watermark | bigint | 否 | 0 | applied_deletion_watermark；control_only；引入批次80 |
| state | text | 否 | isolated；枚举=isolated,replaying,verified,cutover_approved,failed | state；control_only；引入批次80 |
| approved_by | uuid | 是 | 无 | approved_by；control_only；引入批次80 |
| created_at | timestamptz | 否 | server_now | created_at；control_only；引入批次80 |

主键：`id`。
- 外键：`(backup_copy_id) → backup_copies(id)`；MATCH SIMPLE；引入批次80；NO ACTION；基数{'child_to_parent': '1', 'parent_to_child': '0..many'}。
- 外键：`(approved_by) → admin_accounts(id)`；MATCH SIMPLE；引入批次80；NO ACTION；基数{'child_to_parent': '0..1', 'parent_to_child': '0..many'}。
- CHECK设计：`nonnegative(target_deletion_watermark, applied_deletion_watermark)`；批次80。
- CHECK设计：`enum(state) {"values": ["isolated", "replaying", "verified", "cutover_approved", "failed"]}`；批次80。
- 索引候选：`backup_copy_id`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`approved_by`；FK相关查找/清理/连接候选；依真实执行计划决定；未测执行计划。
- 索引候选：`created_at, id`；稳定时间分页候选；未测执行计划。
事务/权限：TX-RESTORE。
实施门禁：No production access or destructive migration authorization。
