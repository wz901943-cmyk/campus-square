# M0-06｜状态、审核版本与事务合同

状态是独立维度：账号/会话授权、帖子business、内容moderation与content_version、消息请求/会话、响应申请、活动报名、双方完成事实、文件scan状态不能混为一个status。具体枚举命名属于工程设计；没有运行数据库或迁移。

| ID/域 | 原状态 → 事件 → 结果 | 必须前置 | 不变量 |
|---|---|---|---|
| ST-01 / post.business | active → owner_complete → completed | 本人且版本一致；不生成双方评价资格；PM-05 | ordinary_completion_only |
| ST-02 / post.business | active → expiry_due → expired | 服务端时钟/已定过期条件；有限幂等重试；PM-05 | no_reopen |
| ST-03 / post.business | active|completed|expired → delete → deleted | 有权本人/任务，版本一致；引用同步受限；PM-05 | no_reopen |
| ST-04 / post.content | current → authorized_edit → next_version | 可编辑字段/分类合同齐备；content_version递增并进入pending审核；PM-05 | business_state_unchanged |
| ST-05 / post.moderation | pending → approve_matching_version → approved | 受派审核/已认证适配器；版本+指纹匹配；PM-30 | cannot_change_business_state |
| ST-06 / post.moderation | pending → reject_matching_version → rejected | 同上；必要理由仅本人/任务可见；PM-30 | cannot_change_business_state |
| ST-07 / post.moderation | any → stale_version_or_fingerprint → unchanged | 旧回调/旧任务即使approve也不得覆盖；PM-30 | reject_stale_result |
| ST-08 / message.request | pending → recipient_accept → accepted | 接收方当前身份/联系限制与版本核对；PM-14 | sender_cannot_accept |
| ST-09 / message.request | pending → recipient_reject → rejected | 接收方有权；拒绝后不自动重开；PM-14 | no_automatic_reopen |
| ST-10 / conversation | open → send → open | 当前成员且允许联系、文件合格；先持久化；PM-15 | stored_not_read |
| ST-11 / conversation | open → block_or_revoke → blocked_or_revoked | 每次发送/补拉/订阅/文件重新鉴权；旧历史另受合同；PM-18 | no_permission_from_old_socket |
| ST-12 / response | pending → owner_confirm → confirmed | 本人申请有效；本帖作者；容量适用时原子整笔核对；PM-20 | not_mutual_completion |
| ST-13 / response | pending → owner_reject → rejected | 对象/版本/状态一致；PM-20 | no_capacity_allocation |
| ST-14 / response | pending|confirmed → applicant_cancel → cancelled | 本人；具体场景可取消；成功后才释放已有占额；PM-20 | release_exactly_once |
| ST-15 / activity.application | absent → apply_direct → confirmed | 本人资格、活动open、原子容量校验；发起人已计入；PM-22 | allocate_once |
| ST-16 / activity.application | absent → apply_review → pending | 本人资格且活动open；不预占正式名额；PM-22 | pending_zero_allocation |
| ST-17 / activity.application | pending → organizer_accept → confirmed | 组织者权限、当前资格、版本及容量在同一事务核对；PM-22 | allocate_once |
| ST-18 / activity.application | pending → organizer_reject → rejected | 对应组织者且版本一致；PM-22 | pending_zero_allocation |
| ST-19 / activity.application | pending|confirmed → authorized_withdraw → cancelled | 本人且退出分支合同允许；版本一致；PM-22 | release_exactly_once |
| ST-20 / completion.fact | one_or_zero_confirmations → real_party_confirm → one_or_two_confirmations | 同记录真实参与一方；每方独立事实唯一；PM-24 | two_distinct_parties_required |
| ST-21 / review | absent → eligible_party_review → one_effective_review | 真实双方完成同记录，每方一次，1至5星；PM-24 | no_anonymous_real_identity_projection |
| ST-22 / upload | quarantined → verified_scan_and_privacy_processing → approved_or_rejected | 真实格式/恶意检测/审核/EXIF处理/资源用途齐备；服务不可用不放行；PM-27 | metadata_never_implies_safe |
| ST-23 / authorization | valid → freeze_delete_or_revoke → invalid | 账号/会话/任务当前状态改变；HTTP/WS/文件同约束；PM-36 | deny_existing_credentials |

## 审核与事件

编辑必须比较当前resource_version；内容改动递增content_version，旧reviewed_version不能批准新版本。审核任务/适配器结果绑定resource_ref、content_version和内容指纹，重复事件按event_ref/源事实去重。回调来源认证、供应商SDK、签名密钥和传输入口尚待M0-09；内部ModerationEvent不作为已开放公网回调API。

落库前重新核对任务/对象/版本/指纹与当前权限；旧版本、内容不匹配或已撤销任务不能覆盖。审核只改对应内容审核事实，不能把completed/expired/deleted改回active。检测不可用、文件未安全处理时维持不可公开/不可送达的明确状态，不静默放行。

需要投递的事件和业务事实必须在同一可恢复的一致性边界形成（如事务内outbox设计），成功提交后才ACK。消费按event_ref与业务唯一键去重，有限重试/失败记录不制造第二条通知或越过权限；重试次数、延迟和保留数值仍待原参数/运行方案定稿。本轮没有实现worker或外部回调。

## 报名与容量

沿用UIC-P03：total_capacity包含发起人；occupied_people使用相同单位，创建时包含发起人占额，不再为其重复报名计数。审核pending不占正式名额；直接加入或审核通过才占。资格、活动open、当前报名状态、版本、剩余容量和唯一参与事实须在同一原子决定中核对。不能先检查名额再无保护写入，不能用前端计数或缓存作为唯一事实。

本批本人单人报名路径占用一个正式人数；既定拼车多人规则保留，同行资格/代理合同未具备前不开放对应请求字段。整笔人数不足一律拒绝，不部分确认；普通搭子/拼单人数是意向目标，不复用活动硬名额。本人取消/退出必须在相应场景允许时执行，只有服务端取消成功才释放曾经确认的人数，重复取消不重复释放，pending取消不减正式名额。

例：total=3、occupied=2，两笔单人确认并发时最多一笔加入，另一笔容量冲突；pending十笔也不预占十个名额；确认后取消两次只减一次。这是合同算例和书面推演，不是数据库并发测试。唯一约束、锁/事务隔离方案及真实故障/恢复验证由M0-08/14及业务阶段落实。

## 完成与评价

普通帖完成、发布者确认响应、真实双方分别确认完成是不同事实。互评仅限同一合格互助/交易记录的真实双方、分别确认同一完成事实后，每方最多一条有效评价；同行者/非参与者不自动取得资格。完成次数按真实完成记录而非双方评价条数计算。

SC-01/06的1至5星、4/5星好评、有效评价条数分母和零样本规则不变。争议未决不能自行判无效；撤销/无效工作流及匿名聚合差分保护仍有G-REVIEW/G-DATA。当前不冻结公开平均分、信用分、排行榜、统计精度或匿名阈值，不把受限投影伪造成0或“暂无评价”。
