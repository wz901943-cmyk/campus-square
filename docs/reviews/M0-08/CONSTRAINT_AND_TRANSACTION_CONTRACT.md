# M0-08｜行约束、事务与权限分工

PK/FK/UNIQUE/CHECK只承担可表达的结构事实；当前权限、跨表状态、审核版本、双方资格及容量一致性由以下受控事务/合适约束共同落实，不能用一个status或跨表CHECK替代。此处没有运行数据库。

## 关键数据库约束

- sessions.user_id/admin_id恰一个非空，各有真实FK；操作幂等主体还须与typed FK一致。
- comments的(post_id,parent_id)同帖FK，post_id非空；根parent_id空是有意MATCH SIMPLE。messages的(conversation_id,sender_participant_id)两列非空且同会话FK。
- 认证evidence用请求+owner及文件+owner+purpose复合FK，私密用途不能改成公开；消息附件同时约束会话、消息发送者、文件上传上下文和所有者。
- 活动组织者绑定该activity的同一post作者，申请confirmed的participant属于该activity和同一个applicant；未审核不预占。
- 完成记录引用同帖response，局部双方/独立确认/有效评价唯一分开；争议状态不自动使评价无效。
- FK目标必须是完整PK/UNIQUE候选键，不以partial unique作目标；相关索引仅为候选，不声称性能通过。普通CHECK对NULL的行为由显式NOT NULL/条件组合补齐。

## 事务合同

### TX-AUTH
当前账号/会话状态、身份/后台域、授权代次、到期/撤销、对应任务/字段、敏感MFA与再次验证共同核对。sessions主体XOR/真实FK只保证对象存在，不授予权限；冻结/注销同时撤销HTTP、refresh、WS和文件能力。实际人员/审批链未知保持null。

### TX-POLICY
用途/期限仅沿用M0-07 POL-01～08及批准快照；具体处理依据、运营主体/告知、敏感/未成年人适用性、供应商未齐备仍拒绝真实收集。写授权事实不等于批准所有业务/SDK调用。

### TX-RIGHTS
本人经获准校验，最小必要申请范围；查阅/复制剔除第三方隐私、匿名映射、秘密及证明。临时取件受会话/目的/当前权限约束并按RT-09清理；更正不自改认证结果。

### TX-DELETE
先撤权并隐藏，锁deletion_stream_state，在同一事务中写已提交序号/删除范围/水位和必要清理意图；不用bigserial的分配值假装无缺口账本。不存正文。逐副本回执、有限备份和最后可恢复副本后的账本期限沿M0-07；缺水位或未知副本不报全部完成。

### TX-HOLD
保全必须有明确对象/用途/依据/批准/到期/复核；pending不允许业务使用或敏感调阅。到期/依据不足隔离并升级，不无限续存、不擅毁法定证据；有据保全与普通清理分开。

### TX-AUDIT
只写必要行为人/任务/对象/批准复核引用、理由类别、时间结果；拒绝正文、凭证、证明、下载URL和匿名真实映射副本。受保护引用也不进入普通错误日志；安全日志与PIA等类别期限不混用。

### TX-IDEMPOTENCY
typed subject必须与user/admin FK一致；唯一键含主体、操作、对象/上下文和operation_key。同键同请求返回原受控结果引用，同键异指纹拒绝；请求指纹/密钥版本受控，不存原始body/完整响应。租约、崩溃恢复与期限仍须真实验证，候选TTL未冻结。

### TX-OUTBOX
业务事实与outbox记录同一事务提交后才发送/ACK；按event_key及业务唯一键去重。事件只含必要引用/版本与类型，消费者重新鉴权，失败重试不制造第二条通知或复活已撤销资源。

### TX-REGISTRY
仅审计、outbox、通知、保全/删除等控制面允许注册的resource_kind/ref；逐类型校验存在性、对象范围和当前可见性，未知类型拒绝。这里没有数据库多态外键，UUID随机或FK存在都不能替代授权。

### TX-FILE
上传purpose由服务端决定；M1仅self_verification，无尚未存在的申请FK；M2/M3再建立已有post/conversation类型化范围。元数据阶段received_size/fingerprint可空但隔离不可下载，ready必须真实字节/版本/指纹/扫描/审核/隐私处理合格。绑定/清理原子比较，私有读取在线重鉴权，不仅靠签名URL。案件/反馈派生附件的内部路径未定就不开放API-050绕用途上传。

### TX-VERIFICATION
本人申请和文件owner/purpose由复合FK约束；当前任务、受派身份审核员、MFA、再次验证、申请版本与安全材料齐备才处理。审核结果/审核员/时间/资格变化与源事件原子形成，旧任务不覆盖，学生转校友保留必要历史事实。

### TX-POST
按当前存量类别的封闭字段写入恰当类型化details；title/topic按UIC已批规则，匿名选择无默认。写post、owner、details及图片引用同事务，重查文件归属/用途/状态；编辑版本比较并重审，不改分类/匿名身份或重新上架。到期/完成只退出活跃流，不自动硬删。

### TX-MODERATION
受派/已认证事件绑定目标、content_version和指纹，落库前重核任务及当前版本；旧回调、重复事件、失败/不可用不放行。reviewed_version匹配才可能公开，审核不得把completed/expired/deleted改回active。跨表当前条件使用事务/经审查触发器，不伪装成普通CHECK。

### TX-PROJECTION
字段白名单按M0-06逐输出构造；公开posts无真实作者列，post/comment owner与participant account映射独立受限。匿名标识按post/conversation局部随机生成，不复用跨域user hash；ORM实体、异常、游标、索引、通知、分享、文件不能回流真实身份。RLS如以后采用是附加措施，不能假设表所有者/特权角色也受它限制。

