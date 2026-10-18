# M0-08｜首批、后续迁移与兼容恢复边界

**本轮只做迁移排序设计，没有生成/执行Alembic修订、DDL或数据库。** 空库结构可独立建立的结论来自27个首批实体无前向缺失依赖的静态计划；真实空库升级、FK拒绝、中断恢复及约束语法留M0-14独立验证。

## 首批与分期

### 批次10｜M1基础控制面
创建顺序：`admin_accounts → deletion_stream_state → outbox_events → policy_versions → users → admin_role_grants → audit_events → data_rights_requests → deletion_requests → idempotency_operations → identity_bindings → privacy_settings → purpose_authorizations → retention_holds → security_events → sessions → deletion_events → cleanup_receipts`。
本批状态：design_plan_only / not_executed。

### 批次20｜M1私有文件
创建顺序：`file_uploads → files → file_artifacts → file_processing_events → profiles`。
本批状态：design_plan_only / not_executed。

### 批次30｜M1认证申请
创建顺序：`verification_requests → identity_review_tasks → verification_evidence → identity_review_events`。
本批状态：design_plan_only / not_executed。

### 批次40｜M2内容及必要治理
创建顺序：`announcements → categories → locations → posts → moderation_tasks → post_carpool_details → post_errand_details → post_group_purchase_details → post_help_details → post_locations → post_owners → post_partner_details → post_secondhand_details → post_upload_contexts → reports → moderation_events → post_images → report_evidence → report_tasks`。
本批状态：design_plan_only / not_executed。

### 批次50｜M3社交与消息
创建顺序：`comments → conversations → device_push_bindings → follows → notifications → post_interactions → user_blocks → comment_likes → comment_owners → conversation_participants → conversation_upload_contexts → message_requests → conversation_participant_accounts → messages → conversation_files → message_attachments`。
- 现有表增列：moderation_tasks(comment_id, message_id)。
- 现有表增列：reports(comment_id, conversation_id, message_id)。
- 目标表/列已存在后添加FK：moderation_tasks → comments。
- 目标表/列已存在后添加FK：moderation_tasks → messages。
- 目标表/列已存在后添加FK：reports → comments。
- 目标表/列已存在后添加FK：reports → messages。
本批状态：design_plan_only / not_executed。

### 批次60｜M4参与和评价
创建顺序：`activities → lost_private_features → responses → activity_organizers → activity_participants → completion_records → activity_applications → completion_parties → completion_confirmations → reviews`。
本批状态：design_plan_only / not_executed。

### 批次70｜M4反馈申诉
创建顺序：`feedback → penalties → appeals → feedback_attachments → feedback_tasks → feedback_replies`。
本批状态：design_plan_only / not_executed。

### 批次80｜M5备份恢复元数据
创建顺序：`backup_copies → restore_runs`。
本批状态：design_plan_only / not_executed。

## 防前向依赖与扩展

首批10/20/30共27实体，先users/admin/policy/撤权审计和删除控制面，再私有file_uploads/files及处理元数据，最后认证请求/证据/审核任务。files不要求尚未存在的verification_request；new_post/self_verification是本人暂存范围，不创建草稿。M1上传只准self_verification，M2放开new_post/post并有类型化post上下文，M3再加conversation上下文。

M2已有post举报/任务与内容审核；M3先建comments/conversations/messages，再给既有reports/moderation_tasks增目标列、真实FK与扩展CHECK，替换此前仅post/file的限制。必须先安装新安全约束并完成验证，才允许新目标，不出现“先放开枚举，外键以后补”的窗口。反馈附件候选与推送绑定等即使有逻辑形状也受各自实施gate，不自动加入当前业务能力。

## 兼容、清理和恢复

先扩展、验证、切换、收缩，破坏性字段/枚举变更另审；旧消费者仍按M0-06闭合DTO投影，不直接接收新增DB列。价格展示text与候选规范金额分开，金额单位/范围与价格筛选不得从text排序或擅自定稿，G-FORM保留。每次修订关联需求/版本与实际验证，应用启动不静默迁移。

默认NO ACTION，真实清理按RT策略先撤权、写删除账本、清理有权删除的依赖行/正文/对象副本。不能仅为满足FK无限保留账号或证明；需要保留的多方事实须有独立有效用途，局部party引用与真实user映射分离，按政策解除映射且不赋予新资格。受控删除、保全与约束调整的实际过程由M1/M5验证，不将全表CASCADE或破坏性downgrade当恢复。

备份和恢复遵守M0-07：有限原始谱系、独立可信删除水位、隔离重放、切流前追齐撤权；缺账本/未知副本停止。27个首批静态依赖通过不等于全部80个实体已迁移、运行或全量migration-ready。M0-09/11/12和具体隔离库授权齐备后才进入M0-14。
