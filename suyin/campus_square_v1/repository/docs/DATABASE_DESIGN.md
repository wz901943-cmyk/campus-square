# 校园信息广场 数据库设计

版本：设计基线 V1.0 · 数据模型实施设计  
日期：2026-10-14  
状态：设计资料已整理；迁移、实际数据库与验证结果尚未生成

本稿以完整分享对话的用户选择为依据，D001–D100 与需求决策矩阵一致。PostgreSQL、Redis、对象存储由 D062 确定；Alembic 与安全迁移流程由 D080 确定。以下表名、字段、类型、索引与事务划分属于 D100 允许完善的非关键实现细节，须在 M0 评审后固化，不是原对话逐字段定义。调整匿名、权限、首版范围或数据用途仍须走受控变更。

## 1 数据域、首版范围与关系

PostgreSQL 保存业务事实及约束；Redis 承担缓存和任务协作，不能单独作为消息、正式报名或审批结果的唯一记录；对象存储保存文件，数据库记录元数据与授权关系。开发、测试、正式库和凭据独立（D064）。核心模型按 D059、D098 的 P0/P1 建立，P2 表随获批阶段迁移，不默认全部初始化。

**实施设计关系：**账号拥有认证申请与公开资料；帖子选择一个固定分类，关联受保护作者映射、地点和文件；评论与互动引用帖子；会话拥有受控参与者和消息；活动引用搭子组队帖子，报名引用活动与参与者；失物条目引用其他求助帖子；审核、举报、权限、审计围绕受控资源关联。

七大分类为校园跑腿、闲置交易、拼车出行、代购拼单、搭子组队、其他求助、校园生活（D005、D022）。失物与活动不新增一级分类（D049、D050）。简单响应不建支付、退款或资金账户模型（D013）。

## 2 核心表与字段字典建议

统一建议：内部主键用 UUID；时间用带时区时间戳；价格报酬用固定精度数值；枚举使用受约束代码；文本长度与允许值在接口合同中定义。实际长度、主键生成方案与状态枚举待 M0 明确。以下为设计字段，尚未执行 DDL。

|表 / 阶段|主要字段及类型建议|关系与约束|
|---|---|---|
|users / M1|id UUID；account_state、campus_identity TEXT；created_at、updated_at TIMESTAMPTZ|账号状态与校园身份独立；用户不能自行改认证结果|
|identity_bindings / M1|id、user_id UUID；provider、provider_subject TEXT|服务端核验的外部身份关联；provider 与 provider_subject 组合唯一；仅身份域访问|
|profiles / M1–M3|user_id UUID；nickname、bio TEXT；avatar_file_id UUID|user_id 唯一；公开投影不得含认证材料或匿名记录|
|verification_requests / M1|id、user_id UUID；kind、status TEXT；reviewer_id UUID；reviewed_at TIMESTAMPTZ|区分在校生、校友、毕业转换；仅授权审核改变结果|
|verification_evidence / M1|request_id、file_id UUID；added_at TIMESTAMPTZ|申请与证明文件的类型化关联；两字段组成主键并分别外键；文件为认证私密类型|
|sessions / M1|id、user_id、admin_id UUID；token_digest TEXT；expires_at、revoked_at TIMESTAMPTZ|user_id 与 admin_id 各为对应表外键，且恰有一个非空；保存令牌摘要，不保存原始凭证|
|categories、locations / M2|id UUID；code、name TEXT；enabled BOOLEAN|分类 code 唯一，初始七类；常用与自填地点区分|
|posts / M2|id、category_id UUID；title、body TEXT；is_anonymous BOOLEAN；business_state、moderation_state TEXT；expires_at、deleted_at TIMESTAMPTZ；version、content_version、reviewed_version INTEGER|每帖一个分类；审核绑定内容版本；结束与审核独立；公开表不直接带作者标识|
|post_owners / M2|post_id、user_id UUID|post_id 唯一；作者映射受保护，公开查询不直接联结输出|
|post_details / M2|post_id、location_id UUID；price、reward NUMERIC；custom_location、destination、condition_text TEXT；departure_at TIMESTAMPTZ|字段按分类适用；地点主动填写；不适用值为空；必填规则服务端校验|
|files、类型化文件关联 / M2|id UUID；storage_key、content_hash、security_class、scan_state TEXT；size_bytes BIGINT；关联表的资源主键与 file_id UUID|资源授权及分类存储；原文件隔离，审核后按权限可见；文件内容标识绑定检测结果|
|responses / M2–M4|id、post_id、responder_id UUID；state TEXT；confirmed_at、completed_at TIMESTAMPTZ|表达意向、发布者确认和完成；不承载资金与担保|
|comments / M3|id、post_id、parent_id UUID；body TEXT；moderation_state TEXT；version、content_version、reviewed_version INTEGER|父评论属于同一帖子；作者与展示身份分离；审核版本匹配后可见|
|comment_owners / M3|comment_id、author_user_id UUID|comment_id 主键；两字段分别外键；受保护作者映射用于普通作者展示及匿名帖作者判定|
|comment_interactions、comment_mentions / 子范围核定后|comment_id、user_id/mentioned_user_id UUID；kind TEXT|评论点赞去重；@引用真实存在用户，通知按隐私规则生成；具体首版丰富交互先核对|
|post_interactions / M3|post_id、user_id UUID；kind TEXT；created_at TIMESTAMPTZ|点赞/收藏组合唯一；私密互动不默认公开|
|follows / M3|follower_id、followee_id UUID；created_at TIMESTAMPTZ|组合唯一；遵守隐私设置；匿名帖不进入可识别作者关注流|
|conversations、participants / M3|id、conversation_id UUID；context_type TEXT；post_id UUID；participant_id UUID；private_user_ref UUID；last_read_seq BIGINT|参与者属于具体会话；匿名会话绑定帖子；内部账号与展示参与者分离|
|message_requests、user_blocks / M3|id、requester_id、recipient_id UUID；status TEXT；blocked_user_id UUID|陌生人请求、拉黑与接收设置检查先于投递；匿名请求不暴露真实账号|
|messages / M3|id、conversation_id、sender_participant_id UUID；seq BIGINT；client_msg_id TEXT；kind、body TEXT；created_at TIMESTAMPTZ|发送者属于本会话；会话内 seq 唯一；幂等组合唯一|
|notifications / M3|id、recipient_id UUID；event_key、kind TEXT；resource_id UUID；read_at TIMESTAMPTZ|接收者与业务事件去重；匿名文案和链接不暴露作者|
|lost_items / M4|post_id UUID；kind、item_type、claim_state TEXT；occurred_at TIMESTAMPTZ；private_features TEXT|寻物/招领区分；核验关键特征不放入公开 DTO|
|activities、registrations / M4|post_id、activity_id、user_id UUID；starts_at TIMESTAMPTZ；capacity INTEGER；mode、status TEXT|人数为正；直接/审核模式；活动用户组合唯一；待审不占正式名额|

