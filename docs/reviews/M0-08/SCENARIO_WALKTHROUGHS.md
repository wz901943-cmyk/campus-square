# M0-08｜45条书面模型场景

以下为来源约束下的书面推演，不能当真实API、数据库、并发、扫描/恢复或权限测试。隔离目录/关系/容量代数检查另由model_probe实际运行，数量和结果以验证记录为准。

## MC-01｜会话主体与当前状态
涉及：sessions, users, admin_accounts。
前置：学生/后台主体都空或都填，或账号已冻结。
预期：XOR/真实FK拒绝结构错误；当前账号/epoch/到期/撤销再由TX-AUTH核验，旧凭据不能续权。

## MC-02｜幂等主体伪造
涉及：idempotency_operations。
前置：subject_ref与真实user/admin FK不一致，或同键异请求。
预期：行约束拒绝伪主体；同主体/操作/上下文键唯一，既有指纹不同由服务拒绝，不插第二条事实。

## MC-03｜只有上传元数据
涉及：file_uploads, files。
前置：客户端声明大小/MIME，但尚未接收真实字节。
预期：quarantined允许真实size/hash未知；ready必须有实际接收和检测信息且安全合同满足，不能用声明替代实际。

## MC-04｜M1文件前置
涉及：files, verification_requests, verification_evidence。
前置：空结构准备认证申请，但文件表/私有安全读未具备。
预期：静态排序先文件再申请，self_verification不要求未来request_id；真实服务/政策条件未具备仍不收真实证明。

## MC-05｜跨本人/跨用途证明
涉及：verification_requests, verification_evidence, files。
前置：申请本人A引用B文件或public_image。
预期：请求-owner和文件-owner-purpose复合FK限制，服务还查当前安全状态；不能从公开图直接变私密认证证据。

## MC-06｜身份审核借任务
涉及：identity_review_tasks, identity_review_events。
前置：非受派管理员、过期任务、缺MFA/再次验证或旧申请版本。
预期：真实授权/任务/版本齐备才落审核事件和身份变更；结构存在不授予全库浏览权限。

## MC-07｜匿名作者评论
涉及：posts, post_owners, comment_owners。
前置：真实作者在自己匿名帖回复，或普通人伪装匿名作者。
预期：服务按同帖受保护owner推导投影；普通评论者不能自行选择匿名作者身份，不公开真实user/profile。

## MC-08｜跨帖父评论与根评论
涉及：comments。
前置：parent存在于别帖，或根评论parent为空。
预期：同帖复合FK拒绝跨帖；根NULL是有意MATCH SIMPLE，post_id仍非空，不能借NULL逃逸。

## MC-09｜楼中楼环与删除
涉及：comments, comment_owners。
前置：自己引用自己/祖先循环，或删除父评论。
预期：行检查防直接自引用，祖先环由事务检查；父删除按占位/权限处理，不级联删除他人的回复。

## MC-10｜旧审核回调
涉及：posts, moderation_tasks, moderation_events。
前置：编辑后收到旧content_version/fingerprint的approve。
预期：拒绝旧结果，不批准新内容；审核不把completed/expired/deleted改回active。

## MC-11｜到期不等于删除
涉及：posts, deletion_events。
前置：帖子到期/完成退出信息流，但仍有获准详情用途。
预期：按business_state排除活跃流；不擅自硬删除历史，真正删除/清理按M0-07和抑制事件。

## MC-12｜分类字段串类
涉及：posts, post_errand_details, post_partner_details。
前置：errand帖子试图绑定partner类型details。
预期：post_id/category_code复合FK及常量类别约束拒绝；字段必填仍受场景合同，不用NULL列批准缺项发布。

## MC-13｜标题话题与匿名选择
涉及：posts。
前置：六类空标题、校园生活可选标题、非生活topic或缺匿名选择。
预期：沿UIC约束；topic仅原五项空选/单选，is_anonymous无默认，body仍须有效。

## MC-14｜价格展示与筛选
涉及：post_secondhand_details。
前置：price_text字符串和候选规范金额/币种尚未定稿。
预期：不以字符串排序假冒价格筛选，不自填币种/数值范围；相关G-FORM门禁保留，不取消D025既有筛选。

