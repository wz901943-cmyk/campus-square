# M0-08｜数据域与实体关系总览

共80个分期实体、558列、131条外键、161条结构化行检查；首批候选27实体。完整实体数不是首版已实现功能数，后续实体不在M0全部迁移。

以下示意关键关系；全部外键、基数、空值与约束见字段字典及机器目录。真实账号映射始终受保护，图上的关系不代表公开查询权限。

```mermaid
erDiagram
  users |o--o{ sessions : user_subject
  admin_accounts |o--o{ sessions : admin_subject_XOR
  users ||--o{ file_uploads : owns
  file_uploads ||--o| files : typed_owner_purpose
  files ||--o{ verification_evidence : private_evidence
  verification_requests ||--o{ verification_evidence : same_owner
  posts ||--o| post_owners : protected_mapping
  posts ||--o{ comments : same_post_parent
  conversations ||--o{ conversation_participants : scoped_identity
  conversation_participants ||--o{ messages : same_conversation_sender
  messages ||--o{ message_attachments : typed_member_file
  responses ||--o| completion_records : qualified_record
  completion_records ||--|{ completion_parties : two_real_parties
  completion_parties ||--o| completion_confirmations : independent_fact
  completion_records ||--o{ reviews : effective_party_review
  activities ||--|{ activity_participants : official_seats
  activities ||--o{ activity_applications : pending_zero_seats
  feedback ||--o{ feedback_tasks : assigned_case
  feedback_tasks ||--o{ feedback_replies : same_feedback
```

## 分期实体清单

| 批次 | 实体 |
|---|---|
| 10 M1基础控制面 | admin_accounts, deletion_stream_state, outbox_events, policy_versions, users, admin_role_grants, audit_events, data_rights_requests, deletion_requests, idempotency_operations, identity_bindings, privacy_settings, purpose_authorizations, retention_holds, security_events, sessions, deletion_events, cleanup_receipts |
| 20 M1私有文件 | file_uploads, files, file_artifacts, file_processing_events, profiles |
| 30 M1认证申请 | verification_requests, identity_review_tasks, verification_evidence, identity_review_events |
| 40 M2内容及必要治理 | announcements, categories, locations, posts, moderation_tasks, post_carpool_details, post_errand_details, post_group_purchase_details, post_help_details, post_locations, post_owners, post_partner_details, post_secondhand_details, post_upload_contexts, reports, moderation_events, post_images, report_evidence, report_tasks |
| 50 M3社交与消息 | comments, conversations, device_push_bindings, follows, notifications, post_interactions, user_blocks, comment_likes, comment_owners, conversation_participants, conversation_upload_contexts, message_requests, conversation_participant_accounts, messages, conversation_files, message_attachments |
| 60 M4参与和评价 | activities, lost_private_features, responses, activity_organizers, activity_participants, completion_records, activity_applications, completion_parties, completion_confirmations, reviews |
| 70 M4反馈申诉 | feedback, penalties, appeals, feedback_attachments, feedback_tasks, feedback_replies |
| 80 M5备份恢复元数据 | backup_copies, restore_runs |

这里区分消息请求/开放会话、普通帖完成/双方完成、审核/业务状态、正式占额/意向人数、公开投影/真实映射。公开表也不能全量序列化；私密字段分域与最小DB角色/服务边界须M0-09/11实施。