价格报酬用于展示筛选，不表示平台支付。分类表单需与小程序逐字段校对，不用无限扩展 JSON 容纳未经确认功能。responses 的阶段细分以批准任务为准，不增加完整订单系统。D024中的图片评论、@及排序等丰富交互尚未逐项赋予首版优先级；这里的关联模型是支撑方案，M0核对具体子范围后才进入对应迁移，不将全部增强交互自动列为首版必做。

## 3 通用字段与完整性约束

本章给出可评审的默认约束方案，属于实施设计；实体专属状态枚举和真实长度随接口合同固化。缺失安全关键字段应拒绝写入，不依赖客户端补齐。

|字段/关系|类型、空值与默认建议|索引及可见性|
|---|---|---|
|各实体 id|UUID，非空，服务端生成；关联表用复合主键时不重复生成 id|主键唯一；公开输出仍需鉴权，随机标识不代替权限|
|created_at / updated_at|TIMESTAMPTZ，非空；创建默认当前时间，更新由服务端维护|按实际列表或清理查询建索引；不得接受客户端伪造审计时间|
|认证/权限状态|非空；新用户默认未认证，权限默认最小集合；审批默认待处理|状态组合按待办查询索引；只由对应受控流程写入|
|is_anonymous|BOOLEAN，非空，无隐式默认，发帖时由用户明确选择|公开 DTO 输出匿名展示；作者映射始终受限|
|version / content_version|INTEGER，非空，默认 1，必须大于 0；更新按预期版本比较|version 控制并发；内容改动递增 content_version|
|reviewed_version / reviewed_at|可空，未产生有效审核结果时为空；不得由普通客户端赋值|发布要求已批准且审核版本匹配；审核记录受限|
|token_digest / expires_at|会话令牌摘要 TEXT 非空且唯一；会话到期时间非空，无无限期默认值；实际有效期另定|令牌摘要仅会话服务访问；失效、撤销、账号冻结均拒绝使用|
|资源 expires_at / deleted_at / revoked_at|TIMESTAMPTZ，可空，默认空；分别表示无截止、未删、未撤销；会话到期字段除外|结束、软删除或撤权后过滤；时间不得被审核结果回写清空|
|文件安全与定位字段|storage_key、content_hash、security_class、scan_state 非空；定位键唯一；初始隔离且待检测，size_bytes 大于 0|私密定位及处理记录不公开；文件类别由用途受控设定，不由上传者任意改为公开|
|外键、关系键与计数字段|必需关系非空；可选关系为空而非空字符串；人数/大小非负，容量为正|外键侧按查询建索引；唯一规则由业务确认，不任意扩大|

