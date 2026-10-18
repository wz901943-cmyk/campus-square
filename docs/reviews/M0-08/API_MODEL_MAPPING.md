# M0-08｜51项现有操作到模型映射

每项继续继承M0-05权限、M0-06请求/响应白名单及状态/幂等合同；本表只表明持久结构依赖，不声称接口已实现。公告/申诉/私密失物核验等其他既有P1模型保留，不因为未在51项子集中就取消；其后续接口需对应阶段另行闭合。

| API | 方法/路径 | 主要表 | 原门禁 |
|---|---|---|---|
| API-001 | GET /api/v1/me | users, profiles, privacy_settings | 仍需当前权限/状态 |
| API-002 | GET /api/v1/me/sessions | sessions | 仍需当前权限/状态 |
| API-003 | DELETE /api/v1/me/sessions/{session_ref} | sessions | 仍需当前权限/状态 |
| API-004 | POST /api/v1/verification-requests | verification_requests, verification_evidence, identity_review_tasks, identity_review_events | G-DATA, G-IDENTITY |
| API-005 | GET /api/v1/verification-requests/{request_ref} | verification_requests, verification_evidence, identity_review_tasks, identity_review_events | 仍需当前权限/状态 |
| API-006 | POST /api/v1/me/alumni-conversions | verification_requests, verification_evidence, identity_review_tasks, identity_review_events | G-DATA |
| API-007 | GET /api/v1/me/privacy-settings | privacy_settings | 仍需当前权限/状态 |
| API-008 | PATCH /api/v1/me/privacy-settings | privacy_settings | 仍需当前权限/状态 |
| API-009 | POST /api/v1/me/deletion-requests | deletion_requests, deletion_events, deletion_stream_state, cleanup_receipts, policy_versions | G-DATA, G-IDENTITY |
| API-010 | GET /api/v1/categories | categories | 仍需当前权限/状态 |
| API-011 | GET /api/v1/posts | posts, post_owners, post_images, post_locations, moderation_tasks, outbox_events, post_errand_details, post_secondhand_details, post_carpool_details, post_group_purchase_details, post_partner_details, post_help_details | 仍需当前权限/状态 |
| API-012 | POST /api/v1/posts | posts, post_owners, post_images, post_locations, moderation_tasks, outbox_events, post_errand_details, post_secondhand_details, post_carpool_details, post_group_purchase_details, post_partner_details, post_help_details | G-FORM, G-FILE |
| API-013 | GET /api/v1/posts/{post_ref} | posts, post_owners, post_images, post_locations, moderation_tasks, outbox_events, post_errand_details, post_secondhand_details, post_carpool_details, post_group_purchase_details, post_partner_details, post_help_details | 仍需当前权限/状态 |
| API-014 | PATCH /api/v1/posts/{post_ref} | posts, post_owners, post_images, post_locations, moderation_tasks, outbox_events, post_errand_details, post_secondhand_details, post_carpool_details, post_group_purchase_details, post_partner_details, post_help_details | G-FORM, G-FILE |
| API-015 | DELETE /api/v1/posts/{post_ref} | posts, post_owners, post_images, post_locations, moderation_tasks, outbox_events, post_errand_details, post_secondhand_details, post_carpool_details, post_group_purchase_details, post_partner_details, post_help_details | G-DATA |
| API-016 | POST /api/v1/posts/{post_ref}/completion | posts, post_owners, post_images, post_locations, moderation_tasks, outbox_events, post_errand_details, post_secondhand_details, post_carpool_details, post_group_purchase_details, post_partner_details, post_help_details | 仍需当前权限/状态 |
| API-017 | GET /api/v1/posts/{post_ref}/comments | comments, comment_owners, moderation_tasks | 仍需当前权限/状态 |
| API-018 | POST /api/v1/posts/{post_ref}/comments | comments, comment_owners, moderation_tasks | 仍需当前权限/状态 |
| API-019 | DELETE /api/v1/comments/{comment_ref} | comments, comment_owners, moderation_tasks | G-DATA |
| API-020 | PUT /api/v1/comments/{comment_ref}/like | comment_likes | 仍需当前权限/状态 |
| API-021 | PUT /api/v1/posts/{post_ref}/like | post_interactions | 仍需当前权限/状态 |
| API-022 | PUT /api/v1/posts/{post_ref}/bookmark | post_interactions | 仍需当前权限/状态 |
| API-023 | GET /api/v1/profiles/{profile_ref} | profiles | 仍需当前权限/状态 |
| API-024 | PUT /api/v1/profiles/{profile_ref}/follow | follows | 仍需当前权限/状态 |
| API-025 | POST /api/v1/posts/{post_ref}/contact-requests | message_requests, conversations, conversation_participants, conversation_participant_accounts, user_blocks | 仍需当前权限/状态 |
| API-026 | POST /api/v1/message-requests/{request_ref}/decisions | message_requests, conversations, conversation_participants, conversation_participant_accounts, user_blocks | 仍需当前权限/状态 |
| API-027 | GET /api/v1/conversations | conversations, conversation_participants, conversation_participant_accounts | 仍需当前权限/状态 |
| API-028 | GET /api/v1/conversations/{conversation_ref}/messages | messages, message_attachments, conversation_files, outbox_events | G-HISTORY |
| API-029 | POST /api/v1/conversations/{conversation_ref}/messages | messages, message_attachments, conversation_files, outbox_events | G-FILE |
| API-030 | PUT /api/v1/conversations/{conversation_ref}/contact-block | user_blocks, conversations | G-HISTORY |
| API-031 | GET /api/v1/notifications | notifications | 仍需当前权限/状态 |
| API-032 | POST /api/v1/posts/{post_ref}/responses | responses | G-SCENE |
| API-033 | POST /api/v1/responses/{response_ref}/decisions | responses | G-SCENE |
| API-034 | POST /api/v1/responses/{response_ref}/cancellations | responses | G-SCENE |
| API-035 | POST /api/v1/completion-records/{completion_ref}/confirmations | completion_records, completion_parties, completion_confirmations | 仍需当前权限/状态 |
| API-036 | POST /api/v1/completion-records/{completion_ref}/reviews | completion_records, completion_parties, completion_confirmations, reviews | G-REVIEW |
| API-037 | GET /api/v1/completion-records/{completion_ref}/reviews | completion_records, completion_parties, completion_confirmations, reviews | G-REVIEW |
| API-038 | GET /api/v1/activities/{activity_ref} | activities, activity_organizers, activity_applications, activity_participants | 仍需当前权限/状态 |
| API-039 | POST /api/v1/activities/{activity_ref}/applications | activities, activity_organizers, activity_applications, activity_participants | G-SCENE |
| API-040 | POST /api/v1/activity-applications/{application_ref}/decisions | activities, activity_organizers, activity_applications, activity_participants | G-SCENE |
| API-041 | POST /api/v1/activity-applications/{application_ref}/withdrawals | activities, activity_organizers, activity_applications, activity_participants | G-SCENE |
| API-042 | GET /api/v1/activities/{activity_ref}/applications | activities, activity_organizers, activity_applications, activity_participants | 仍需当前权限/状态 |
| API-043 | POST /api/v1/reports | reports, report_evidence, report_tasks | 仍需当前权限/状态 |
| API-044 | POST /api/v1/feedback | feedback, feedback_tasks, feedback_replies | 仍需当前权限/状态 |
| API-045 | GET /api/v1/feedback/{feedback_ref} | feedback, feedback_tasks, feedback_replies | 仍需当前权限/状态 |
| API-046 | GET /api/v1/admin/identity-tasks/{task_ref} | identity_review_tasks, identity_review_events, verification_requests | G-ADMIN, G-DATA |
| API-047 | POST /api/v1/admin/identity-tasks/{task_ref}/decisions | identity_review_tasks, identity_review_events, verification_requests | G-ADMIN, G-DATA |
| API-048 | POST /api/v1/admin/moderation-tasks/{task_ref}/decisions | moderation_tasks, moderation_events | G-ADMIN |
| API-049 | POST /api/v1/admin/feedback-tasks/{task_ref}/replies | feedback_tasks, feedback_replies | G-ADMIN |
| API-050 | POST /api/v1/uploads/metadata | file_uploads, files, file_processing_events, post_upload_contexts, conversation_upload_contexts | G-FILE, G-DATA |
| API-051 | GET /api/v1/files/{file_ref}/access | files, file_artifacts, sessions, conversation_participant_accounts, identity_review_tasks | G-FILE |