### TX-COMMENT
parent同帖由(post_id,parent_id)复合FK保证，根评论NULL是有意MATCH SIMPLE；post_id不可空。还须阻止自引用/祖先环、核对同帖真实作者才能显示匿名作者，删除父评论不自动删除他人回复；发布/审核版本与权限在事务内处理。

### TX-SOCIAL
使用目标active状态而非反转；点赞/收藏/关注键去重，当前可见性与身份要求满足。默认隐藏名单，匿名对象不能转换为真实账号关注，取消/重试不制造重复。

### TX-CONTACT
当前发送者/接收者、帖子、联系设置与拉黑共同判断；pending请求无正文/图片，不是开放会话。接受时重新校验当前关系并在同事务建会话及局部参与者映射，发送方不可代接受。G-HISTORY请求预览/重开/拉黑后历史与解除细节未批仍拒绝受影响分支。

### TX-MESSAGE
当前有效成员/账号/联系授权、未拉黑、同会话发送者和文件安全同时满足；锁或CAS会话序号状态，落库消息、附件、去重指纹与outbox后才stored ACK。HTTP/WS共用同一(conversation,sender,operation_key)。同键异payload拒绝，序号唯一不意味着严格连续；未持久化不能确认已收到，更不是已读。

### TX-NOTIFY
每业务源事件/接收者唯一；模板与引用匿名安全，不存私信正文预览。点击后当前鉴权，推送只泛化提醒，拒绝推送不影响站内事实与补拉；token/供应商按M0-07及APP-DEC-04门禁。

### TX-RESPONSE
服务端确认本人申请/发布者与帖子状态、预期版本、资格及场景，成功后才占额；取消仅释放曾确认人数一次。拼车UIC已批准整体人数与发起人计入口径保留，同行者/代理具体合同未齐备不开放字段；普通搭子/拼单目标人数不等于硬容量。

### TX-COMPLETION
completion_records必须来自同帖合格响应；创建时核验两名不同真实参与者与角色，恰有双方party事实。每方仅本人在同一记录独立确认，不能从post.completed、response.confirmed或评价条数推断双方完成。注销可按政策解除user映射，unlinked不能取得新评价资格，不能为维持FK无限保留个人信息。

### TX-REVIEW
检查当前真实双方、同一完成记录的双方独立确认以及每方有效评价唯一；星级1至5，4/5好评，有效好评条数÷有效评价条数，零样本才暂无评价。dispute_state与validity分离，未决争议不擅判无效；partial unique允许工程上保留历史但不批准重评。匿名聚合/精度/无效/重评仍受G-REVIEW。

### TX-ACTIVITY
锁对应activity行并复核组织者/本人资格、open、资源版本、申请状态与容量；activity_organizers与帖作者一致由复合FK辅助约束。创建时给发起人恰一正式参与事实和1个占额；待审不占，直接加入/审核通过按整笔原子分配，参与者/申请同一用户由复合FK保证。计数与正式参与事实同事务变更，取消条件成功才释放一次，重复不减。

### TX-LOST
失物仅help分类的lost/found子场景；公开描述和私密核验特征分离，关键特征/证件号/二维码不公开。认领资格和核验流程未批分支保持门禁，不把存储列当已开放认领API。

### TX-REPORT
创建者确有权访问该post/comment或参与该message会话，只保存必要陈述/片段与类型化目标；受派处理不取得全库/全历史，扩展敏感调阅另审批。M2即有post举报及report_tasks，M3添加comment/message目标，不在添加外键前放开新类型。

### TX-ANNOUNCEMENT
真实受批公告能力/任务、版本、必要审核和当前可见性齐备才发布；公告实体独立，不借后台角色冒用学校身份。公告API未在M0-06首批51项中不等于取消P1；后续闭合接口仍需对应阶段授权。

### TX-PENALTY
按实际获批的限制类别/对象/期限执行，不把每种处罚都冻结账号；本人必要说明与安全申诉保留。解除冻结、敏感赋权及扩展调阅不由本模型或助手自批。

### TX-FEEDBACK
本人提交和查询；受派任务和回复绑定同一feedback，当前任务/管理员/MFA等条件重新校验。基础存储/受理/回复P1，敏感内容不公开；截图附件的未定合同保持gate，不改成公开建议广场/投票。

### TX-RESTORE
隔离恢复获取独立可信已提交删除水位，重放删除/撤回/冻结并处理切流前并发事件；缺失/过旧/断口/未知副本不切流。原始备份年龄不因复制重置；账本覆盖最后可恢复副本并额外期限，旧session、文件链接/审核结果不能复活。真实恢复/兼容/RPO/RTO待M0-14/M5。

## 并发与恢复的后续验证

activity行锁/版本CAS、会话序号分配、幂等事实和outbox须在同一数据库事务内处理，按一致顺序取锁，冲突/死锁/序列化失败须整笔回滚并在有限规则下重试。不得先查容量后无保护写入，也不能只依赖Redis锁/前端计数。当前的64个合成检查及书面算例不证明数据库并发、隔离级别或故障恢复行为。

官方依据：[约束](https://www.postgresql.org/docs/17/ddl-constraints.html)、[隔离](https://www.postgresql.org/docs/17/transaction-iso.html)、[RLS](https://www.postgresql.org/docs/17/ddl-rowsecurity.html)、[序号](https://www.postgresql.org/docs/17/functions-sequence.html)。本轮沿用17系列既有技术选择，未升级版本或安装组件。