普通关系使用真实外键：帖子到分类、评论到帖子、消息到会话、报名到活动和用户、证明关联到申请和文件。消息使用“会话键 + 发送参与者键”的组合外键对应参与者的同一组合，父评论使用“帖子键 + 父评论键”校验同帖，防止单个外键存在却跨资源引用。sessions 使用两个可空的主体外键及“恰有一个非空”的检查约束，消除仅靠 subject_type/id 无法建立外键的问题；会话域由服务端决定，禁止学生会话充当管理员会话。认证申请的 reviewer_id、reviewed_at 在未处理时允许为空，处理后须同时具备有效授权审核员及时间，状态转换在事务内校验。

文件关联建议分别使用 post_files、comment_files、message_files、verification_evidence 等类型化表，每表保存非空的资源键与 file_id，建立组合唯一或主键及两侧外键。resource_files 仅可作为受控查询视图，不能成为任意 resource_type/id 的无约束写入口。写入时在事务内校验资源权限、归属及文件安全分类；认证申请只关联允许的私密证据，聊天附件必须属于允许访问的会话。文件内容建议不可原位改写，替换生成新 file_id，检测结果绑定该文件及内容摘要；未知、失败或过期检测不得当作通过。其他确需多态资源引用的审计/审批表由注册资源校验器检查存在性及类型，不能声称已有数据库跨表外键。

默认删除策略为 RESTRICT/NO ACTION，防止账号或资源删除自动清空审计与安全记录；只有已明确属于资源的纯关联记录才在评审后允许 CASCADE。物理删除、去身份化及受限留存由生命周期事务执行，不凭外键级联代替用户注销选择。申请证明、私密消息与身份映射不进入公共视图；公开评论以 comment_owners 进行服务端作者判定，匿名帖作者自身回复隐藏真实账号，其他评论者不自动获得匿名身份。

## 4 权限、审批与隐私辅助模型

|辅助表|建议关键字段|安全责任|
|---|---|---|
|admin_accounts、roles、permissions、role_bindings|管理员、角色、动作、资源范围、有效期|承载既定角色；独立身份与 MFA，不混用学生会话|
|approval_cases|resource_type/id、action、state、expected_version、requester/reviewer|认证、敏感权限、匿名解封分别控制；复核细则待评审|
|task_grants|task_id、admin_id、resource_scope、purpose、expires_at|敏感资料按任务授权，访问理由与有效期限|
|reports、appeals、sanctions|资源引用、类别、处理状态、理由、执行主体|举报、处罚、申诉及复核关联；禁止未授权修改|
|moderation_reviews|资源引用、content_version、result、decision_source、decided_at、reviewer_id|自动检测与人工复核结论绑定具体版本；保留必要结果，不复制敏感正文|
|privacy_settings、consent_records|user_id、purpose、policy_version、scope、granted/revoked_at|默认隐藏关注点赞；分场景授权、撤回及版本追踪|
|privacy_requests、deletion_records|user_id、request_kind、public_content_choice、status、processed_at|查阅/更正/注销；记录删除或明确同意去身份化保留|
|audit_events|actor_ref、action、resource_ref、result、operation_id、occurred_at|必要事件留痕，不复制私信、认证正文及凭证|
|task_executions、outbox_events|operation_id、kind、state、attempts、next_run_at、error_code|有限重试、去重、超时、失败追踪；不新增产品任务功能|

这些是实施表划分，不表示各流程共用审批权限。资源级校验同时检查主体、动作、资源、任务授权和状态。普通管理员不能直接查询匿名作者映射，独立解封流程的申请、授权与访问均需审计（D084）。后续组织管理权限不能继承平台管理员权限（D056）。

## 5 关键事务与状态约束

**认证与身份转换：**审核通过时原子记录结论、更新身份和审计；毕业转换保留原账号帖子、关注与评价，不重新建号（D053）。认证材料仅收集核验所需信息，不收集教务系统密码；完成核验后依规则清理（D010、D054）。

