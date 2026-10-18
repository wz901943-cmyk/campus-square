# M0-10｜六层计划用例目录

共241条设计记录，业务执行全部not_run。每条完整[机器用例](evidence/test_case_catalog.json)含来源、任务、fixture、环境、步骤、预期、门禁和未来证据路径；不是已存在的测试函数、真实结果或独立QA集。原51API、40权限、23状态及80分期表分别对应计划；表级记录包含多个有序断言，不按断言数灌大用例数。

| 层 | 计划数 | 边界 |
|---|---|---|
| unit | 72 | 纯逻辑/策略/状态单元 |
| interface | 54 | 真实REST/WS与受控适配接口 |
| database | 86 | 真实隔离数据库约束/事务 |
| component | 9 | Flutter widget/Vue组件 |
| end_to_end | 10 | 用户-客户端-后端-后台完整路径 |
| regression | 10 | 绑定来源/版本/缺陷的回归组合 |

| ID/标题 | 层/任务 | 关键门禁 |
|---|---|---|
| UT-AUTH 身份与游客范围分别判定 | unit / M1-SESSION,M1-VERIFY | G-IDENTITY,G09-12 |
| UT-FORM 七分类十一变体与批准字段边界 | unit / M2-FEED,M2-POST | G-FORM |
| UT-ANON 公开投影不可关联真实匿名作者 | unit / M2-POST,M3-CHAT,M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-COMMENT 楼中楼、排序与删除不越界 | unit / M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-IDEMP 同一业务键重试与异payload冲突 | unit / M2-POST,M3-RELIABLE,M4-EVENT | 运行环境/代码尚未具备 |
| UT-COMPLETION 普通完成与真实双方完成分离 | unit / M2-RESPONSE,M4-COMPLETION | 运行环境/代码尚未具备 |
| UT-REVIEW 最小星级与有效分母及受限投影 | unit / M4-REVIEW | G-REVIEW |
| UT-CAPACITY 意向人数与正式占额分开 | unit / M2-RESPONSE,M4-EVENT | G-SCENE |
| UT-LIFECYCLE 批准RT触发与备份原始年龄 | unit / M1-DATA-BASE,M5-DATA | G-DATA,G09-20 |
| IF-API-001 本人身份投影合同与当前会话检查 | interface / M1-PRIVACY | 运行环境/代码尚未具备 |
| IF-API-002 本人会话列表合同与当前会话检查 | interface / M1-SESSION | 运行环境/代码尚未具备 |
| IF-API-003 撤销本人设备会话合同与当前会话检查 | interface / M1-SESSION | 运行环境/代码尚未具备 |
| IF-API-004 首次学生/校友认证申请合同与当前会话检查 | interface / M1-VERIFY | G-DATA,G-IDENTITY |
| IF-API-005 本人认证状态合同与当前会话检查 | interface / M1-VERIFY | 运行环境/代码尚未具备 |
| IF-API-006 学生申请转校友合同与当前会话检查 | interface / M1-VERIFY | G-DATA |
| IF-API-007 本人已定隐私字段合同与当前会话检查 | interface / M1-PRIVACY | 运行环境/代码尚未具备 |
| IF-API-008 修改已定隐私字段合同与当前会话检查 | interface / M1-PRIVACY | 运行环境/代码尚未具备 |
| IF-API-009 本人注销请求合同与当前会话检查 | interface / M1-DATA-BASE | G-DATA,G-IDENTITY |
| IF-API-010 七类枚举合同与当前会话检查 | interface / M2-FEED | 运行环境/代码尚未具备 |
| IF-API-011 帖子列表与组合搜索合同与当前会话检查 | interface / M2-FEED | 运行环境/代码尚未具备 |
| IF-API-012 七类发布输入合同合同与当前会话检查 | interface / M2-POST | G-FILE,G-FORM |
| IF-API-013 帖子详情合同与当前会话检查 | interface / M2-FEED | 运行环境/代码尚未具备 |
| IF-API-014 本人内容新版本编辑合同与当前会话检查 | interface / M2-POST | G-FILE,G-FORM |
| IF-API-015 本人帖子删除合同与当前会话检查 | interface / M2-POST | G-DATA |
| IF-API-016 普通帖子完成合同与当前会话检查 | interface / M2-POST | 运行环境/代码尚未具备 |
| IF-API-017 同帖评论稳定分页合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-018 文本评论与同帖回复合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-019 本人评论删除合同与当前会话检查 | interface / M3-SOCIAL | G-DATA |
| IF-API-020 评论点赞状态合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-021 帖子点赞状态合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-022 本人收藏状态合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-023 公开资料最小投影合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-024 关注真实公开资料合同与当前会话检查 | interface / M3-SOCIAL | 运行环境/代码尚未具备 |
| IF-API-025 帖子上下文联系请求合同与当前会话检查 | interface / M3-CHAT | 运行环境/代码尚未具备 |
| IF-API-026 接收方接受或拒绝请求合同与当前会话检查 | interface / M3-CHAT | 运行环境/代码尚未具备 |
| IF-API-027 本人获准会话列表合同与当前会话检查 | interface / M3-CHAT | 运行环境/代码尚未具备 |
| IF-API-028 本会话授权增量补拉合同与当前会话检查 | interface / M3-RELIABLE,M3-FILES | G-HISTORY |
| IF-API-029 可靠文本/图片发送合同与当前会话检查 | interface / M3-RELIABLE,M3-FILES | G-FILE |
| IF-API-030 会话上下文联系限制合同与当前会话检查 | interface / M3-CHAT | G-HISTORY |
| IF-API-031 本人通知最小投影合同与当前会话检查 | interface / M3-NOTIFY | 运行环境/代码尚未具备 |
| IF-API-032 本人单人意向合同与当前会话检查 | interface / M2-RESPONSE | G-SCENE |
| IF-API-033 本帖作者确认或拒绝意向合同与当前会话检查 | interface / M2-RESPONSE | G-SCENE |
| IF-API-034 申请人撤回/取消合同与当前会话检查 | interface / M2-RESPONSE | G-SCENE |
| IF-API-035 真实参与者单方确认完成合同与当前会话检查 | interface / M4-COMPLETION | 运行环境/代码尚未具备 |
| IF-API-036 合格双方最小评价合同与当前会话检查 | interface / M4-REVIEW | G-REVIEW |
| IF-API-037 获准参与者评价记录合同与当前会话检查 | interface / M4-REVIEW | G-REVIEW |
| IF-API-038 基础活动公开信息合同与当前会话检查 | interface / M4-EVENT | 运行环境/代码尚未具备 |
| IF-API-039 本人活动报名合同与当前会话检查 | interface / M4-EVENT | G-SCENE |
| IF-API-040 组织者审核报名合同与当前会话检查 | interface / M4-EVENT | G-SCENE |
| IF-API-041 本人退出活动合同与当前会话检查 | interface / M4-EVENT | G-SCENE |
| IF-API-042 本人或组织者必要名单合同与当前会话检查 | interface / M4-EVENT | 运行环境/代码尚未具备 |
| IF-API-043 内容/消息必要举报合同与当前会话检查 | interface / M2-REPORT,M3-REPORT | 运行环境/代码尚未具备 |
| IF-API-044 本人基础反馈提交合同与当前会话检查 | interface / M4-FEEDBACK | 运行环境/代码尚未具备 |
| IF-API-045 本人反馈状态及回复合同与当前会话检查 | interface / M4-FEEDBACK | 运行环境/代码尚未具备 |
| IF-API-046 受派身份审核最小材料引用合同与当前会话检查 | interface / M1-ADMIN,M1-VERIFY | G-ADMIN,G-DATA |
| IF-API-047 受派认证/转换审核合同与当前会话检查 | interface / M1-ADMIN,M1-VERIFY | G-ADMIN,G-DATA |
| IF-API-048 受派内容版本审核合同与当前会话检查 | interface / M2-MOD | G-ADMIN |
| IF-API-049 受派敏感反馈回复合同与当前会话检查 | interface / M4-FEEDBACK | G-ADMIN |
| IF-API-050 授权用途上传元数据合同与当前会话检查 | interface / M1-FILE-BASE,M3-FILES | G-DATA,G-FILE |
| IF-API-051 当前授权文件引用核验合同与当前会话检查 | interface / M1-FILE-BASE,M3-FILES | G-FILE |
| UT-PM-01 浏览：可见帖子/搜索/详情 | unit / M1-SESSION | 运行环境/代码尚未具备 |
| UT-PM-02 浏览：无会话访问的内容 | unit / M1-SESSION | 运行环境/代码尚未具备 |
| UT-PM-03 提交/查看：本人在校生/首次校友认证申请 | unit / M1-VERIFY | 运行环境/代码尚未具备 |
| UT-PM-04 互动写入：帖子/评论/私信/点赞收藏关注/报名/基础反馈 | unit / M1-SESSION | 运行环境/代码尚未具备 |
| UT-PM-05 创建/编辑/删除/标记普通帖完成：本人帖子 | unit / M2-POST | 运行环境/代码尚未具备 |
| UT-PM-06 修改/删除：他人帖子或评论 | unit / M2-POST,M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-PM-07 发起/响应：七类校园场景 | unit / M1-VERIFY | 运行环境/代码尚未具备 |
| UT-PM-08 申请身份转换：本人学生转校友 | unit / M1-VERIFY | 运行环境/代码尚未具备 |
| UT-PM-09 评论/回复/点赞/取消：可访问帖内评论 | unit / M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-PM-10 删除：本人评论 | unit / M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-PM-11 查看/修改：本人资料/隐私设置 | unit / M1-PRIVACY | 运行环境/代码尚未具备 |
| UT-PM-12 查看：他人主页/关注列表/点赞记录 | unit / M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-PM-13 关注/点赞/收藏：允许互动的资源/真实公开账号 | unit / M3-SOCIAL | 运行环境/代码尚未具备 |
| UT-PM-14 发起/接受/拒绝：陌生人消息请求 | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-PM-15 发送：已获准会话文本/图片 | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-PM-16 读取/补拉/订阅：本人获准会话及附件 | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-PM-17 读取/补拉/订阅：他人会话/附件 | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-PM-18 继续发送：被拉黑或不允许联系的上下文 | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-PM-19 联系发布者/作者回复：匿名帖子上下文 | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-PM-20 提交/确认/取消：本人意向与作者管理的响应 | unit / M2-RESPONSE | 运行环境/代码尚未具备 |
| UT-PM-21 代申请：拼车同行者 | unit / M2-RESPONSE | 运行环境/代码尚未具备 |
| UT-PM-22 直接报名/审核通过/退出：具体活动 | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-PM-23 读取：活动报名/响应名单 | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-PM-24 双方确认/评价：合格互助交易完成记录 | unit / M4-REVIEW | 运行环境/代码尚未具备 |
| UT-PM-25 展示：评价记录/好评率/完成次数/评价入口 | unit / M4-REVIEW | 运行环境/代码尚未具备 |
| UT-PM-26 读取/分享：卡片/码/海报/通知/深链 | unit / M2-SHARE,M3-NOTIFY | 运行环境/代码尚未具备 |
| UT-PM-27 上传/下载：帖子图片 | unit / M1-FILE-BASE | 运行环境/代码尚未具备 |
| UT-PM-28 上传/查看：认证证明 | unit / M1-FILE-BASE,M1-VERIFY | 运行环境/代码尚未具备 |
| UT-PM-29 处理：本人被分配的认证/转换任务 | unit / M1-ADMIN | 运行环境/代码尚未具备 |
| UT-PM-30 审核/删除：受派帖子/评论/举报对象 | unit / M2-MOD,M3-REPORT | 运行环境/代码尚未具备 |
| UT-PM-31 查看：认证材料/私信全文/匿名映射 | unit / M1-ADMIN | 运行环境/代码尚未具备 |
| UT-PM-32 申请/执行：个案匿名身份追溯或私信扩展调阅 | unit / M1-ADMIN | 运行环境/代码尚未具备 |
| UT-PM-33 提交/查看/回复：基础反馈 | unit / M4-FEEDBACK | 运行环境/代码尚未具备 |
| UT-PM-34 处理/申诉：分级处罚记录 | unit / M4-GOV | 运行环境/代码尚未具备 |
| UT-PM-35 分配角色/敏感权限/解除冻结：角色/账号权限状态 | unit / M1-ADMIN | 运行环境/代码尚未具备 |
| UT-PM-36 业务读取/写入/续期/WS发送：冻结/注销/撤销或过期凭据 | unit / M1-SESSION | 运行环境/代码尚未具备 |
| UT-PM-37 会话管理/退出/撤回授权：本人会话与授权记录 | unit / M1-SESSION | 运行环境/代码尚未具备 |
| UT-PM-38 请求注销：本人账号及内容选择 | unit / M1-DATA-BASE | 运行环境/代码尚未具备 |
| UT-PM-39 读取/导出：审计/日志/统计 | unit / M1-ADMIN,M5-QUALITY | 运行环境/代码尚未具备 |
| UT-PM-40 组织管理/@/增强聊天/图片评论：后续P2能力 | unit / M5-QUALITY | 运行环境/代码尚未具备 |
| UT-ST-01 post.business owner_complete | unit / M2-POST | 运行环境/代码尚未具备 |
| UT-ST-02 post.business expiry_due | unit / M2-POST | 运行环境/代码尚未具备 |
| UT-ST-03 post.business delete | unit / M2-POST | 运行环境/代码尚未具备 |
| UT-ST-04 post.content authorized_edit | unit / M2-POST | 运行环境/代码尚未具备 |
| UT-ST-05 post.moderation approve_matching_version | unit / M2-MOD | 运行环境/代码尚未具备 |
| UT-ST-06 post.moderation reject_matching_version | unit / M2-MOD | 运行环境/代码尚未具备 |
| UT-ST-07 post.moderation stale_version_or_fingerprint | unit / M2-MOD | 运行环境/代码尚未具备 |
| UT-ST-08 message.request recipient_accept | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-ST-09 message.request recipient_reject | unit / M3-CHAT | 运行环境/代码尚未具备 |
| UT-ST-10 conversation send | unit / M3-RELIABLE | 运行环境/代码尚未具备 |
| UT-ST-11 conversation block_or_revoke | unit / M3-RELIABLE | 运行环境/代码尚未具备 |
| UT-ST-12 response owner_confirm | unit / M2-RESPONSE | 运行环境/代码尚未具备 |
| UT-ST-13 response owner_reject | unit / M2-RESPONSE | 运行环境/代码尚未具备 |
| UT-ST-14 response applicant_cancel | unit / M2-RESPONSE | 运行环境/代码尚未具备 |
| UT-ST-15 activity.application apply_direct | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-ST-16 activity.application apply_review | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-ST-17 activity.application organizer_accept | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-ST-18 activity.application organizer_reject | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-ST-19 activity.application authorized_withdraw | unit / M4-EVENT | 运行环境/代码尚未具备 |
| UT-ST-20 completion.fact real_party_confirm | unit / M4-COMPLETION | 运行环境/代码尚未具备 |
| UT-ST-21 review eligible_party_review | unit / M4-REVIEW | 运行环境/代码尚未具备 |
| UT-ST-22 upload verified_scan_and_privacy_processing | unit / M1-FILE-BASE | 运行环境/代码尚未具备 |
| UT-ST-23 authorization freeze_delete_or_revoke | unit / M1-SESSION | 运行环境/代码尚未具备 |
| DB-TABLE-users 分期结构约束：users | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-admin_accounts 分期结构约束：admin_accounts | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-policy_versions 分期结构约束：policy_versions | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-identity_bindings 分期结构约束：identity_bindings | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-sessions 分期结构约束：sessions | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-privacy_settings 分期结构约束：privacy_settings | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-purpose_authorizations 分期结构约束：purpose_authorizations | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-data_rights_requests 分期结构约束：data_rights_requests | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-deletion_requests 分期结构约束：deletion_requests | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-retention_holds 分期结构约束：retention_holds | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-deletion_events 分期结构约束：deletion_events | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-cleanup_receipts 分期结构约束：cleanup_receipts | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-admin_role_grants 分期结构约束：admin_role_grants | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-audit_events 分期结构约束：audit_events | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-security_events 分期结构约束：security_events | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-idempotency_operations 分期结构约束：idempotency_operations | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-outbox_events 分期结构约束：outbox_events | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-file_uploads 分期结构约束：file_uploads | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-files 分期结构约束：files | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-file_artifacts 分期结构约束：file_artifacts | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-file_processing_events 分期结构约束：file_processing_events | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-profiles 分期结构约束：profiles | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-verification_requests 分期结构约束：verification_requests | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-verification_evidence 分期结构约束：verification_evidence | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-identity_review_tasks 分期结构约束：identity_review_tasks | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-identity_review_events 分期结构约束：identity_review_events | database / M0-14 | G09-01,G09-03 |
| DB-TABLE-categories 分期结构约束：categories | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-locations 分期结构约束：locations | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-posts 分期结构约束：posts | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_owners 分期结构约束：post_owners | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_locations 分期结构约束：post_locations | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_errand_details 分期结构约束：post_errand_details | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_secondhand_details 分期结构约束：post_secondhand_details | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_carpool_details 分期结构约束：post_carpool_details | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_group_purchase_details 分期结构约束：post_group_purchase_details | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_partner_details 分期结构约束：post_partner_details | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_help_details 分期结构约束：post_help_details | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_upload_contexts 分期结构约束：post_upload_contexts | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-post_images 分期结构约束：post_images | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-moderation_tasks 分期结构约束：moderation_tasks | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-moderation_events 分期结构约束：moderation_events | database / M2-FEED | G09-01,G09-03 |
| DB-TABLE-reports 分期结构约束：reports | database / M2-REPORT | G09-01,G09-03 |
| DB-TABLE-report_evidence 分期结构约束：report_evidence | database / M2-REPORT | G09-01,G09-03 |
| DB-TABLE-announcements 分期结构约束：announcements | database / M2-ANNOUNCE-BASE | G09-01,G09-03 |
| DB-TABLE-comments 分期结构约束：comments | database / M3-SOCIAL | G09-01,G09-03 |
| DB-TABLE-comment_owners 分期结构约束：comment_owners | database / M3-SOCIAL | G09-01,G09-03 |
| DB-TABLE-comment_likes 分期结构约束：comment_likes | database / M3-SOCIAL | G09-01,G09-03 |
| DB-TABLE-post_interactions 分期结构约束：post_interactions | database / M3-SOCIAL | G09-01,G09-03 |
| DB-TABLE-follows 分期结构约束：follows | database / M3-SOCIAL | G09-01,G09-03 |
| DB-TABLE-conversations 分期结构约束：conversations | database / M3-CHAT | G09-01,G09-03 |
| DB-TABLE-conversation_participants 分期结构约束：conversation_participants | database / M3-CHAT | G09-01,G09-03 |
| DB-TABLE-conversation_participant_accounts 分期结构约束：conversation_participant_accounts | database / M3-CHAT | G09-01,G09-03 |
| DB-TABLE-message_requests 分期结构约束：message_requests | database / M3-CHAT | G09-01,G09-03 |
| DB-TABLE-user_blocks 分期结构约束：user_blocks | database / M3-CHAT | G09-01,G09-03 |
| DB-TABLE-messages 分期结构约束：messages | database / M3-CHAT | G09-01,G09-03 |
| DB-TABLE-conversation_upload_contexts 分期结构约束：conversation_upload_contexts | database / M3-FILES | G09-01,G09-03 |
| DB-TABLE-conversation_files 分期结构约束：conversation_files | database / M3-FILES | G09-01,G09-03 |
| DB-TABLE-message_attachments 分期结构约束：message_attachments | database / M3-FILES | G09-01,G09-03 |
| DB-TABLE-notifications 分期结构约束：notifications | database / M3-NOTIFY | G09-01,G09-03 |
| DB-TABLE-device_push_bindings 分期结构约束：device_push_bindings | database / M3-NOTIFY | G09-01,G09-03 |
| DB-TABLE-responses 分期结构约束：responses | database / M2-RESPONSE | G09-01,G09-03 |
| DB-TABLE-completion_records 分期结构约束：completion_records | database / M4-REVIEW | G09-01,G09-03 |
| DB-TABLE-completion_parties 分期结构约束：completion_parties | database / M4-REVIEW | G09-01,G09-03 |
| DB-TABLE-completion_confirmations 分期结构约束：completion_confirmations | database / M4-REVIEW | G09-01,G09-03 |
| DB-TABLE-reviews 分期结构约束：reviews | database / M4-REVIEW | G09-01,G09-03 |
| DB-TABLE-activities 分期结构约束：activities | database / M4-EVENT | G09-01,G09-03 |
| DB-TABLE-activity_organizers 分期结构约束：activity_organizers | database / M4-EVENT | G09-01,G09-03 |
| DB-TABLE-activity_participants 分期结构约束：activity_participants | database / M4-EVENT | G09-01,G09-03 |
| DB-TABLE-activity_applications 分期结构约束：activity_applications | database / M4-EVENT | G09-01,G09-03 |
| DB-TABLE-lost_private_features 分期结构约束：lost_private_features | database / M4-LOST | G09-01,G09-03 |
| DB-TABLE-report_tasks 分期结构约束：report_tasks | database / M2-REPORT | G09-01,G09-03 |
| DB-TABLE-penalties 分期结构约束：penalties | database / M4-GOV | G09-01,G09-03 |
| DB-TABLE-appeals 分期结构约束：appeals | database / M4-GOV | G09-01,G09-03 |
| DB-TABLE-feedback 分期结构约束：feedback | database / M4-FEEDBACK | G09-01,G09-03 |
| DB-TABLE-feedback_tasks 分期结构约束：feedback_tasks | database / M4-FEEDBACK | G09-01,G09-03 |
| DB-TABLE-feedback_replies 分期结构约束：feedback_replies | database / M4-FEEDBACK | G09-01,G09-03 |
| DB-TABLE-feedback_attachments 分期结构约束：feedback_attachments | database / M4-FEEDBACK | G09-01,G09-03 |
| DB-TABLE-backup_copies 分期结构约束：backup_copies | database / M5-DATA | G09-01,G09-03 |
| DB-TABLE-restore_runs 分期结构约束：restore_runs | database / M5-DATA | G09-01,G09-03 |
| DB-TABLE-deletion_stream_state 分期结构约束：deletion_stream_state | database / M0-14 | G09-01,G09-03 |
| DB-LAST-SEAT 两条真实事务争抢最后正式名额 | database / M4-EVENT | G-SCENE |
| DB-CANCEL 取消/确认竞态及只释放一次 | database / M4-EVENT,M2-RESPONSE | G-SCENE |
| DB-MSG-COMMIT 消息提交/ACK丢失与outbox恢复 | database / M3-RELIABLE | G-FILE,G-HISTORY |
| DB-STALE-REVIEW 旧审核与并发编辑/到期不复活 | database / M2-MOD,M2-POST | G09-07 |
| DB-REVIEW-UNIQUE 双方独立确认与每方有效评价唯一 | database / M4-COMPLETION,M4-REVIEW | G-REVIEW |
| DB-RESTORE 隔离恢复/删除水位与切流前竞态 | database / M5-DATA | G-DATA,G09-11 |
| UI-NAV 五栏/七分类/首页公告与类别卡片 | component / M2-FEED,M3-SOCIAL,M2-ANNOUNCE-BASE | G-FORM |
| UI-FORMS 十一变体与首次引导/失败反馈 | component / M2-FEED,M2-POST,M1-VERIFY | G-FILE,G-FORM |
| UI-ANON 匿名卡片/评论/通知/会话不串真实身份 | component / M2-POST,M3-SOCIAL,M3-CHAT,M3-NOTIFY | 运行环境/代码尚未具备 |
| UI-COMMENT 楼中楼/点赞/排序/删除举报状态 | component / M3-SOCIAL,M3-REPORT | 运行环境/代码尚未具备 |
| UI-MESSAGE-IMAGE 私信图片/未存储与补拉反馈 | component / M3-FILES,M3-RELIABLE | G-FILE,G-HISTORY |
| UI-PROFILE-REVIEW 我的/公开主页与评价入口一致 | component / M3-SOCIAL,M4-REVIEW | G-REVIEW |
| UI-FEEDBACK 私密反馈与受派后台回复 | component / M4-FEEDBACK | 运行环境/代码尚未具备 |
| UI-ACCESSIBILITY 视觉规范/主题/字体/减少动效/语义焦点 | component / M2-FEED,M3-SOCIAL | 运行环境/代码尚未具备 |
| E2E-IDENTITY 学生/新校友/转校友与撤销完整闭环 | end_to_end / M1-VERIFY,M1-ADMIN,M1-PRIVACY | G-DATA,G-IDENTITY,G09-05,G09-06,G09-12,G09-20 |
| E2E-PUBLISH 七类文字图片匿名发布与复核 | end_to_end / M2-POST,M2-MOD,M2-REPORT | G-FILE,G-FORM,G09-06,G09-07 |
| E2E-SHARE 卡片/码/海报三个独立产物及可见性 | end_to_end / M2-SHARE,M3-SOCIAL | G09-13 |
| E2E-CHAT 请求到同帖匿名会话与可靠图片消息 | end_to_end / M3-CHAT,M3-FILES,M3-RELIABLE,M3-REPORT | G-FILE,G-HISTORY |
| E2E-SOCIAL 评论/点赞收藏关注与隐私闭环 | end_to_end / M3-SOCIAL,M3-REPORT | 运行环境/代码尚未具备 |
| E2E-REVIEW 双方完成到最小评价/真实次数 | end_to_end / M4-COMPLETION,M4-REVIEW | G-REVIEW |
| E2E-EVENT-LOST 活动与寻物招领两类场景闭环 | end_to_end / M4-EVENT,M4-LOST | G-SCENE |
| E2E-GOV-FEEDBACK 公告/举报处罚申诉及私密反馈 | end_to_end / M4-GOV,M4-FEEDBACK | G-ADMIN,G09-20 |
| E2E-REAL-PROVIDER 真实提供方/推送与拒绝授权分开取证 | end_to_end / M1-SESSION,M3-NOTIFY,M6-PILOT | G09-12,G09-14,G09-15,G09-17,G09-20 |
| REG-SCOPE 冻结范围与P2/禁止功能回归 | regression / M5-QUALITY | 运行环境/代码尚未具备 |
| REG-TRACE 需求任务用例证据与版本回读 | regression / M0-12,M0-13,M5-QUALITY | 运行环境/代码尚未具备 |
| REG-ENV-SECRET 环境/密钥/日志与匿名边界 | regression / M0-12,M5-QUALITY | G09-01,G09-08,G09-10,G09-20 |
| REG-MALWARE 真实安全扫描与故障拒绝 | regression / M1-FILE-BASE,M5-QUALITY | G-FILE,G09-05,G09-06 |
| REG-RESTORE 跨域注销恢复不复活与批准RT | regression / M5-DATA,M5-QUALITY | G-DATA,G09-11 |
| REG-DEVICE-PERF 真实Android/iOS设备性能与兼容 | regression / M5-QUALITY | G09-16 |
| REG-QUEUE-RISK 限流/重复内容/任务失败和正常使用 | regression / M2-MOD,M3-RELIABLE,M5-QUALITY | G09-04 |
| REG-RELEASE 缺实际证据/批准时阻断发布 | regression / M0-15,M5-RELEASE,M6-PILOT | G09-02,G09-09,G09-14,G09-17,G09-19,G09-20 |
| REG-PILOT-FEEDBACK M6真实自愿试用与反馈跟进 | regression / M6-PILOT,M6-FEEDBACK-OPS | G09-14,G09-17,G09-20 |
| IF-SEARCH-FULL D025全部筛选/排序合同闭合后组合查询 | interface / M2-FEED | G10-SEARCH |
| IF-ANNOUNCE 公告最小读写合同待闭合 | interface / M2-ANNOUNCE-BASE | G10-ANNOUNCE |
| IF-GOV 处罚/申诉/必要配置合同待闭合 | interface / M4-GOV | G-ADMIN,G10-GOV |
| UI-SHARE 三个分享产物的隐私/错误/下载表现 | component / M2-SHARE,M3-SOCIAL | G09-13 |
| E2E-ANNOUNCE M2公告最小后台到首页闭环 | end_to_end / M2-ANNOUNCE-BASE,M2-FEED | G-ADMIN,G10-ANNOUNCE |
| REG-EXPANDED-SCOPE 已批准评价/评论/图片/分享/反馈组合回归 | regression / M5-QUALITY | G-FILE,G-HISTORY,G-REVIEW,G09-13 |

正向用例的前置必须先真实满足；缺门禁时保持not_run并在current_readiness记录原因，不把设计时未执行写成blocked执行结果。未登录游客按PM-02待批默认拒绝受保护资源；有效会话但未认证浏览与写权限分别判断。真实登录端点/敏感调阅端点不存在时不预造URL。

18原关键用例及原步骤/预期保留在[旧用例对应](evidence/legacy_case_mapping.json)，本轮不改其旧结果；M1私有文件、Flutter平台方向和D044保留分支限制作为当前补充。