## MC-15｜头像使用认证文件
涉及：profiles, files。
前置：同一本人尝试将verification原件作为公开头像。
预期：文件ID存在和同本人不代表用途获准；TX-FILE拒绝跨用途推广，头像分支前置未齐备不开放。

## MC-16｜局部身份跨域复用
涉及：conversation_participants, conversation_participant_accounts。
前置：把同一display_ref或真实user哈希用到不同会话。
预期：随机局部引用不复用；protected映射与公开参与者分离，不在DTO/错误/通知/游标里连回真实账号。

## MC-17｜请求未接受
涉及：message_requests, conversations。
前置：sender自行接受或pending请求带首条正文/图片。
预期：接收方当前授权才接受；pending无正文/图片和开放会话资格；预览/重开/历史仍受G-HISTORY。

## MC-18｜跨会话发送者
涉及：messages, conversation_participants。
前置：sender_participant属于另一conversation。
预期：两列非空复合FK拒绝；当前成员/账号/拉黑仍需每次发送、补拉、订阅时鉴权。

## MC-19｜跨会话附件
涉及：message_attachments, conversation_files, conversation_upload_contexts。
前置：消息/文件上传范围/文件主人分别有效但组合跨会话。
预期：消息+sender、member+owner、upload+conversation及文件-owner-purpose组合关系共同约束；同哈希不取得跨用户访问权。

## MC-20｜ACK丢失跨HTTP/WS重试
涉及：messages, outbox_events。
前置：同sender/conversation/operation_key重复，或同键不同payload。
预期：持久事实唯一并返回原受控结果；不同payload拒绝；commit后才stored ACK，序号分配和outbox一并处理。

## MC-21｜stored不是已读
涉及：messages, notifications。
前置：把消息持久化或通知read_at解释为聊天已读。
预期：messages不建read_at/read_receipts；notifications.read_at仅站内通知状态，不新增已读回执P2。

## MC-22｜旧下载能力
涉及：files, sessions, conversation_participant_accounts。
前置：持旧链接/旧epoch或非成员请求私信图片。
预期：文件ref/签名不是权限；当前会话/对象/成员/epoch/状态在线复核，不能恢复注销前能力。

## MC-23｜十个待审报名
涉及：activity_applications, activity_participants, activities。
前置：多笔pending申请同时存在。
预期：不建正式占额参与事实，不预扣计数；confirmed才要求同一申请人的participant，未批不视为已加入。

## MC-24｜最后一个名额
涉及：activities, activity_participants。
前置：total=3/occupied=2，两人各申请一个。
预期：在同一activity原子边界最多确认一人，另一笔冲突；模型代数非真实数据库并发测试。

## MC-25｜发起人重复报名
涉及：activity_organizers, activity_participants。
前置：创建活动已包含发起人，发起人再走报名。
预期：发起人只一个正式事实与一个占额，当前参与者唯一，TX-ACTIVITY拒绝重复路径。

## MC-26｜报名冒用成员
涉及：activity_applications, activity_participants。
前置：A申请填入同活动B的participant_id。
预期：activity/participant/applicant复合FK拒绝；组织者也必须属于同activity的post作者。

## MC-27｜取消重试释放
涉及：activity_applications, activity_participants, activities。
前置：确认后连续两次取消，或pending取消。
预期：仅首次成功解除正式事实才减相应占额，重复无额外释放，pending从未占额不减正式人数。

## MC-28｜意向人数与硬容量
涉及：responses, post_group_purchase_details, post_partner_details。
前置：普通搭子/拼单目标人数套用活动名额计数。
预期：目标与正式占额不同单位；不混算人数/商品份数，不自加活动硬约束到普通场景。

## MC-29｜拼车整笔人数
涉及：responses, post_carpool_details。
前置：含发起人的总容量下申请多名同行者。
预期：UIC整笔不足拒绝/确认才占额规则保留；当前API本人单人路径，代理与同行资格字段未齐备不开放。

## MC-30｜普通完成不授评价
涉及：responses, completion_records。
前置：只把post设completed或response设confirmed。
预期：不能生成双方互评资格；completion必须同帖合格响应和真实双方事实。

