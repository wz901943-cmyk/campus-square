# M0-06｜HTTP、字段白名单与首批操作

## 版本与状态

HTTP命名空间为`/api/v1`；本设计文件使用明确选定的OpenAPI 3.1.1（不声称最新）与JSON Schema Draft 2020-12。Bearer只抽象“当前有效会话”，不选择JWT、登录提供方、token发行/续期方式或SDK。具体生产origin/三环境/浏览器WS认证依M0-09及APP-DEC-01；文件中没有真实服务器或凭据。

依据：[OpenAPI 3.1.1](https://spec.openapis.org/oas/v3.1.1.html)、[JSON Schema Core](https://json-schema.org/draft/2020-12/json-schema-core)、[HTTP语义](https://www.rfc-editor.org/rfc/rfc9110.html)。这些标准不批准项目权限或业务；本文件状态仍design_contract_with_explicit_gates。

## 通用合同

- JSON UTF-8；时间以带偏移RFC3339形状表达，服务端按确定时区规则比较，客户端不得伪造审计/持久化时间。ID为不透明资源引用，知道ID不等于有权限；所有者、会话发送者、认证/审核状态由服务端确定。
- 所有业务互动按M0-05的身份、对象、状态、隐私与任务前置共同核验；owner/member不是单独授权角色。私密对象不存在/已删/无权对未获权者统一RESOURCE_UNAVAILABLE。已知可见对象上的动作拒绝与未登录分开，但不公开处罚内因。
- 请求和响应对象均封闭白名单，未知字段拒绝，不能直接序列化数据库实体。Error只有公开code/message/request_ref/retryable/field_errors；不回显原值、证明、私信、token、stack或内部作者映射。field_errors只指向本接口已知公开字段，不输出内部字段。
- 字符计数沿M0-04的NFC后Unicode scalar语义；真实上限仍引用PAR登记。JSON Schema没有将80/5000/9等候选数字当已批阈值，生产实施前必须落实适用安全上限。字段为空/空白与可选缺失分开；校园生活标题选填，其他六类及子场景标题有效必填；正文必须有效。topic只允许校园生活空选或单选既有五项。
- 分类details是受限字段候选，按七类和既有子场景组织，不自由扩展JSON。未批准必填/金额/人数/时间细节仍受G-FORM/G-SCENE约束；schema通过不是发布资格。编辑使用存量category对应details，不让客户端更改类别或匿名身份；这些未定编辑分支未被删除或批准，只是不在本批已定可写字段中。
- 游标是绑定查询条件、排序、权限范围和会话上下文的不透明值，不包含可反查匿名身份的明文字段。稳定排序有确定次序键和同值打破项；各页重鉴权，撤权不因游标延续。limit上限/默认值沿PAR候选，不冻结。消息补拉可从after_sequence开始，后续用绑定该会话的next_cursor；同时给cursor和after_sequence的冲突组合拒绝。
- 内容/审核/任务变更需要的If-Match使用强当前版本验证，失败返回412，不静默覆盖。对资源已不可见者先安全拒绝，不借ETag泄露其存在。异步接收或保存请求不代表人工审核、公开展示、双方完成或对方已读。
- 2xx只在对应获准持久事实/当前投影可确定后返回。超时是结果未知；客户端沿同一操作标识确认/重试，不换键重复提交，不建立草稿或复杂离线发布队列。普通重试、限流与依赖不可用都不能误报成功。

## 字段投影层

| 投影 | 白名单与服务端约束 |
|---|---|
| PublicActor | kind=public、公开profile_ref/display_name/avatar_file_ref；不是内部user_id/provider_subject |
| AnonymousPostActor | kind=anonymous、同帖post_ref、固定匿名作者显示；无真实profile/头像/昵称/主页引用 |
| ScopedActor | 会话或活动获准局部participant_ref/display_name；anonymous时不能含profile_ref；不同上下文不提供可比较身份 |
| PostView/CommentView | 内容及获准状态/版本/文件引用；作者关系由服务端核对；匿名post_ref与外层对应、普通评论者不伪装作者属于关系检查 |
| MessageView/MessageStored | 当前conversation与局部sequence/作者/内容引用；stored ACK只回持久事实，不含read_at/对方已读 |
| VerificationTaskView/FeedbackView | 仅本人或当前受派任务，必要私密字段；无全库、私信历史或匿名映射连读 |
| FileAccessView | 仅本次授权核验结果，无真实存储键、永久公开链接或可分享私密凭据；真实字节传输仍待文件合同 |
| Error/Page | 错误不回显敏感值；分页不公开owner/真实匿名关联、隐藏行为名单或未经批准聚合 |

Closed schema下，服务器增加字段不自动视为兼容。旧消费者仍获得旧白名单投影；新字段、枚举、必填或语义变化须形成新版合同、兼容计划和测试，必要时独立API版本/显式能力协商。不得用“允许未知字段”绕过隐私审核。

## 首批操作目录

每条都使用当前会话认证，实际鉴权前置见表和原PM规则；后台额外有任务/MFA/再次验证/复核。gates不为空表示相应分支不能仅凭本文件实施。201是POST持久事实的设计成功形状，不表示平台批准；GET/PUT/PATCH/DELETE使用200设计形状。共同拒绝语义是下节错误表，各操作按实际原因选择，不要求每次都返回所有状态。

| ID | 方法与路径 | 用途/PM | 输入 → 输出schema | 身份/对象与状态前置 | 幂等/版本/门禁 |
|---|---|---|---|---|---|
| API-001 | GET `/api/v1/me` | 本人身份投影；PM-11 | 无body → MeView | 有效本人会话；不输出外部subject、凭据或后台映射；账号/会话当前可用 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-002 | GET `/api/v1/me/sessions` | 本人会话列表；PM-37 | 无body → Page_SessionView | 本人；仅本人会话元数据；旧撤销会话不能用来查询 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-003 | DELETE `/api/v1/me/sessions/{session_ref}` | 撤销本人设备会话；PM-37 | 无body → CommandAck | 本人且session属于本人；不能撤他人；当前本人校验 | natural_resource；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-004 | POST `/api/v1/verification-requests` | 首次学生/校友认证申请；PM-03 | VerificationInput → VerificationView | 本人；证据文件为本人私密认证用途且安全合格；未认证；不能客户端指定通过结果 | operation_key；If-Match=False；G-DATA,G-IDENTITY |
| API-005 | GET `/api/v1/verification-requests/{request_ref}` | 本人认证状态；PM-03 | 无body → VerificationView | 本人申请或独立审核任务另走后台路由；当前会话有效 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-006 | POST `/api/v1/me/alumni-conversions` | 学生申请转校友；PM-08 | ConversionInput → VerificationView | 本人已认证学生，最小证明；审核前身份不变，审核后保留历史 | operation_key；If-Match=False；G-DATA |
| API-007 | GET `/api/v1/me/privacy-settings` | 本人已定隐私字段；PM-11 | 无body → PrivacyView | 本人，仅已定关注/点赞名单可见范围；默认private；无认证/平台角色自改 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-008 | PATCH `/api/v1/me/privacy-settings` | 修改已定隐私字段；PM-11 | PrivacyInput → PrivacyView | 本人；逐项可见性，不扩展新兴趣/主页能力；当前版本一致 | operation_key；If-Match=True；无额外门禁，仍需前置全部满足 |
| API-009 | POST `/api/v1/me/deletion-requests` | 本人注销请求；PM-38 | DeletionInput → CommandAck | 本人经获准安全确认；保留D044两选择；仅请求事实；真实清理/留存不得凭请求直接执行 | operation_key；If-Match=False；G-DATA,G-IDENTITY |
| API-010 | GET `/api/v1/categories` | 七类枚举；PM-01 | 无body → Page_CategoryView | 已登录且获准浏览；固定七主类，无第八类 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-011 | GET `/api/v1/posts` | 帖子列表与组合搜索；PM-01 | 无body → Page_PostView | 按当前可见性筛选；匿名安全DTO；不支持按真实作者查匿名历史；审核版本有效且符合活跃筛选 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-012 | POST `/api/v1/posts` | 七类发布输入合同；PM-05 | PostInput → CommandAck | 已认证学生/合格校友；文件用途/归属/安全与分类字段合同齐备；真实保存后返回pending_review或applied；不承诺立即公开 | operation_key；If-Match=False；G-FORM,G-FILE |
| API-013 | GET `/api/v1/posts/{post_ref}` | 帖子详情；PM-01 | 无body → PostView | 当前资源可见；结束不自动等于不可查看；私密/删除对无权者统一不可用；审核/业务状态分别判断 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-014 | PATCH `/api/v1/posts/{post_ref}` | 本人内容新版本编辑；PM-05 | PostRevisionInput → CommandAck | 本人且合格身份；使用存量分类的字段schema；本批不接受改分类/匿名身份；If-Match；内容版本递增并重审；无重新上架 | operation_key；If-Match=True；G-FORM,G-FILE |
| API-015 | DELETE `/api/v1/posts/{post_ref}` | 本人帖子删除；PM-05 | 无body → CommandAck | 本人或另行授权任务；公开与文件引用同步受限；If-Match；删除终止活跃显示 | natural_resource；If-Match=True；G-DATA |
| API-016 | POST `/api/v1/posts/{post_ref}/completion` | 普通帖子完成；PM-05 | Empty → CommandAck | 本人；不产生双方评价资格；If-Match，active到completed且不重新激活 | operation_key；If-Match=True；无额外门禁，仍需前置全部满足 |
| API-017 | GET `/api/v1/posts/{post_ref}/comments` | 同帖评论稳定分页；PM-09 | 无body → Page_CommentView | 可访问帖子；匿名作者与普通参与者投影分开；仅获准评论/占位 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-018 | POST `/api/v1/posts/{post_ref}/comments` | 文本评论与同帖回复；PM-09 | CommentInput → CommandAck | 已认证；父评论必须属于路径同帖；服务端决定作者标识；可互动且必要审核通过才公开 | operation_key；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-019 | DELETE `/api/v1/comments/{comment_ref}` | 本人评论删除；PM-10 | 无body → CommandAck | 本人评论；子回复不连带获得删除权；If-Match，引用占位/留存按后续数据合同 | natural_resource；If-Match=True；G-DATA |
| API-020 | PUT `/api/v1/comments/{comment_ref}/like` | 评论点赞状态；PM-09 | ToggleInput → CommandAck | 已认证且可互动，私密行为名单不输出；active为目标状态，不是反转命令 | natural_resource；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-021 | PUT `/api/v1/posts/{post_ref}/like` | 帖子点赞状态；PM-13 | ToggleInput → CommandAck | 已认证且帖子当前允许互动；同用户同对象唯一；不泄漏隐藏名单 | natural_resource；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-022 | PUT `/api/v1/posts/{post_ref}/bookmark` | 本人收藏状态；PM-13 | ToggleInput → CommandAck | 已认证；仅本人结果；资源可访问，active为目标状态 | natural_resource；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-023 | GET `/api/v1/profiles/{profile_ref}` | 公开资料最小投影；PM-12 | 无body → ProfileView | 依当前隐私，不含匿名历史、默认隐藏名单；profile_ref是公开资料引用，不是匿名作者/内部user映射 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-024 | PUT `/api/v1/profiles/{profile_ref}/follow` | 关注真实公开资料；PM-13 | ToggleInput → CommandAck | 已认证；只接受可见真实公开profile，不把匿名上下文转换成真实账号；目标可联系/可关注规则满足 | natural_resource；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-025 | POST `/api/v1/posts/{post_ref}/contact-requests` | 帖子上下文联系请求；PM-14,PM-19 | Empty → RequestView | 已认证；联系设置/拉黑核对；匿名仅创建帖子绑定上下文；请求pending不等于会话已开放；不含首条正文或图片 | operation_key；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-026 | POST `/api/v1/message-requests/{request_ref}/decisions` | 接收方接受或拒绝请求；PM-14 | DecisionInput → RequestView | 本人是当前请求接收方；发送方不可代接受；If-Match；pending到accepted/rejected，当前联系规则再核对 | operation_key；If-Match=True；无额外门禁，仍需前置全部满足 |
| API-027 | GET `/api/v1/conversations` | 本人获准会话列表；PM-16 | 无body → Page_ConversationView | 当前成员/会话授权；每项按真实/匿名上下文投影；未接受请求不能混作open会话 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-028 | GET `/api/v1/conversations/{conversation_ref}/messages` | 本会话授权增量补拉；PM-16 | 无body → Page_MessageView | 当前成员；after_sequence只在本会话有效；逐项重新鉴权；撤权/冻结拒绝；拉黑后旧历史待独立合同 | none；If-Match=False；G-HISTORY |
| API-029 | POST `/api/v1/conversations/{conversation_ref}/messages` | 可靠文本/图片发送；PM-15,PM-18 | MessageInput → MessageStored | 当前成员且允许发送；请求已接受/联系授权满足；未拉黑；图片合格且私有；先持久化，再stored ACK；幂等跨HTTP/WS统一 | message_operation；If-Match=False；G-FILE |
| API-030 | PUT `/api/v1/conversations/{conversation_ref}/contact-block` | 会话上下文联系限制；PM-18 | ToggleInput → CommandAck | 本人成员；身份域内部执行，禁止公开真实映射；阻断后续发送；解除权限/旧历史不从active=false推定 | natural_resource；If-Match=False；G-HISTORY |
| API-031 | GET `/api/v1/notifications` | 本人通知最小投影；PM-26 | 无body → Page_NotificationView | 本人授权通知；匿名来源不以真实昵称/头像/ID输出；只站内事实；不假设推送送达 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-032 | POST `/api/v1/posts/{post_ref}/responses` | 本人单人意向；PM-20 | Empty → ResponseView | 合格本人，帖子可响应；多人代申请分支仍无公开请求合同；pending仅为申请，不占额/不形成双方完成 | operation_key；If-Match=False；G-SCENE |
| API-033 | POST `/api/v1/responses/{response_ref}/decisions` | 本帖作者确认或拒绝意向；PM-20 | ResponseDecisionInput → ResponseView | 当前帖子所有者；资格及状态核对；If-Match；拼车按整笔容量，确认非双方完成 | operation_key；If-Match=True；G-SCENE |
| API-034 | POST `/api/v1/responses/{response_ref}/cancellations` | 申请人撤回/取消；PM-20 | Empty → ResponseView | 本人申请；未定场景取消分支不擅自放行；If-Match；已占额只在原子取消成功后释放 | operation_key；If-Match=True；G-SCENE |
| API-035 | POST `/api/v1/completion-records/{completion_ref}/confirmations` | 真实参与者单方确认完成；PM-24 | Empty → CommandAck | 当前记录的真实一方；行为人服务端确定；每方一次确认；两方分别确认才产生互评资格 | operation_key；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-036 | POST `/api/v1/completion-records/{completion_ref}/reviews` | 合格双方最小评价；PM-24 | ReviewInput → ReviewView | 真实双方分别确认同一完成；每方最多一条有效评价；无同行自动资格；1至5星，4/5好评；争议无效判定另行合同 | operation_key；If-Match=False；G-REVIEW |
| API-037 | GET `/api/v1/completion-records/{completion_ref}/reviews` | 获准参与者评价记录；PM-25 | 无body → Page_ReviewView | 仅当前记录获准参与者；不能当真实主页匿名历史接口；公共聚合投影未具备前不开放匿名差分 | none；If-Match=False；G-REVIEW |
| API-038 | GET `/api/v1/activities/{activity_ref}` | 基础活动公开信息；PM-22 | 无body → ActivityView | 当前活动可见；人数不泄漏成员身份；总人数含发起人，正式occupied_people同口径 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-039 | POST `/api/v1/activities/{activity_ref}/applications` | 本人活动报名；PM-22 | Empty → ApplicationView | 当前合格学生/校友资格，单人本人；组织者不得重复自占名额；direct原子占额；review保存pending不占额 | operation_key；If-Match=False；G-SCENE |
| API-040 | POST `/api/v1/activity-applications/{application_ref}/decisions` | 组织者审核报名；PM-22 | DecisionInput → ApplicationView | 仅对应组织者与审核模式；当前资格再核对；If-Match；接受整笔占额且不超量；拒绝不占额 | operation_key；If-Match=True；G-SCENE |
| API-041 | POST `/api/v1/activity-applications/{application_ref}/withdrawals` | 本人退出活动；PM-22 | Empty → ApplicationView | 本人报名；依活动状态/退出合同；If-Match；取消成功才释放，重复不重复扣减 | operation_key；If-Match=True；G-SCENE |
| API-042 | GET `/api/v1/activities/{activity_ref}/applications` | 本人或组织者必要名单；PM-23 | 无body → Page_ApplicationView | 本人只本人记录；组织者仅本活动必要局部参与者；其他人拒绝全名单；不含证明/完整联系方式或匿名真实关联 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-043 | POST `/api/v1/reports` | 内容/消息必要举报；PM-30 | ReportInput → CommandAck | 可访问/获准参与的目标；私信仅当前会话必要片段，不扩展后台全历史；仅保存举报事实与受派处理，不公开敏感正文 | operation_key；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-044 | POST `/api/v1/feedback` | 本人基础反馈提交；PM-33 | FeedbackInput → FeedbackView | 已认证本人；敏感反馈仅本人和任务处理者；保存后可查询；截图等残余附件边界仍待明确 | operation_key；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-045 | GET `/api/v1/feedback/{feedback_ref}` | 本人反馈状态及回复；PM-33 | 无body → FeedbackView | 仅本人；后台任务另走受派路由；不进入公开建议广场 | none；If-Match=False；无额外门禁，仍需前置全部满足 |
| API-046 | GET `/api/v1/admin/identity-tasks/{task_ref}` | 受派身份审核最小材料引用；PM-28,PM-29 | 无body → VerificationTaskView | 后台独立主体+当前任务+MFA/再次验证；不继承私信/匿名权限；任务有效且字段范围匹配 | none；If-Match=False；G-ADMIN,G-DATA |
| API-047 | POST `/api/v1/admin/identity-tasks/{task_ref}/decisions` | 受派认证/转换审核；PM-29 | ReviewDecisionInput → CommandAck | 当前任务及重要操作复核/MFA/再次验证齐备；配置缺失拒绝；If-Match；原状态匹配，服务端更新认证身份 | operation_key；If-Match=True；G-ADMIN,G-DATA |
| API-048 | POST `/api/v1/admin/moderation-tasks/{task_ref}/decisions` | 受派内容版本审核；PM-30 | ModerationDecisionInput → CommandAck | 后台任务对象/动作/版本匹配；重要操作复核；If-Match；内容版本/指纹均匹配；旧结论不覆盖新内容或复活结束帖 | operation_key；If-Match=True；G-ADMIN |
| API-049 | POST `/api/v1/admin/feedback-tasks/{task_ref}/replies` | 受派敏感反馈回复；PM-33 | FeedbackInput → CommandAck | 仅当前反馈任务，最小字段与审计；If-Match；回复状态与事实一致 | operation_key；If-Match=True；G-ADMIN |
| API-050 | POST `/api/v1/uploads/metadata` | 授权用途上传元数据；PM-27,PM-28 | UploadMetadataInput → UploadView | self_verification仅本人有效账号；new_post仅合格已认证上传者；post/conversation核对当前资源权限；服务端确定用途，不信任声明MIME/大小；初始quarantined并返回临时file_ref；创建申请/帖子时原子核对归属/用途/安全后关联；临时文件不是帖子草稿 | operation_key；If-Match=False；G-FILE,G-DATA |
| API-051 | GET `/api/v1/files/{file_ref}/access` | 当前授权文件引用核验；PM-27,PM-28,PM-16 | 无body → FileAccessView | 按帖子/会话/证明源对象核对当前权限与安全处理；猜URL不放行；只表示本次鉴权结果，不产生可长期分享的下载token | none；If-Match=False；G-FILE |

用户举报创建依据D017/D024/REQ-D024-08的既定合格用户能力；PM-30只约束后续后台处理，不能将其审核员角色反套给用户。API-043不授予创建者读取他人私信或后台工单的权限；私信举报须确为当前获准会话必要片段。

## 错误与幂等

| 状态 | code/行为 |
|---|---|
| 400 | INVALID_REQUEST，格式或未知输入形状，不回显原值 |
| 401 | AUTH_REQUIRED；会话缺失/失效，WWW-Authenticate挑战，不披露账号内因 |
| 403 / 404 | ACTION_FORBIDDEN用于已可见对象的动作拒绝；RESOURCE_UNAVAILABLE对无权存在性统一，不因私密/删除变更安全反馈 |
| 409 | STATE_CONFLICT / IDEMPOTENCY_CONFLICT / OPERATION_IN_PROGRESS：状态、名额、同键不同载荷、正在处理分别用code；不可绕过版本/容量 |
| 412 | VERSION_CONFLICT：If-Match不符，拒绝覆盖 |
| 422 | VALIDATION_FAILED：已知字段语义不合，field_errors不包含原始敏感值 |
| 429 | RATE_LIMITED；实际可确定时才给Retry-After，不凭模板制造等待秒数 |
| 503 | DEPENDENCY_NOT_READY；必要安全处理/已批合同/依赖未具备，不降级绕过 |

[RFC9110](https://www.rfc-editor.org/rfc/rfc9110.html)与[RFC6585](https://www.rfc-editor.org/rfc/rfc6585.html)提供HTTP语义；项目code及统一不可用投影是本轮工程设计，不是标准替项目作出的权限决定。

operation_key：服务端以当前主体、动作、目标上下文、操作键及已接受语义载荷摘要绑定事实。相同scope/key/载荷重试引用同一事实；不同载荷409；处理中不虚报成功。摘要从服务端白名单/规范化输入生成，不能信任客户端digest。结果缓存不复制私密正文或可复用下载凭据，返回原事实前重新鉴权并按当前投影裁剪。

natural_resource：PUT active是目标状态，不是toggle命令；删除/撤销重复执行不会重复改变事实，仍须当前权限核对。message_operation：HTTP与WS共同使用当前真实发送者+conversation+client_operation_ref和载荷摘要去重，不能按通道分别建两条。TTL/幂等保留窗口仍候选；键记录清理后不能直接盲重放，须依事实唯一性/状态核验及后续恢复合同确认结果，不用新键规避未知结果。

## 审查补充：版本校验值与创建前上传

有resource_version的资源投影同时返回不透明强resource_etag；对应单资源响应ETag与该值一致，列表项分别给各自校验值。修改者将该带引号的原值用于If-Match，不自行从版本数字猜格式，不接受W/弱值或通配符。隐私设置读取同样返回版本/校验值，避免PATCH没有可获取的前置。校验值不含账号/provider/匿名真实映射。

PostView.details按当前分类封闭白名单返回价格/地点/时效等获准业务信息；不能把提交内容或数据库details原样回显。地点粒度、失物私密核验字段和未定专属必填仍受G-FORM/G-DATA，未具备时相应投影受限，不能用schema替代隐私审查。

上传先于认证申请/帖子创建：self_verification仅绑定当前本人的私密证明用途，不要求尚未创建的申请ID；new_post只绑定当前合格上传者的临时图片用途，不创建帖子或草稿。既有post/conversation需context_ref并核对当前对象权限。元数据登记只返回quarantined的upload_ref/file_ref，不证明真实字节已上传或安全合格；申请/帖子提交时必须在一致性边界核对文件所有者、用途、安全状态后关联新资源，不接受跨人引用或证明改公开用途。临时文件清理与实际传输策略仍待M0-07/09。