**内容与结束状态：**提交、复核、展示按审核状态执行；只有已批准且 reviewed_version 与 content_version 一致的新版本才可按权限展示。文字或图片编辑递增内容版本并重新走适用审核；过期的审核回调不能覆盖新版本。审核通过不修改业务完成、到期或删除事实，完成或到期内容退出活跃流，历史访问另按权限判断（D007、D012）。过期任务检查状态及预期版本；删除后必要证据的保存应明确依据与期限。评论和图片沿用版本匹配及审核可见性规则，避免编辑绕过审核。

**消息可靠性：**事务内保存并分配顺序，持久化成功后确认；按会话、发送参与者和客户端标识去重。补拉按权限和序号分页，不能只凭 message_id 读取。内部账号映射不随消息响应返回（D017、D063）。

**报名一致性：**直接报名与审核通过在事务中检查正式名额、更新参与记录与人数；待审申请不占名额。重复报名、并发审批和重试不得超额。取消与配套状态在原记录中属于建议细节，须在 M4 验收条件确认，不擅自增加候补或问卷（D050、D051）。

**任务与审计：**业务与待投递事件保持一致，幂等消费；失败重试不重复通知。重要授权或审批与审计形成一致结果，冲突拒绝并清楚反馈。唯一约束只实现真实规则，不能假定每人只可发一帖。

## 6 查询、索引与后续模型

|查询路径|索引实施建议|验证重点|
|---|---|---|
|活跃列表/分类筛选|category_id、业务及审核状态、发布时间与 id 组合|稳定排序分页；结束退出；实际执行计划|
|关键词/组合搜索|按价格、时间、地点等真实组合设计；全文策略经中文检索验证后选定|D025 条件适用；不默认新增搜索服务|
|作者历史/公开主页|私有 owner 索引；公开强制 is_anonymous=false 及可见状态|匿名历史不泄漏；隐私策略正确|
|会话补拉|conversation_id、seq；幂等组合唯一|无遗漏重复；授权先于读取|
|报名/审批待办|activity_id、status；权限范围与状态组合|名额一致；待办不越权|
|审计/清理|操作关联、资源、时间；到期时间与处理状态组合|可追踪；按策略清理；无敏感正文|

索引数量顺序必须以规模和执行计划验证，建议不能当性能结果。缓存包含必要权限及可见性语义，撤权与删除同步失效缓存（D077、D082）。

P2 保留组织认证/成员权限/负责人交接、增强聊天、高级主页装饰、建议投票模型，不随首版全部迁移。评价与信用保留 D014 的真实互助、双方确认及匿名保护规则，其具体排期以子需求映射为准；本稿不将未明确首版等级的功能全部升为 P1。

## 7 数据生命周期与恢复

分类确定用途、最少字段、可访问者、期限、清理、注销与备份处理；保留时长未锁定，不自行填写固定天数（D082）。公开资料与社交记录按 D043 默认可见性；认证材料、私信、匿名作者始终保护。

注销由用户选择删除公开帖评论，或明确同意保留有效去身份化内容；清理不再必要的资料与关联，撤销会话和授权（D044、D086）。确需受限保留的记录须另行核实依据及期限，本稿不判定依据已经成立。删除覆盖文件、缓存、投影及恢复限制，备份恢复不能重新公开已删除信息。

备份数据库和重要图片，副本异地隔离、限制访问、告警失败；恢复演练同时核对外键、状态、匿名展示和权限。频率、期限、RPO/RTO 及费用待评审与演练确定（D065）。未经授权不复制真实认证材料或私信到开发测试环境。

## 8 Alembic 迁移与验收

迁移关联需求、代码与模型差异，完成结构/数据兼容检查、测试环境演练、迁移前备份、验证查询及回退或恢复预案。生产高风险迁移经人工批准，应用启动不静默改库（D080、D072）。破坏性修改分别说明旧客户端、旧代码和恢复兼容性，不承诺零停机或无损回滚。

|必须检查|可提交证据|
|---|---|
|关系约束|主外键、唯一性、非法状态、并发及重复操作测试|
|隐私权限|字段投影、跨主体读取、任务授权、匿名解封、文件访问测试|
|生命周期|注销两种选择、到期清理、恢复后删除限制验证|
|迁移性能|Alembic 演练、升级验证、恢复演练、执行计划、压力测试|

当前测试为“未执行”，不能从设计文档推导通过。M0 完成字段字典、枚举、基数、权限矩阵与首批迁移评审；M1–M4 随功能补齐模型，M5 汇总真实验收。技术门禁、合规核验及最终批准分别执行；本文不证明上线资格已满足（D093、D094、D099）。