## MC-31｜一方确认完成
涉及：completion_parties, completion_confirmations, reviews。
前置：只有一条确认，或同人伪装两方。
预期：每方独立同记录确认；创建必须两名不同真实方，唯一键辅助防同人/重复，资格事务未满足不允许评价。

## MC-32｜互评对错与星级
涉及：reviews, completion_parties。
前置：自评、跨记录party、重复有效评价或0/6星。
预期：同记录复合FK、双方不同、有效唯一和1至5检查共同约束；不新增信用分/排行榜。

## MC-33｜争议与分母
涉及：reviews。
前置：dispute pending但尚无正式invalid判定。
预期：validity仍effective，不擅自扣有效分母；好评4/5、有效条数口径和零样本规则沿SC-01/06。

## MC-34｜匿名聚合未就绪
涉及：reviews, completion_records, post_owners。
前置：用精确公开增量/时间反推匿名作者。
预期：G-REVIEW受限投影；不泄露差分，也不把非零伪装0或暂无评价，具体策略另审。

## MC-35｜举报范围与任务
涉及：reports, report_evidence, report_tasks。
前置：普通用户报别人的无权私信，或处理员扩读全历史。
预期：创建先校验目标资格，后续只当前受派必要片段；未知/超范围资源与敏感扩展审批缺失均拒绝。

## MC-36｜反馈回复串任务
涉及：feedback, feedback_tasks, feedback_replies。
前置：有任务A却回复反馈B。
预期：task/feedback复合FK拒绝串案，当前受派权限重核；敏感反馈不公开，不生成建议投票。

## MC-37｜公告归属
涉及：announcements, admin_accounts。
前置：普通运营或未知主体试图发布校园官方公告。
预期：必须实际获批公告能力/必要审核和当前版本，保持独立运营；公告不引入组织管理/校方授权。

## MC-38｜绑定与清理竞态
涉及：file_uploads, files, post_images, verification_evidence。
前置：文件清理已进入deletion_pending又尝试绑定。
预期：资源版本/状态原子比较，开始清理后新绑定拒绝；只重试未完成副本，不仅凭FK存在继续使用。

## MC-39｜为FK无限留个人信息
涉及：users, completion_parties, deletion_events。
前置：注销时为保留业务关系无限留账号/正文。
预期：默认NO ACTION需受控计划清可删依赖/解除映射或有据保全；unlinked不授新资格，不能拿约束当永久存储理由。

## MC-40｜自增跳号与删除水位
涉及：deletion_stream_state, deletion_events。
前置：原生sequence分配后回滚或ON CONFLICT跳号。
预期：不把分配号当已提交连续账本；用事务内水位/源事实建立可信覆盖，再以完整账本核验恢复。

## MC-41｜恢复切流前新删除
涉及：backup_copies, restore_runs, deletion_events。
前置：隔离重放后又发生撤权/删除，或副本谱系未知。
预期：最后窗口追齐可信水位，旧session/文件/索引不复活；未知副本/断口不切流，复制不重置备份年龄。

## MC-42｜M2扩M3目标约束
涉及：reports, moderation_tasks, comments, messages。
前置：提前把target_kind开放comment/message但新列/FK尚未建立。
预期：M2限制post/file，M3先建目标、增列、安装并验证新FK/CHECK，再切换允许目标；无无保护窗口。

## MC-43｜P2表混入
涉及：comments, profiles, reviews。
前置：计划加入mentions/comment_images/organizations/votes/credit_scores/read_receipts。
预期：目录负例拒绝禁入表，P2仅路线；原P1楼中楼、点赞、图片私信及评价不因此降级。

## MC-44｜新DB列泄漏旧客户端
涉及：posts, post_owners, files。
前置：ORM直接序列化表或为兼容放开unknown字段。
预期：继续M0-06闭合白名单投影，新增列不自动公开，匿名映射/存储键/凭证均不出DTO。

## MC-45｜多类数据期限与队列
涉及：outbox_events, files, idempotency_operations。
前置：同表关联多类数据便取最长RT或把投递事实当诊断7天删除。
预期：按行真实用途/类别和已批准政策选RT，不取并集最长；持久投递意图不可因诊断清理丢失。候选幂等TTL未定则门禁，不由模型填数值；政策/专业/服务状态分开。
