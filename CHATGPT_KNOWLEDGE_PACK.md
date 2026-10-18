# 校园信息广场 · ChatGPT × Codex 知识快照 V1.0

- 生成时间（UTC）：2026-10-18T12:22:00+00:00
- Git HEAD：501d274421efacf5917229c97402295b9eb3d408
- 设计基线：D100，V1.0 冻结、受控变更，M0–M6 阶段交付
- 注意：这是静态快照；不自动更新 ChatGPT 项目附件，不证明最新 GitHub 仓库状态或业务测试

## 知识源索引

- PROJECT_CONTEXT.md SHA256 前16位: ef5b8f085dceb637
- DECISION_LOG.md SHA256 前16位: 7cf12c9ac5e94168
- PROJECT_PROGRESS.md SHA256 前16位: b584e910dac2d9fc
- HANDOFF.md SHA256 前16位: da5213a79167b7b2
- SYNC_POLICY.md SHA256 前16位: 4406be6800c896ab
- AGENTS.md SHA256 前16位: 4f76e4973c8f2a99
- docs/requirements/DECISION_MATRIX.md SHA256 前16位: 620d3abb153b826e
- docs/requirements/PRIORITY_SCOPE.md SHA256 前16位: adee5eaaf2449a88
- docs/PRD.md SHA256 前16位: 27ca9705119e30be
- docs/TECHNICAL_ARCHITECTURE.md SHA256 前16位: f6d1a4a0580e86fd
- docs/DATABASE_DESIGN.md SHA256 前16位: 177e613997fd342e
- docs/ENGINEERING_STANDARDS.md SHA256 前16位: 61d60aaeadf34877
- docs/CODEX_DEVELOPMENT_PLAN.md SHA256 前16位: c0edb92d58a1128c
- docs/design/UI_DESIGN_SYSTEM.md SHA256 前16位: eff9fc56f974bda4
- docs/design/UI_AND_INTERACTION.md SHA256 前16位: fa83c8bfe13ae944
- docs/design/PUBLISH_FORM_COMMON_SPEC.md SHA256 前16位: bcd64ae7ff923186
- docs/testing/TEST_PLAN.md SHA256 前16位: 9918e3c46b2700c7
- docs/decisions/CHANGE_CONTROL.md SHA256 前16位: e63a525ce04fecf6

---

## 来源：PROJECT_CONTEXT.md

# 2026-10-18｜M0-12 本地质量检查与CI入口

当前交付补充：精确工程提交501d274的20项检查全部通过；发布被自动审批阻断，尚未上传文件/创建PR或运行远端CI。须负责人明确批准完整发布清单到既有私有仓库wz901943-cmyk/campus-square，并创建Draft与运行无秘密基础CI；不绕过、不合并。见[当前验证状态](docs/reviews/M0-12/VALIDATION_REPORT.md)。下方“交付Draft”描述计划，不是已创建事实。

负责人“那你开始吧”明确启动M0-12。实时main基准为已合并PR #26的 `4e4fdd87b6306ae744cec3bd4f8c7d471d70f998`，独立分支 `feat/m0-12-quality-ci`。PR #26已合并，旧“不合并/不进入M0-12”属于当时停止点；本轮只替代当前工程质量任务的启动限制，产品/隐私与后续阶段门禁继续。

[交付入口](docs/reviews/M0-12/README.md)提供统一质量入口：Ruff格式/静态、Mypy类型、Prettier与Vue类型构建、Dart/Flutter检查、现有设计合同和匿名白名单、需求关联、有限秘密识别及Python/npm/Pub依赖公告审计。六层适用范围明确，241业务用例仍全部not_run，不宣称业务覆盖率。[实际验证](docs/reviews/M0-12/VALIDATION_REPORT.md)逐项记录失败修复、本地与远端结果，配置存在不当CI通过。

CI仅现有仓库的无秘密基础检查，contents:read、固定完整Action提交、单个标准临时runner/30分钟；安全元数据artifact保留7天，不上传含代码片段的原始子进程日志。未改main保护/敏感权限；本轮观察main protected=false，未声称仓库已经强制禁止绕过合并。无部署、Apple/签名、真实资料、采购或新服务账户。

本轮交付中文Draft PR，独立人工review仍not_reviewed，不自批GitHub APPROVE或M0整体验收，不合并或自动进入M0-13～15/M1。20外部缺口、3合同缺口、14风险和原APP待决保留。工具/新增开发依赖及原空壳格式调整属于当前工程细化；无新产品决定，不改决策日志或历史来源。完成当前检查与PR交付后停止。

<!-- M0_12_CURRENT_END -->

以下为M0-11及更早历史正文，原始字节保留；旧未合并和未启动状态按当时阅读。

---

# 2026-10-18｜M0-11 云端 iOS 模拟器构建补证

当前工程范围验收：engineering_scope_accepted_ios_simulator_build_verified。负责人按指导在Codemagic手动运行一次构建，随后提供结果/命令/SDK/机器日志截图与Runner.app.zip。构建输入为PR #26原提交f76f30f0ebe374545dbfde3ef8c22a3c219f3241；Flutter3.47.5/Dart3.13.4、Xcode26.6（17F113）、CocoaPods1.16.2，实际命令flutter build ios --debug --simulator成功。下载ZIP完整性及x86_64/arm64的iOSSimulator目标已实际核验。[补证与证据边界](docs/reviews/M0-11/CLOUD_IOS_BUILD.md)。

本次仅同步文档和脱敏结构化证据，不改工程代码/锁，不把原提交的编译称为更新后文档HEAD重建。完整原始日志、云端framework/engine精确提交、macOS完整版本及云端锁前后对比仍缺；模拟器启动、设备目标编译、真机、分发签名与TestFlight未验证。工程范围通过不等于M0整体或上线批准；241业务用例not_run，20外部缺口/3合同缺口/14风险及原APP待决继续保留。

本轮授权是更新并复验中文Draft PR #26，保持Draft、不合并、不改Ready，不进入M0-12～15/M1，不另触发云构建，不访问Apple/签名/付费/生产。独立人工review仍not_reviewed，不提交GitHub自批APPROVE。原202文件发布时的pending状态和32条运行记录为历史事实，以下原文保留。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 2026-10-18｜M0-11 本机工程骨架与可复现基础构建

负责人“好，开始下一步吧”启动M0-11，并选择“本机隔离搭建（推荐）”。基准main为已合并PR #25的5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。[本轮入口](docs/reviews/M0-11/README.md)与[验收状态](docs/reviews/M0-11/ACCEPTANCE.md)。本轮新授权替代下方旧“不启动M0-11/不建工程”的当时限制。

已建立Flutter Android/iOS空壳、Vue3管理端、FastAPI技术健康入口和worker包边界及真实依赖锁。Windows后端6项、Flutter分析/1项渲染、管理端构建与HTTP、Android debug APK及干净目录复现有实际成功证据；两个本机独立Linux引擎各6项基础用例、HTTP、Redis/Celery prefork合成闭环和双向隔离通过，探针/合成卷清理，引擎已停止。无M1业务、SQL迁移、CI、生产或真实学生数据。

仅本机工程交付具备证据，local_scope_ready_ios_native_build_pending；iOS尚无macOS/Xcode原生编译、签名和真机证据。Flutter3.47.5/Dart3.13.4实际配对锁定不批准最低OS/设备/iPad正式支持或性能预算。仅APP-DEC-05构建资源方向获批，其他APP待决、20外部缺口/3合同缺口/14风险及241业务用例not_run保持。本轮不自动接入云构建、采购、Apple账户、签名或发布，不进入M0-12～15/M1，不自批独立人工review或整体阶段验收；中文Draft交付实际状态以GitHub回读为准。

<!-- M0_11_CURRENT_END -->

以下为本轮前历史正文，保留原始字节。旧Draft/不合并/未启动只描述各自时点；原产品、隐私和审批约束继续有效。

---

# 2026-10-18｜APP-DEC-05 云端 iOS 构建方向受控登记

负责人已确认：iOS优先云端macOS + Xcode，Windows主要Flutter开发，优先现有iPhone真机测试；现有iPad作适用兼容验证，不自动扩大V1.0正式支持；实体Mac仅必要时备选，无当前采购计划。**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。**

基准main 9d8a0da94077c7423efd05ab311cd48669b21ece（PR #24已合并）。[登记与比较](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/README.md)、[原文与分项状态](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/owner_direction.json)、[最低成本路线](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/LOW_COST_PLAN.md)。供应商只为候选，最低OS、完整设备矩阵/iPad正式支持、性能及预算未定；APP-DEC-01/02/03/04/06待批，07原规划不变。D/SC/P级、匿名权限、数据政策与14风险保留。

仅文档/官方资料核验，分支docs/app-dec-05-cloud-ios-build交付中文Draft PR，human_acceptance=not_reviewed。最新指令不授权合并或改Ready，替代旧任务自动合并惯例；完成后停止。M0-11只读后已停，本轮不恢复；不建Flutter工程/CI/云任务，不购Mac、不开付费服务或Apple会员，不访问Apple账户/证书/私钥、不新增生产Secrets，不签名/上传/发布。241业务用例not_run，20外部缺口和3合同缺口保留。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-18｜M0-10 测试设计与M1–M6依赖修正

- 负责人“开始下一步吧”启动本轮，沿用委托助手验收及检查/审查通过后普通合并指令，仅当前测试/依赖准备设计。实时基准PR #23已合并`b7309f22e539f0ed290f40e571dcc6a3dc4729d1`，独立分支`docs/m0-10-test-design`；M0-09的23/23与37静态检查作为历史证据，不冒称本轮业务重跑。
- [M0-10入口](docs/reviews/M0-10/README.md)：241条六层计划用例、35扩展REQ与100D路线、18旧用例对应、57节点/191依赖、7阶段门禁、8类计划环境与8项测法/待批阈值。所有业务用例not_run、实际证据和执行人空；35不是全项目分母，静态完整不当功能通过。当前：设计交付委托验收通过；业务用例全部not_run；实际检查/审查见[验证](docs/reviews/M0-10/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-10/FINAL_ACCEPTANCE.md)，精确提交另复验。
- 审查补充[依赖修正](docs/reviews/M0-10/DEPENDENCY_CORRECTIONS.md)：responses基础未来phase60→40以落实既有M2响应，真实双方完成/评价仍M4；原M0-08目录/证据字节不改，M0-14首批27不扩。M1私有文件/生命周期、M2审核/帖子举报、M3图片/评论会话举报、M4反馈/M6运营前置明确；无环不等于阶段就绪。
- 搜索全筛选、公告读写、处罚申诉3项新合同缺口保持open；M0-09的20外部缺口、6APP/14平台风险及G-IDENTITY/ADMIN/FORM/FILE/DATA/HISTORY/SCENE/REVIEW继续。M0-07用途期限和原D/SC/UIC/P级保留，D044保留分支B06不解除。不自批性能/设备/预算、权限或新阶段承诺。
- 没有运行环境/CI/工具安装、业务代码、SQL迁移、真实API/并发/设备/恢复、真实学生资料、采购或生产操作。先中文Draft，验收及检查后核对精确远端HEAD/base/文件/评论/检查，按授权普通Merge；不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-11/M1，下一项M0-11工程骨架与可复现基础构建须负责人单独启动。

<!-- M0_10_CURRENT_END -->

**以下为M0-09及更早历史正文，原字节保留。PR #23已实际合并；旧不启动M0-10仅约束当时，本轮已由负责人单独启动。其他产品/隐私/敏感权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-09 三环境、外部服务与授权清单

- 负责人“下一步吧”及后续“继续”启动本轮M0-09；沿用“你帮我验收了就行”的委托验收与检查/审查通过后普通合并指令，仅当前文档任务。实时基准PR #22已合并`dea76eefcc8d3043d73d6941b9f4429286a9b7c3`，独立分支`docs/m0-09-environments`。M0-08精确合并HEAD 20/20是历史证据，本轮不冒称重跑其模型测试。
- [M0-09入口](docs/reviews/M0-09/README.md)提供3个非运行环境profile、19项服务清单、12拟角色、9受控流向、20开放缺口、10类未报价费用模型、34书面场景与生产申请模板；46来源/35REQ保持。当前：设计交付委托验收通过；真实环境与服务尚未就绪，实际结果见[验证](docs/reviews/M0-09/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-09/FINAL_ACCEPTANCE.md)，精确提交及合并后另复验。
- 仅已授权GitHub仓库元数据/能力实际核验；其他账户、云/微信/Apple/Secrets不访问，人员/资源/价格未知保持null。秘密仅占位引用，未建VM/engine、Docker、三环境、真实服务或新CI；静态审计不等于网络/IAM/TLS/扫描/恢复通过。
- M0-07已批用途期限与原D/SC/UIC/P级、图片/历史证据保留；6APP/14平台风险、D044保留分支B06及真实身份/文件/专业条件继续有效。没有采购/新预算、真实数据收集、权限变更、生产访问/删除/迁移/部署或上线批准。
- 本轮先中文Draft，适用检查和委托设计验收通过后核对精确远端HEAD/base/实际文件范围、评论和检查，按既有授权普通Merge；文件实际数量以本轮发布清单为准，不复用M0-08的38文件单独授权。不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-10/M0-11/M1；下一项为M0-10测试设计与依赖修正。

<!-- M0_09_CURRENT_END -->

**以下为M0-08及更早历史正文，原字节保留。PR #22已实际合并；旧不启动M0-09仅约束当时，本轮已由负责人单独启动。其余产品、隐私、敏感权限和上线门禁继续有效。**

---

# 2026-10-18｜M0-08 数据模型设计交付委托验收通过

- 负责人“好，下一步吧”启动本轮M0-08，沿用“你帮我验收了就行”的委托验收及检查/审查通过后普通合并授权；仅当前任务。基准PR #21已实际合并`f3d228e14f151037c3d24a2d4c1d185103fbbbb0`，独立分支`docs/m0-08-data-model`。
- [M0-08入口](docs/reviews/M0-08/README.md)提供80个分期实体/558列、131外键、161项含临时CHECK的结构化行检查、27首批静态依赖、29事务合同，7分类/11表单、51API、35REQ及45条书面场景。64个合成目录/关系/容量检查已实际运行；完整最终检查及验收见[报告](docs/reviews/M0-08/VALIDATION_REPORT.md)和[最终验收](docs/reviews/M0-08/FINAL_ACCEPTANCE.md)，预验收20/20已实际通过，设计交付通过委托验收；精确最终HEAD另复验。
- M1私有files前置、公告/反馈任务归属、真实双方完成/互评、同帖/同会话/同申请人及正式占额明确；P2不落首批表。旧DATABASE_DESIGN原文/原图/历史证据和原D/SC/UIC/P级不改，M0-07已确认用途/期限及批准快照保留。
- 字典/迁移顺序为设计记法，未解析执行SQL、未建库/跑Alembic/真实并发/恢复/设备测试。6APP/14风险、D044保留分支B06、身份/文件/数据专业条件、敏感任务/MFA、G-FORM/G-SCENE/G-HISTORY/G-REVIEW不解除，不收真实材料、不自批敏感权限或上线。
- 本轮先中文Draft，经委托最终验收/适用检查后核对精确远端HEAD、base、文件、评论和检查，普通Merge，结果以GitHub回读为准。不自批独立GitHub APPROVE；完成本轮后停止，不启动M0-09/M1、真实删除、迁移、采购或部署。

<!-- M0_08_CURRENT_END -->

**以下为M0-07及更早历史正文，原字节保留。PR #21已合并；旧M0-07待PR或不启动M0-08只描述原时点，本轮由负责人单独启动。其余政策/隐私/权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-07 用途与期限已确认，设计交付委托验收通过

- 负责人“继续下一步吧”启动本轮，继而明确“确认 POL-01～08，按方案继续验收与合并”。[批准原文/精确方案快照与哈希](docs/reviews/M0-07/evidence/owner_policy_approval.json)单列，政策批准不推定真实资料收集、专业核验或生产操作授权。
- 基准PR #20已合并`08d421890bd9161faa66856f0263b9a38ff685f2`；独立分支`docs/m0-07-data-lifecycle`。[M0-07入口](docs/reviews/M0-07/README.md)交付25类数据、12类期限、8项已确认政策、12项文件规则、40条书面走查与58个合成模型检查；来源49项、35REQ不改，实际最终验收见[阶段出口](docs/reviews/M0-07/STAGE_EXIT_REPORT.md)。
- 设计交付已通过委托助手最终验收，确认后预验收18/18；确认前记录按历史保留，当前HEAD另复验。中文Draft PR经检查/审查通过后核对精确远端HEAD、base、文件、评论和检查，再按明确授权普通Merge；实际结果以GitHub回读为准，不自批独立GitHub APPROVE。
- G-DATA的负责人用途/期限前置已满足，主体/处理依据/告知/专业与未成年人核验、服务/身份仍待齐备，不收真实证明。D044保留分支与Apple张力B06仍open；6APP/14风险及G-HISTORY/G-REVIEW、敏感任务/MFA、M1私有文件前置不解除。原D/SC/UIC/P级、原图与历史证据保留。
- 完成本轮最终审查与合并后停止，不自动启动M0-08/M1、真实删除、迁移、采购或部署；文档/合成检查不作为API、文件扫描、设备、数据库恢复或上线通过。

<!-- M0_07_CURRENT_END -->

**以下为PR #20基准及更早历史正文，原字节保留。PR #20已实际合并；本轮M0-07已获单独启动和用途/期限确认，其他门禁按当前证据保留。**

---

# 2026-10-18｜M0-06 API、DTO与业务状态合同

- “好，继续下一步吧”授权本轮M0-06，沿用“你帮我验收了就行”的委托审查；随后“没合并的就帮我合并了吧”明确授权审查/适用检查通过后的普通PR合并。独立分支`docs/m0-06-api-contracts`，main基准`6e2dfae5b1ecd5cf05c7541d7087c8ab1cdb1091`。
- PR #19已在精确HEAD复验13/13、核对无评论/review/thread/check-run后按授权普通Merge，M0-05已进入main；原独立人工review仍未发生。旧“不合并/不启动M0-06”仅为历史停止点；本轮不篡改旧证据。
- [M0-06入口](docs/reviews/M0-06/README.md)提供51个HTTP操作、68个封闭schema、WS stored确认/补拉、23条状态事件约束与40条书面场景。70个合成正例通过、47个负例被拒绝；设计交付已通过委托助手验收，17/17组预验收检查通过。schema/示例校验不代表API/权限/数据库并发已实现或通过。[验收记录](docs/reviews/M0-06/evidence/acceptance_record.json)。
- 明确8类实施门禁：登录提供方、敏感审批/MFA、未定分类字段、文件传输/检测、数据用途/期限、请求预览/历史、场景资格/代申请、匿名评价投影。6APP仍待批、14风险open；D/35REQ/SC/UIC/P级、原图和历史证据保留。
- 本轮先Draft，助手受托验收及检查通过后，核对精确远端HEAD/评论/检查并按已获授权普通Merge；结果以GitHub回读为准，不预先宣称合并。独立人工review、M0整体、运行/设备/上线分别记录，无GitHub自批APPROVE。
- 本轮完成后停止，不自动启动M0-07/M1、Flutter业务、迁移或部署；下一项为M0-07数据政策/文件/生命周期设计。

<!-- M0_06_CURRENT_END -->

**以下为M0-05及更早时点历史原文，原字节保留。PR #19待合并/不得合并及不得启动M0-06已由本轮明确授权与实际合并更新；其他产品、敏感权限、平台、数据及上线门禁继续有效。**

---

# 2026-10-18｜M0-05身份、匿名与敏感权限设计

- 负责人“好的，你执行下一步吧”授权本轮，随后“你帮我验收了就行”明确委托助手验收；独立分支`docs/m0-05-permission-matrix`，实时main基准`758589ed7768f93ccbc4390f3a613bd97bb108ef`。PR #17/#18均已合并，M0-03设计为accepted_by_delegated_assistant；原素材/横幅和图标暂选不变。
- [M0-05入口](docs/reviews/M0-05/README.md)交付14种逻辑身份/上下文角色、40条权限规则、单帖/单会话匿名标识范围、敏感字段/任务/MFA/撤权规则和67条书面场景。实际检查与委托验收见该入口；不将文档走查记为后端越权测试。
- 本轮M0-05设计交付已通过委托助手验收（accepted_by_delegated_assistant），验收者Codex助手；独立人工review仍not_reviewed。[验收记录](docs/reviews/M0-05/evidence/acceptance_record.json)绑定实际检查与开放实施门禁。M0-04前置资料已核对适用，原独立人验/未运行项不篡改；会话三个候选数值不定稿。
- APP-DEC-01～06仍待批、14风险open。敏感调阅/追溯/赋权/解冻无实际审批配置则拒绝；具体请求/历史/代申请/匿名聚合与数据政策仍留后续合同，不借文档批准缺失的权限。
- 本轮交付独立Draft PR，任务启动及委托验收不推定合并授权；不自批GitHub APPROVE、不修改main、不强推、不自动启动M0-06/07、M1或Flutter业务/数据库迁移/部署。D/35子REQ/SC/UIC/P级及原图/历史证据保留。

<!-- M0_05_CURRENT_END -->

**以下为PR #18及更早时点历史正文，按原字节保留。旧“不启动M0-05”已由本轮明确授权更新；旧PR待合并或M0-03未通过只表示原时点。其他产品/敏感权限/平台/数据/上线门禁继续有效。**

---

# 2026-10-17｜M0-03 补充设计确认与合并授权

负责人针对“补充设计确认”和“PR #18 审查/合并”明确指令：“好，帮我把这两项做了吧。”本轮据此完成首页横幅的委托助手设计验收（accepted_by_delegated_assistant），App图标仍为用户暂定，不推断最终冻结或独立人工逐项批准。[审查/范围与合并停止条件](docs/reviews/M0-03-ACCEPTANCE/CLOSEOUT_REVIEW.md)、[本轮授权和审查记录](docs/reviews/M0-03-ACCEPTANCE/evidence/closeout/review_record.json)。

PR #18已获检查通过后的明确合并授权，按精确审查HEAD普通Merge；此新授权替代下方旧“保持Draft/不得合并PR18”要求，实际执行结果以[GitHub PR18](https://github.com/wz901943-cmyk/campus-square/pull/18)回读为准，不提前声称已合并。横幅源PNG/提示词、47素材、38参考图和历史验收均保留；最新设计确认见横幅manifest及本轮记录。

本轮结束后停止：M0-03原设计阶段验收保留，6APP待决/14风险及M0整体/运行设备/上线门禁不变，不启动M0-05/M1/Flutter业务开发。

以下为本轮前历史正文，原始字节保留。旧待确认/未合并/禁止合并仅约束各自时点；当前以本轮明确授权和实时PR事实为准。

---

# 2026-10-17｜M0-03 App 图标用户暂选补充

- 负责人查看圆角效果后明确：“可以，暂定这个了，是不是要写进M0-03”。当前暂选「右下探头兔」：奶白兔头、浅杏底、暖灰五官，折耳、斜向构图与简约纸片质感；状态仅为 user_provisionally_selected，非最终冻结。
- [图标及来源](docs/design/app-icon/v0-provisional/README.md)保存方形设计源图、圆角效果 PNG、实际提示词和 SHA-256；[M0-03 补充记录](docs/reviews/M0-03-ACCEPTANCE/APP_ICON_ADDENDUM.md)说明确认范围。圆角图是 AI 编辑预览；正式平台尺寸、蒙版、安全区与设备效果留待实施时导出验证。
- 原47素材、38原图、历史验收与 UIC-P01～03/D/SC/P 级保持；不引入专属吉祥物或互动功能。M0-03 原设计阶段委托验收结论保留，6 APP 待决与14风险仍开。本轮仅更新既有 PR #18 的设计记录，保持 Draft/未合并，不启动后续实施。

<!-- M0_03_APP_ICON_PROVISIONAL_END -->

以下为本次图标暂选补充前的历史正文，按原始字节保留；旧“本轮”检查与验收对应各自时点。

---

# 2026-10-17｜M0-03设计阶段委托验收通过

- 负责人再次明确委托“M0-03你帮我验收了吧”。助手复查后给出**M0-03设计阶段 accepted_by_delegated_assistant**，见[最终验收报告](docs/reviews/M0-03-ACCEPTANCE/FINAL_ACCEPTANCE.md)和[验收记录](docs/reviews/M0-03-ACCEPTANCE/evidence/final_acceptance.json)。不是独立人工review或上线验收。
- 原素材缺口已用46个独立图标和1张已认可示例的普通背包白兔补齐，共47张透明PNG；[素材清单](docs/design/assets/v1/manifest.json)逐项绑定用途、来源、哈希和实际提示词。来源为负责人ChatGPT声明及后续明确AI编辑授权，不打包未知字体/第三方素材库。
- 38张原图及历史证据不改，36图最终确认保留；两主题各18角色、23参数与32色对结论保留。其余整页场景插画为参考，后续用到时再登记独立文件，不将全量装饰抠图或未来真机验证加作本阶段门槛。
- UIC-P01～03原批准、D/SC/P级不回退，6APP待决和14风险仍开。M0-04 PR #17已合并；M0整体、M0-04独立人验和上线不因此通过。
- 本轮在`docs/m0-03-acceptance`更新PR #18，保持Draft/未合并；不推送main、不强推、不启动M0-05/M1/Flutter业务开发。实际HEAD及PR状态以GitHub回读为准。

<!-- M0_03_FINAL_ACCEPTANCE_CURRENT_END -->

**以下保留本轮补齐素材前及更早的历史原文，原字节不变。旧“素材缺失/完整阶段未通过”描述当时；本轮47素材和最终委托验收结论以上节及所链证据为准，其余产品/隐私/平台/上线边界继续保留。**

---

# 2026-10-17｜M0-03委托验收最新状态

- 负责人“你帮我验收了吧”授权本轮受托审查，随后明确这批图使用“ChatGPT 图片生成”。[验收报告](docs/reviews/M0-03-ACCEPTANCE/README.md)及[机器记录](docs/reviews/M0-03-ACCEPTANCE/evidence/acceptance_record.json)为当前叠加结论。
- **设计规范及M0-03C具体视觉参数通过委托设计审查；完整M0-03仍未通过，待独立可复用插画/图标及对应来源用途记录补齐。** 接受两主题各18角色、23参数及指定配色数学结果，不把整页图当生产素材，不追加真机/独立人工通过。
- 36图原最终确认、38图/源文件/历史记录与D/SC/P级不改；UIC-P01～03原批准保留，6项APP待决与14风险仍开。新查看9图，全部38图做文件完整性复查，不冒称本轮逐图全量视觉验收。
- 当前main基准`6c8f401ce9a3282e1e3dc1e9d9988cab7d648f64`，M0-04 PR #17已合并。本轮独立分支`docs/m0-03-acceptance`，交付Draft PR；不自动合并或启动M0-05/M1/客户端开发。
- 本次验收者为Codex助手；不是独立人工review，也不是负责人逐数值亲自确认。原候选/旧not_reviewed字段按当时保留，当前设计结论以本轮哈希绑定记录为准。

<!-- M0_03_ACCEPTANCE_CURRENT_END -->

**以下为基准main及更早时点的历史原文，原字节保留。旧“生成工具未知/参数未审查”由上方新来源与委托结论补充；完整阶段缺口及其他批准边界没有自动解除。**

---

# 2026-10-17｜M0-04技术版本与基础参数准备

- 最新核验基准main为`c6b03d4a213ec7a994672ce668189a6510178e47`，PR #16已合并；负责人“好，下一步吧”及“继续”授权本轮M0-04，独立分支`docs/m0-04-technical-baseline`。
- [M0-04入口](docs/reviews/M0-04/README.md)：版本与锁定选择、依赖冲突修正、37项候选参数、单校设计schema、实际兼容/中文检索探针。28个配置负例与6个SQL查询通过；失败及受限条件单列，不冒充业务、设备、完整性能或上线通过。
- 本轮普通工程选择有记录；字段/会话/幂等等数值是有单位/用途/来源的候选，涉及身份/数据/业务的合同仍待后续审查。APP-DEC-01～06仍待批，14风险open，UIC-P01～03原批准不回退；完整M0-03仍未验收。
- Flutter SDK/Dart配对、Android/iOS及Linux Redis/Celery实际兼容未运行；中文trgm优化候选未选，基础参数化ILIKE与Windows Selector异步探针通过。[真实结果与限制](docs/reviews/M0-04/VALIDATION_REPORT.md)。
- 本任务人工验收仍not_reviewed、人员/时刻/证据空。交付独立Draft PR；当前阶段启动授权不被解释为新PR合并批准，不自批、不修改main。实际PR/HEAD以GitHub回读为准。
- 没有业务工程、业务迁移、Flutter/HarmonyOS开发、真实服务采购/生产访问/部署；探针仅仓库外隔离合成数据。完成交付后停止，不自动启动M0-05/M1。

<!-- M0_04_CURRENT_END -->

**以下为PR #16及更早时点的历史记录，原字节保留。旧“M0-04未启动”及旧任务停止文字仅描述当时；本轮M0-04已获单独启动授权，其他产品/视觉/素材/平台/人验门禁不因此改变。**

---

# 2026-10-17｜PR #9 合并后权威状态同步

- GitHub 实时核验（UTC 2026-10-17T02:03:52.576Z）：**[PR #9](https://github.com/wz901943-cmyk/campus-square/pull/9) 已 closed / merged，目标 main**；北京时间 2026-10-17 09:53:49 合并。普通 Merge 提交及本轮基准 main HEAD 均为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`；这是观察/生成基准，最终交付提交以新 PR 的实际 HEAD 为准。
- 本轮仅进行文档治理、状态同步和知识包刷新，独立分支 `docs/post-pr9-status-sync`，交付新 Draft PR，人工验收 `not_reviewed`。PR #9 的历史 Open / Draft / 未合并、旧 main `16c060f7b626d6d8a78d030742943c9a9ed145a4` 均按原时点保留，不能覆盖本节；本轮新 PR 的待审状态不指 PR #9。
- PR #9 文档验证不等于业务代码、Flutter 客户端、真机/性能、部署或上架测试通过。M0-03 与任何后续任务仍须单独授权；本轮不批准、不合并、不改 Ready、不开发客户端。
- Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发；FastAPI 与既有架构不变。M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 `pending_user_approval`，SC-04 替代未批准，14 项风险门禁仍 open。D001–D100、七类/五栏、P0/P1/P2、奶油手绘 UI、黄色卫衣白兔局部插画不变。
- 双父、文件范围、检查、局限与独立活动证据见 [本轮同步记录](docs/sync/POST_PR9_STATUS_SYNC_20261017.md)。知识包由原脚本真实生成，时间/HEAD/18 源哈希分别核验；未上传或替换 ChatGPT 外部附件。

**以下各“当前”、旧 main 和待审措辞均为原交付时点历史记录；原需求/设计约束仍有效。本节新增事实优先于下方旧状态，不回填旧机器证据，也不推断 PR #9 的独立人工验收或业务验收。**

# 2026-10-17｜PR #8 后当前项目状态

- 本轮核验的 **main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6 已合并 `b11817290ed7d665cea0a676fcaca0a29582a9de`，PR #7 已合并 `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`，PR #8 已合并 `16c060f7b626d6d8a78d030742943c9a9ed145a4`。这是本轮分支起点/观察基准，不冒充本分支最终提交。
- **CR-APP-001 迁移影响评估已获项目负责人接受（accepted），PR #6 合并已获其明确授权并完成。** GitHub 原生 APPROVE review 因作者不能批准自己的 PR 而未创建；现有 review 列表为空，不声称有独立 reviewer approval。依据为负责人本次指令与已合并的合并后状态记录，原消息精确时刻/永久链接仍未知。
- 当前客户端方向：**Flutter + Dart，首期 Android 与 iOS；HarmonyOS 为后续第三客户端适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL/Redis/对象存储及既定产品不变。原微信小程序技术文字只属历史基线，不是当前实施指令。
- M0-02 accepted / PR #5 merged；SC-01～SC-06 approved，35 条稳定子 REQ，原14候选 11 P1 / 3 P2 / 0 pending。APP-DEC-01～06 全部 `pending_user_approval`；SC-04 小程序码替代未批准，B01–B07、R08–R14 全部 14 项风险门禁仍 open。D001–D100、P0/P1/P2、七类/五栏、奶油手绘 UI 与黄色卫衣白兔局部插画保持原约束。
- 本次仅为 **PR #8 后全局状态一致性审查与必要文档修复**，独立分支和新 Draft PR 待负责人审查；本任务人工验收 `not_reviewed`，不授权批准、合并或改为 Ready。M0-03、Flutter/HarmonyOS 工程、业务实现、业务/真机/性能测试、迁移和部署均未启动；已合并文档不等于客户端实现或测试通过。
- 本轮状态、逐条 A/B/C/D 分类、检查及局限见 [全局审查记录](docs/reviews/CR-APP-001/POST_PR8_STATE_AUDIT.md) 与 [当前机器状态](docs/reviews/CR-APP-001/evidence/post_pr8_audit/current_state.json)。知识包必须用既有生成器重建，并核对 18 源正文/哈希；源中冻结设计和历史记录按原时点阅读，不以覆盖说明代替生成。

**下方是各早期交付时点的记录。旧标题中的“当前”、PR #6/#7/#8 待合并/待审及旧 main SHA 仅描述当时，不覆盖本节；仍有效的需求与工程约束继续保留。PR #7 的“后续状态同步 PR”即已合并的 PR #7，本轮新 Draft PR 是另一独立交付。**

# 2026-10-17｜PR #6 合并后当前权威状态

> 本节是后于下方历史记录追加的当前状态覆盖层。遇到冲突时，以本节及最新合并的 main 为准；旧记录保留用于审计，不得把历史快照当成当前状态。

- **PR #6（CR-APP-001）已合并。** GitHub 合并时间：2026-10-17T00:36:58Z；普通 Merge 提交：[`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。合并提交第一父节点为原 main `428dd210df0db06ce7f272b3194b8dfb66925d88`，第二父节点为已审查 PR HEAD `203c5462071f643ab4e5950ddf63757acb145bae`；本次合并覆盖 63 个文件。
- 项目负责人于 2026-10-17 已审阅并接受该迁移影响评估，且明确授权合并；**当前项目方人工接受状态为 accepted**。GitHub 没有独立 APPROVE review：GitHub 拒绝 PR 作者批准自己的 PR（HTTP 422），因此不得声称存在独立 reviewer approval。
- 下方历史记录中关于 PR #6 的 `Open / Draft / 未合并`、该评估的 `not_reviewed` 以及“等待负责人最终审查”的表述，均保留为合并前时点记录，**不再代表当前 PR #6 状态**。其它关于客户端实现、业务测试、设备/性能测试、部署或上架验收的 `not_run` / `not_reviewed` 状态仍然适用。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁仍为 open。M0-02 仍 accepted，PR #5 仍 merged；D001–D100、35 条稳定子 REQ 与既有优先级不因 PR #6 合并而改变。
- PR #6 交付的是文档、迁移影响评估与治理证据，**不代表已实现或验收 Flutter 客户端**。没有启动 M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移或部署。
- 当前后续状态同步工作仅更新文档权威状态；其独立 PR 将保持 Draft / 未合并，等待项目负责人审查。本次授权不包含批准或合并该后续 PR，也不授权启动客户端开发。

---

# APP-DEC-07｜HarmonyOS 后续适配决策补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认：**Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。** HarmonyOS 不属于当前 Android/iOS 首期实施范围；后续启动须另建实施任务、技术评估、测试和人工验收。[APP-DEC-07 登记](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md)；批准来源为本次用户明确指令，精确时刻/原消息永久链接未知留空。

本次仅登记与文档同步，不重做下方已完成的 reconcile，不修改 D001–D100 或 Android/iOS 迁移结论。APP-DEC-01～06 仍全部 pending_user_approval；本决策不授予任何客户端开发、M0-03、PR #6 合并或人工验收权限。下方整合记录按其原时点保留；本补充只追加平台规划及客户端无关的架构约束。

# CR-APP-001-RECONCILE｜当前整合状态

本轮仅将最新main通过普通Git Merge整合到既有PR #6分支并复验。核验main：`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6起点：`09f32148f396d763fb0762848127c94164709c23`。当前事实以本节及[整合记录](docs/reviews/CR-APP-001/RECONCILE_REPORT.md)为准。

- **M0-02 accepted，PR #5 merged**（GitHub实际合并时间2026-10-16T14:09:56Z）；SC-01～SC-06均approved，35条稳定子REQ，原14候选11 P1 / 3 P2 / 0 pending。原始产品批准、后来文档人验及PR合并分别有证据；业务实现not_started、业务测试not_run不变。原消息精确时刻未知仍null。
- 用户已确认 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七类/五栏、奶油手绘UI、黄色卫衣白兔局部插画及P0/P1/P2和M0–M6治理保留。原小程序技术原文属于冻结历史，不覆盖已确认方向。
- **APP-DEC-01～06全部pending_user_approval**；SC-04小程序码替代未批准，原三分享P1及M2/M3/M6分期不回退。当前评估人工验收not_reviewed，评审人/时刻/证据null；[待决与风险门禁](docs/reviews/CR-APP-001/PENDING_DECISIONS.md)。
- 本轮首次适用检查已实际27/27组、43/43隔离负例、18/18知识源一致；最终暂存和最终HEAD另完整复验，结果及失败单独留证。旧16/16仅为旧交付或本次旧基线复测，不能代表整合后的验证结果。18份权威源整合后使用原生成器刷新知识包，生成HEAD不当最终提交。
- PR #6继续Open / Draft / 未合并；仅授权将main整合进本分支，不授权将PR #6合并进main或改为Ready。合并/后续任务/业务实现/云资源/数据库迁移/发布均不在授权内。完成后停止，等用户最终人工审查。

---

以下来自各固定提交的历史记录，旧not_reviewed/open/未导入等仅指当时；不得覆盖上方当前M0-02 accepted与PR #5 merged事实。

# CR-APP-001 当前平台决定与任务边界

2026-10-16 当前受控变更层：用户已确认目标客户端为 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七分类、五栏导航、奶油手绘UI及黄色卫衣白兔局部插画、P0/P1与P2边界、M0–M6治理继续保留。原微信小程序文本按冻结历史/待修订设计阅读，不得覆盖此明确方向。具体登录/推送/分享替代尚待决定，合规上线未验证。

[CR-APP-001独立评估](docs/reviews/CR-APP-001/README.md)是当前唯一授权任务；不创建Flutter工程、不写业务代码、不启动M0-03及以后、不合并PR或部署。PR #5的SC-01～SC-06产品范围已approved，但open/draft/未合并、M0-02最终人验not_reviewed；SC-04小程序码替代局部待批，其他批准不得回退。其历史日期/URL未知保留null。

以下保留原文及当时状态；当前方向和已核实的后来事件以上述CR层为准。

---

# 校园信息广场｜稳定项目背景

**状态：V1.0 设计冻结；已创建私有 GitHub 仓库，业务实现尚未开始。**
本文件是 ChatGPT、Codex 和 GitHub 的稳定恢复入口。具体决策以 docs/requirements/DECISION_MATRIX.md 与 SOURCE_EVIDENCE.md、正式 PRD 和有效审批单为准。

## 产品定位
- 服务“本校”在校学生及经认证校友的独立运营微信小程序，学校名称待配置；不得暗示校方授权。
- 发布、浏览、搜索、联系与互动；提供失物招领、基础活动报名。
- 不代收代付或托管交易资金，不擅自增加商业化。
- 第100项选择 C：冻结 V1.0、受控变更、M0–M6 分阶段交付。

## 固定七个一级分类（顺序不可随意更改）
1. 校园跑腿
2. 闲置交易
3. 拼车出行
4. 代购拼单
5. 搭子组队
6. 其他求助
7. 校园生活

综合为筛选标签，不是第八类。失物招领归属“其他求助”，活动报名归“搭子组队”，两者可设置独立快捷入口。不添加表白墙等额外一级分类。

## V1.0 视觉方向（基准已确认，完整规范初稿待最终确认）
- 温暖治愈的奶油白、浅杏、柔和橙、浅蓝、嫩绿、深棕手绘描边；大圆角卡片与简笔画图标。
- 黄色卫衣白色兔子主要出现在欢迎横幅等局部插画；不是独立吉祥物功能。
- 首页：欢迎横幅、搜索、可折叠平台公告、失物招领/活动报名快捷入口、综合+七分类横向滚动导航、单列差异化信息流。
- 底栏：广场｜关注｜发布｜消息｜我的。移除搜索框旁重复消息入口，公告区区分平台公告和有来源的校园信息。
- 以独立组件/令牌/素材实现，不把完整效果图当背景；支持系统字体、深浅主题。详见 docs/design/UI_DESIGN_SYSTEM.md。V2 图片设计稿属于待验收迭代。

## 发布表单设计（初稿，待确认）
- 用户提供《校园信息广场 V1.0 · 发布表单公共规范》，见 docs/design/PUBLISH_FORM_COMMON_SPEC.md；涵盖公共字段、七分类动态表单、身份与匿名、审核、幂等、完成/过期和错误提示。
- 目前为**设计初稿，待确认**，不能把其中尚待确认的详细实现安排写为已冻结需求；与已有 D001–D100 或已确认分类规则冲突时，先提出差异并征得用户批准。

## 首版范围、技术与阶段
- 首版必须完成 P0/P1；P2 延期。P0 包括匿名隔离、权限、内容安全、隐私、审核及合规门禁；P1 包括微信登录和认证、七分类内容、搜索、评论、基础私信及通知、主页互动、失物招领、基础活动报名和必要后台。
- 微信原生小程序 + FastAPI + Vue 3，PostgreSQL/Redis/对象存储按阶段引入，模块化 Monorepo。
- M0 工程准备；M1 登录认证；M2 信息广场；M3 社交消息；M4 场景管理；M5 集成测试上线准备；M6 合规后试运行。
- 当前仅有仓库和文档，尚没有业务代码/功能测试/发布。

## 来源与协作
GitHub 仓库经审批合并后的代码、文档与实际测试为权威事实；ChatGPT 项目附件是静态副本。Codex 读取根目录 AGENTS.md 和 HANDOFF.md。重大范围、权限或生产操作均遵守受控变更与授权。


---

## 来源：DECISION_LOG.md

# 2026-10-18｜M0-11 云端 iOS 模拟器构建补证

当前工程范围验收：engineering_scope_accepted_ios_simulator_build_verified。负责人按指导在Codemagic手动运行一次构建，随后提供结果/命令/SDK/机器日志截图与Runner.app.zip。构建输入为PR #26原提交f76f30f0ebe374545dbfde3ef8c22a3c219f3241；Flutter3.47.5/Dart3.13.4、Xcode26.6（17F113）、CocoaPods1.16.2，实际命令flutter build ios --debug --simulator成功。下载ZIP完整性及x86_64/arm64的iOSSimulator目标已实际核验。[补证与证据边界](docs/reviews/M0-11/CLOUD_IOS_BUILD.md)。

本次仅同步文档和脱敏结构化证据，不改工程代码/锁，不把原提交的编译称为更新后文档HEAD重建。完整原始日志、云端framework/engine精确提交、macOS完整版本及云端锁前后对比仍缺；模拟器启动、设备目标编译、真机、分发签名与TestFlight未验证。工程范围通过不等于M0整体或上线批准；241业务用例not_run，20外部缺口/3合同缺口/14风险及原APP待决继续保留。

本轮授权是更新并复验中文Draft PR #26，保持Draft、不合并、不改Ready，不进入M0-12～15/M1，不另触发云构建，不访问Apple/签名/付费/生产。独立人工review仍not_reviewed，不提交GitHub自批APPROVE。原202文件发布时的pending状态和32条运行记录为历史事实，以下原文保留。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 2026-10-18｜M0-11 本机工程骨架与可复现基础构建

负责人“好，开始下一步吧”启动M0-11，并选择“本机隔离搭建（推荐）”。基准main为已合并PR #25的5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。[本轮入口](docs/reviews/M0-11/README.md)与[验收状态](docs/reviews/M0-11/ACCEPTANCE.md)。本轮新授权替代下方旧“不启动M0-11/不建工程”的当时限制。

已建立Flutter Android/iOS空壳、Vue3管理端、FastAPI技术健康入口和worker包边界及真实依赖锁。Windows后端6项、Flutter分析/1项渲染、管理端构建与HTTP、Android debug APK及干净目录复现有实际成功证据；两个本机独立Linux引擎各6项基础用例、HTTP、Redis/Celery prefork合成闭环和双向隔离通过，探针/合成卷清理，引擎已停止。无M1业务、SQL迁移、CI、生产或真实学生数据。

仅本机工程交付具备证据，local_scope_ready_ios_native_build_pending；iOS尚无macOS/Xcode原生编译、签名和真机证据。Flutter3.47.5/Dart3.13.4实际配对锁定不批准最低OS/设备/iPad正式支持或性能预算。仅APP-DEC-05构建资源方向获批，其他APP待决、20外部缺口/3合同缺口/14风险及241业务用例not_run保持。本轮不自动接入云构建、采购、Apple账户、签名或发布，不进入M0-12～15/M1，不自批独立人工review或整体阶段验收；中文Draft交付实际状态以GitHub回读为准。

<!-- M0_11_CURRENT_END -->

以下为本轮前历史正文，保留原始字节。旧Draft/不合并/未启动只描述各自时点；原产品、隐私和审批约束继续有效。

---

# 2026-10-18｜APP-DEC-05 云端 iOS 构建方向受控登记

负责人已确认：iOS优先云端macOS + Xcode，Windows主要Flutter开发，优先现有iPhone真机测试；现有iPad作适用兼容验证，不自动扩大V1.0正式支持；实体Mac仅必要时备选，无当前采购计划。**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。**

基准main 9d8a0da94077c7423efd05ab311cd48669b21ece（PR #24已合并）。[登记与比较](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/README.md)、[原文与分项状态](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/owner_direction.json)、[最低成本路线](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/LOW_COST_PLAN.md)。供应商只为候选，最低OS、完整设备矩阵/iPad正式支持、性能及预算未定；APP-DEC-01/02/03/04/06待批，07原规划不变。D/SC/P级、匿名权限、数据政策与14风险保留。

仅文档/官方资料核验，分支docs/app-dec-05-cloud-ios-build交付中文Draft PR，human_acceptance=not_reviewed。最新指令不授权合并或改Ready，替代旧任务自动合并惯例；完成后停止。M0-11只读后已停，本轮不恢复；不建Flutter工程/CI/云任务，不购Mac、不开付费服务或Apple会员，不访问Apple账户/证书/私钥、不新增生产Secrets，不签名/上传/发布。241业务用例not_run，20外部缺口和3合同缺口保留。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-17｜M0-03 补充设计确认与合并授权

负责人针对“补充设计确认”和“PR #18 审查/合并”明确指令：“好，帮我把这两项做了吧。”本轮据此完成首页横幅的委托助手设计验收（accepted_by_delegated_assistant），App图标仍为用户暂定，不推断最终冻结或独立人工逐项批准。[审查/范围与合并停止条件](docs/reviews/M0-03-ACCEPTANCE/CLOSEOUT_REVIEW.md)、[本轮授权和审查记录](docs/reviews/M0-03-ACCEPTANCE/evidence/closeout/review_record.json)。

PR #18已获检查通过后的明确合并授权，按精确审查HEAD普通Merge；此新授权替代下方旧“保持Draft/不得合并PR18”要求，实际执行结果以[GitHub PR18](https://github.com/wz901943-cmyk/campus-square/pull/18)回读为准，不提前声称已合并。横幅源PNG/提示词、47素材、38参考图和历史验收均保留；最新设计确认见横幅manifest及本轮记录。

本轮结束后停止：M0-03原设计阶段验收保留，6APP待决/14风险及M0整体/运行设备/上线门禁不变，不启动M0-05/M1/Flutter业务开发。

以下为本轮前历史正文，原始字节保留。旧待确认/未合并/禁止合并仅约束各自时点；当前以本轮明确授权和实时PR事实为准。

---

# 2026-10-17｜M0-03 App 图标用户暂选补充

- 负责人查看圆角效果后明确：“可以，暂定这个了，是不是要写进M0-03”。当前暂选「右下探头兔」：奶白兔头、浅杏底、暖灰五官，折耳、斜向构图与简约纸片质感；状态仅为 user_provisionally_selected，非最终冻结。
- [图标及来源](docs/design/app-icon/v0-provisional/README.md)保存方形设计源图、圆角效果 PNG、实际提示词和 SHA-256；[M0-03 补充记录](docs/reviews/M0-03-ACCEPTANCE/APP_ICON_ADDENDUM.md)说明确认范围。圆角图是 AI 编辑预览；正式平台尺寸、蒙版、安全区与设备效果留待实施时导出验证。
- 原47素材、38原图、历史验收与 UIC-P01～03/D/SC/P 级保持；不引入专属吉祥物或互动功能。M0-03 原设计阶段委托验收结论保留，6 APP 待决与14风险仍开。本轮仅更新既有 PR #18 的设计记录，保持 Draft/未合并，不启动后续实施。

<!-- M0_03_APP_ICON_PROVISIONAL_END -->

以下为本次图标暂选补充前的历史正文，按原始字节保留；旧“本轮”检查与验收对应各自时点。

---

# 2026-10-17｜M0-03设计阶段委托验收通过

- 负责人再次明确委托“M0-03你帮我验收了吧”。助手复查后给出**M0-03设计阶段 accepted_by_delegated_assistant**，见[最终验收报告](docs/reviews/M0-03-ACCEPTANCE/FINAL_ACCEPTANCE.md)和[验收记录](docs/reviews/M0-03-ACCEPTANCE/evidence/final_acceptance.json)。不是独立人工review或上线验收。
- 原素材缺口已用46个独立图标和1张已认可示例的普通背包白兔补齐，共47张透明PNG；[素材清单](docs/design/assets/v1/manifest.json)逐项绑定用途、来源、哈希和实际提示词。来源为负责人ChatGPT声明及后续明确AI编辑授权，不打包未知字体/第三方素材库。
- 38张原图及历史证据不改，36图最终确认保留；两主题各18角色、23参数与32色对结论保留。其余整页场景插画为参考，后续用到时再登记独立文件，不将全量装饰抠图或未来真机验证加作本阶段门槛。
- UIC-P01～03原批准、D/SC/P级不回退，6APP待决和14风险仍开。M0-04 PR #17已合并；M0整体、M0-04独立人验和上线不因此通过。
- 本轮在`docs/m0-03-acceptance`更新PR #18，保持Draft/未合并；不推送main、不强推、不启动M0-05/M1/Flutter业务开发。实际HEAD及PR状态以GitHub回读为准。

<!-- M0_03_FINAL_ACCEPTANCE_CURRENT_END -->

**以下保留本轮补齐素材前及更早的历史原文，原字节不变。旧“素材缺失/完整阶段未通过”描述当时；本轮47素材和最终委托验收结论以上节及所链证据为准，其余产品/隐私/平台/上线边界继续保留。**

---

# 2026-10-17｜M0-03委托验收最新状态

- 负责人“你帮我验收了吧”授权本轮受托审查，随后明确这批图使用“ChatGPT 图片生成”。[验收报告](docs/reviews/M0-03-ACCEPTANCE/README.md)及[机器记录](docs/reviews/M0-03-ACCEPTANCE/evidence/acceptance_record.json)为当前叠加结论。
- **设计规范及M0-03C具体视觉参数通过委托设计审查；完整M0-03仍未通过，待独立可复用插画/图标及对应来源用途记录补齐。** 接受两主题各18角色、23参数及指定配色数学结果，不把整页图当生产素材，不追加真机/独立人工通过。
- 36图原最终确认、38图/源文件/历史记录与D/SC/P级不改；UIC-P01～03原批准保留，6项APP待决与14风险仍开。新查看9图，全部38图做文件完整性复查，不冒称本轮逐图全量视觉验收。
- 当前main基准`6c8f401ce9a3282e1e3dc1e9d9988cab7d648f64`，M0-04 PR #17已合并。本轮独立分支`docs/m0-03-acceptance`，交付Draft PR；不自动合并或启动M0-05/M1/客户端开发。
- 本次验收者为Codex助手；不是独立人工review，也不是负责人逐数值亲自确认。原候选/旧not_reviewed字段按当时保留，当前设计结论以本轮哈希绑定记录为准。

<!-- M0_03_ACCEPTANCE_CURRENT_END -->

**以下为基准main及更早时点的历史原文，原字节保留。旧“生成工具未知/参数未审查”由上方新来源与委托结论补充；完整阶段缺口及其他批准边界没有自动解除。**

---

# M0-04｜普通技术细化与候选参数登记（2026-10-17）

负责人“好，下一步吧”与“继续”授权M0-04技术准备。助手按D100登记普通非关键技术选择：Python3.13.16/uv0.13.1、FastAPI0.143.3/Pydantic2.14.1、SQLAlchemy2.1.5/psycopg3.3.6/Alembic1.20.0、PostgreSQL17.11、Node24.22.0/npm11.19.1/Vue3.5.44/TypeScript5.9.3；Celery5.6.3/Kombu5.6.2/redis-py6.4.0仅完成依赖/内存探针，真实Linux队列仍待验证。其他精确候选/性质见[技术台账](docs/reviews/M0-04/evidence/version_decisions.json)。这些是工程选择，不写成负责人产品批准。

中文检索采用已实测参数化ILIKE基线；中文trgm候选因本机字符分类探针失败未选。Windows异步psycopg需要显式Selector事件循环，产品服务器组合另测。37项数值/政策候选、来源、责任与下游门禁见[参数台账](docs/reviews/M0-04/evidence/parameter_register.json)。没有批准安全/数据政策、最低OS、分发/登录/推送、预算或任何APP-DEC。

UIC-P01～03、SC-01～06及APP-DEC-07既有批准保持；完整M0-03与M0-04人工验收未发生。本轮任务启动不自动批准PR合并或后续任务。下方历史来源/批准记录保持原字节。

---

# M0-03C｜UIC-P01～03三项产品规则明确批准（2026-10-17）

负责人在已提供具体方案/影响分析的三项问题下明确回复“批准上述三项方案”。批准对象为UIC-P01标题、UIC-P02固定话题、UIC-P03各场景人数/代申请；批准者仅记current_user。原消息精确时刻/永久链接未知，保持null，不冒充独立GitHub APPROVE review。[原始批准记录](docs/reviews/M0-03C/evidence/product_approval.json)、[原提案字节/哈希](docs/reviews/M0-03C/evidence/product_proposal_before_approval.txt)、[当前方案与影响](docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)。

| ID | 已批准内容 | 状态及后续责任 |
|---|---|---|
| UIC-P01 | 校园生活标题选填，其余六类及子场景必填；所有类别需有效正文 | approved；标题长度/计数及前后端错误合同M0-04/06另定，不沿用0/30示例 |
| UIC-P02 | 校园生活话题可空或单选：校园日常、校园美食、学习生活、校园风景、今日心情；无自由输入/新增标签/话题搜索推荐；不新增个人兴趣字典/编辑或高级主页能力 | approved；七类、原P级及匿名隔离不变；既有正式需求/后续P2不取消 |
| UIC-P03 | 拼车/活动/拼单总人数含发起人；拼车合格多人申请待确认不占额，确认整笔占额、不足整笔拒绝、成功取消释放；同行者不自动获账号/会话/评价资格；活动两模式保留，普通搭子与拼单人数仅作目标，不复用活动硬名额 | approved；本校资格、代授权/重复/取消、并发和API/数据合同M0-05/06/08细化，合同不具备前不实现相关分支；人数和商品份数分开 |

评价继续沿用SC-01/06已批准口径，不新增4.9平均分。原图、D001～100、SC-01～06、P0/P1/P2与历史记录保留；本次无新视觉验收或素材许可批准。APP-DEC-01～06仍pending_user_approval，14风险open；不授予完整M0-03验收、M0-04或Flutter/HarmonyOS/部署授权。

**下方旧标题/话题/人数待决描述仅表示原时点；本批准不回写旧来源或历史证据。**

---

# UI-REF-FINAL-20261017｜36张 UI 参考图最终确认登记

- 确认对象：本次用户指定 `picture.zip` 中全部36张 UI 原图，逐图 `UI-REF-001`～`UI-REF-036`；ZIP及各图 SHA-256 见 [索引](docs/design/references/UI_REFERENCE_INDEX.md) 和 [机器清单](docs/design/references/UI_REFERENCE_MANIFEST.json)。
- 确认状态：全部 **user_confirmed_final**，由项目负责人在本次指令明确确认；不能因页面分类、不同交互状态或归档 PR 待审而降为待确认设计。
- 用户依据：“我已明确确认 ZIP 中全部36张图片均为最终确认版本。全部登记为 `user_confirmed_final`，不得标记为历史稿、废弃稿或待确认设计。”
- 来源：本次用户明确指令；日期2026-10-17（Asia/Shanghai）；原消息精确时刻与永久链接未知，机器记录保持 null；不冒充 GitHub 原生 APPROVE review。
- 授权范围：图片盘点、原样归档、编号/页面状态/哈希索引、必要同步和独立 Draft PR。不是 M0-03A/完整 M0-03、客户端代码、独立素材制作或上线授权。
- 独立状态：36图最终参考版本确认已发生；本次归档交付人工验收 not_reviewed、评审人/时刻/证据为空。素材/字体许可仍未核实，没有把截图内部元素登记为已具备的独立素材。
- D001–D100、P0/P1/P2、匿名权限与既定架构保留；图中示例和校名不自动修改产品决定或实际学校配置。六项 APP-DEC 待决与十四开放门禁不变，不据图片确认关闭风险。

下方为此前确认/登记的原时点记录，原文保留；不能用其旧待确认措辞回退本批36图的最终确认状态。

---

# 2026-10-17｜状态说明（无新增产品决策）

PR #9 已合并，本轮 main 观察基准为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`；[权威状态及独立同步任务](docs/sync/POST_PR9_STATUS_SYNC_20261017.md)。下方 PR #8/更早的当前状态、旧 SHA 和待审描述均为历史记录，按其原时点保留。既有产品决定不变；本次没有审批 APP-DEC-01～06、关闭门禁或授权后续开发。

# 2026-10-17｜PR #8 后当前项目状态

- 本轮核验的 **main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6 已合并 `b11817290ed7d665cea0a676fcaca0a29582a9de`，PR #7 已合并 `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`，PR #8 已合并 `16c060f7b626d6d8a78d030742943c9a9ed145a4`。这是本轮分支起点/观察基准，不冒充本分支最终提交。
- **CR-APP-001 迁移影响评估已获项目负责人接受（accepted），PR #6 合并已获其明确授权并完成。** GitHub 原生 APPROVE review 因作者不能批准自己的 PR 而未创建；现有 review 列表为空，不声称有独立 reviewer approval。依据为负责人本次指令与已合并的合并后状态记录，原消息精确时刻/永久链接仍未知。
- 当前客户端方向：**Flutter + Dart，首期 Android 与 iOS；HarmonyOS 为后续第三客户端适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL/Redis/对象存储及既定产品不变。原微信小程序技术文字只属历史基线，不是当前实施指令。
- M0-02 accepted / PR #5 merged；SC-01～SC-06 approved，35 条稳定子 REQ，原14候选 11 P1 / 3 P2 / 0 pending。APP-DEC-01～06 全部 `pending_user_approval`；SC-04 小程序码替代未批准，B01–B07、R08–R14 全部 14 项风险门禁仍 open。D001–D100、P0/P1/P2、七类/五栏、奶油手绘 UI 与黄色卫衣白兔局部插画保持原约束。
- 本次仅为 **PR #8 后全局状态一致性审查与必要文档修复**，独立分支和新 Draft PR 待负责人审查；本任务人工验收 `not_reviewed`，不授权批准、合并或改为 Ready。M0-03、Flutter/HarmonyOS 工程、业务实现、业务/真机/性能测试、迁移和部署均未启动；已合并文档不等于客户端实现或测试通过。
- 本轮状态、逐条 A/B/C/D 分类、检查及局限见 [全局审查记录](docs/reviews/CR-APP-001/POST_PR8_STATE_AUDIT.md) 与 [当前机器状态](docs/reviews/CR-APP-001/evidence/post_pr8_audit/current_state.json)。知识包必须用既有生成器重建，并核对 18 源正文/哈希；源中冻结设计和历史记录按原时点阅读，不以覆盖说明代替生成。

**下方是各早期交付时点的记录。旧标题中的“当前”、PR #6/#7/#8 待合并/待审及旧 main SHA 仅描述当时，不覆盖本节；仍有效的需求与工程约束继续保留。PR #7 的“后续状态同步 PR”即已合并的 PR #7，本轮新 Draft PR 是另一独立交付。**

# 2026-10-17｜PR #6 合并后当前权威状态

> 本节是后于下方历史记录追加的当前状态覆盖层。遇到冲突时，以本节及最新合并的 main 为准；旧记录保留用于审计，不得把历史快照当成当前状态。

- **PR #6（CR-APP-001）已合并。** GitHub 合并时间：2026-10-17T00:36:58Z；普通 Merge 提交：[`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。合并提交第一父节点为原 main `428dd210df0db06ce7f272b3194b8dfb66925d88`，第二父节点为已审查 PR HEAD `203c5462071f643ab4e5950ddf63757acb145bae`；本次合并覆盖 63 个文件。
- 项目负责人于 2026-10-17 已审阅并接受该迁移影响评估，且明确授权合并；**当前项目方人工接受状态为 accepted**。GitHub 没有独立 APPROVE review：GitHub 拒绝 PR 作者批准自己的 PR（HTTP 422），因此不得声称存在独立 reviewer approval。
- 下方历史记录中关于 PR #6 的 `Open / Draft / 未合并`、该评估的 `not_reviewed` 以及“等待负责人最终审查”的表述，均保留为合并前时点记录，**不再代表当前 PR #6 状态**。其它关于客户端实现、业务测试、设备/性能测试、部署或上架验收的 `not_run` / `not_reviewed` 状态仍然适用。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁仍为 open。M0-02 仍 accepted，PR #5 仍 merged；D001–D100、35 条稳定子 REQ 与既有优先级不因 PR #6 合并而改变。
- PR #6 交付的是文档、迁移影响评估与治理证据，**不代表已实现或验收 Flutter 客户端**。没有启动 M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移或部署。
- 当前后续状态同步工作仅更新文档权威状态；其独立 PR 将保持 Draft / 未合并，等待项目负责人审查。本次授权不包含批准或合并该后续 PR，也不授权启动客户端开发。

---

# APP-DEC-07｜HarmonyOS 后续适配决策补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认：**Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。** HarmonyOS 不属于当前 Android/iOS 首期实施范围；后续启动须另建实施任务、技术评估、测试和人工验收。[APP-DEC-07 登记](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md)；批准来源为本次用户明确指令，精确时刻/原消息永久链接未知留空。

本次仅登记与文档同步，不重做下方已完成的 reconcile，不修改 D001–D100 或 Android/iOS 迁移结论。APP-DEC-01～06 仍全部 pending_user_approval；本决策不授予任何客户端开发、M0-03、PR #6 合并或人工验收权限。下方整合记录按其原时点保留；本补充只追加平台规划及客户端无关的架构约束。

## 本次新决定的治理登记

- 编号：**APP-DEC-07**；延续当前 CR 的 APP-DEC-01～06 顺序，既有六项不改、不批准；不新建 CR/PR。
- 原状态 / 新状态：已确认 Flutter + Dart / Android + iOS；现追加 HarmonyOS 为 V1.0 后续第三客户端适配目标，当前不开发。架构规划 approval_status=approved，批准对象仅为该规划；不是待再次批准的实施选型。
- 批准主体/来源：项目负责人（current_user）本次正式确认，确认日期 2026-10-16；登记日期 2026-10-17（Asia/Shanghai），精确时刻及原消息独立永久 URL 均 null。原话及机器记录见上述登记与其来源记录。
- 影响：统一后端 API、核心业务规则与数据模型；认证、权限、帖子、评论、私信合同继续统一；文件、消息、推送保持可替换适配边界，不为 HarmonyOS 扩大当前实现。D062/D068/D087 仅关联架构背景，D001–D100 原文/选择、35 子 REQ、P/M、Android/iOS 既有结论均不变。
- 关联：现有 CR-APP-001 / [Draft PR #6](https://github.com/wz901943-cmyk/campus-square/pull/6)；实施、构建、设备测试和部署均未执行。交付人工验收仍 not_reviewed，评审人/时刻/证据 null；真实文档检查另见本次登记，不沿用旧 27/27 作为本次结果。

# CR-APP-001-RECONCILE｜当前整合状态

本轮仅将最新main通过普通Git Merge整合到既有PR #6分支并复验。核验main：`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6起点：`09f32148f396d763fb0762848127c94164709c23`。当前事实以本节及[整合记录](docs/reviews/CR-APP-001/RECONCILE_REPORT.md)为准。

- **M0-02 accepted，PR #5 merged**（GitHub实际合并时间2026-10-16T14:09:56Z）；SC-01～SC-06均approved，35条稳定子REQ，原14候选11 P1 / 3 P2 / 0 pending。原始产品批准、后来文档人验及PR合并分别有证据；业务实现not_started、业务测试not_run不变。原消息精确时刻未知仍null。
- 用户已确认 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七类/五栏、奶油手绘UI、黄色卫衣白兔局部插画及P0/P1/P2和M0–M6治理保留。原小程序技术原文属于冻结历史，不覆盖已确认方向。
- **APP-DEC-01～06全部pending_user_approval**；SC-04小程序码替代未批准，原三分享P1及M2/M3/M6分期不回退。当前评估人工验收not_reviewed，评审人/时刻/证据null；[待决与风险门禁](docs/reviews/CR-APP-001/PENDING_DECISIONS.md)。
- 本轮首次适用检查已实际27/27组、43/43隔离负例、18/18知识源一致；最终暂存和最终HEAD另完整复验，结果及失败单独留证。旧16/16仅为旧交付或本次旧基线复测，不能代表整合后的验证结果。18份权威源整合后使用原生成器刷新知识包，生成HEAD不当最终提交。
- PR #6继续Open / Draft / 未合并；仅授权将main整合进本分支，不授权将PR #6合并进main或改为Ready。合并/后续任务/业务实现/云资源/数据库迁移/发布均不在授权内。完成后停止，等用户最终人工审查。

---

以下来自各固定提交的历史记录，旧not_reviewed/open/未导入等仅指当时；不得覆盖上方当前M0-02 accepted与PR #5 merged事实。

## main M0-02 delivery snapshot (428dd210; historical execution text)

# 决策日志（不替代原始 100 项记录）

## 已确定基线
| 编号 | 事项 | 状态 | 权威参照 |
| --- | --- | --- | --- |
| BASE-001 | 第100项 C，V1.0 冻结，M0–M6，核心变更先审批 | 已确认 | 决策矩阵 D100 |
| BASE-002 | 七个一级分类及固定顺序 | 已确认 | PRD、PROJECT_CONTEXT.md |
| BASE-003 | 失物招领归“其他求助”，活动报名归“搭子组队” | 已确认 | PRD / UI 规范 |
| BASE-004 | P0/P1 首版，P2 后续 | 已确认 | PRIORITY_SCOPE.md |
| BASE-005 | 微信原生小程序 + FastAPI + Vue 3，模块化 Monorepo | 已确认 | TECHNICAL_ARCHITECTURE.md |
| BASE-006 | 服务学校当前统一写“本校”，不暗示官方授权 | 已确认 | 原资料补充 |
| BASE-007 | 匿名/私信隔离、内容审核、信息保护及受控生产操作 | 已确认 | AGENTS.md、工程规范 |
| UI-001 | 第二版手绘校园首页为视觉方向基准、局部黄色卫衣白兔、五栏导航 | 风格基准已确认；详细视觉规范仍为初稿、待最终确认 | docs/design/UI_DESIGN_SYSTEM.md |
| UI-002 | V2 产品级 UI 优化应保留视觉语言，具体改动经评审后实施 | 迭代讨论中 | UI 设计稿与后续审批 |
| FORM-DRAFT-001 | 七分类动态发布表单公共字段、流程、审核、隐私和状态处理规范 | 设计初稿，待确认；不可自动视为冻结决策 | docs/design/PUBLISH_FORM_COMMON_SPEC.md |
| META-001 | GitHub 为权威来源，ChatGPT 使用静态知识快照，Codex 读仓库根目录 AGENTS.md | 本次知识管理约定 | SYNC_POLICY.md |

历史 D001–D100 的精确选择与原消息来源，请直接查阅 docs/requirements/DECISION_MATRIX.md 及 SOURCE_EVIDENCE.md。这里不补写不存在的原始投票。

## 变更审批
涉及一级分类、匿名隐私、权限、安全、产品定位、P0/P1 范围或生产数据/上线的变更，先使用 CR_TEMPLATE.md 提交：原因、影响、候选方案、数据迁移/回滚、测试验收与用户明确批准。未批准的 UI 草图或口头设想不能推翻正式基线。

## 新决定记录模板
- 编号及日期：
- 原状态 / 新状态：
- 决策原文及用户确认：
- 影响的 D/REQ、M/P、API/数据/安全：
- CR / Issue / PR / Commit：
- 测试证据及人工验收：

## M0-02 六组子范围正式批准补充（2026-10-16登记）

原D001–D100选择及上方历史条目保持不变。用户当前指令明确转述ChatGPT前一助手完整六组方案后用户回复“全部同意”，并逐项重述和重申批准。此处仅登记产品子范围批准，不代表M0-02最终人工验收、PR合并或后续任务启动。原批准精确日期/时间/独立URL未知，保持null，当前登记日期不冒充原批准时间。

| 决策ID | 批准内容 | 状态/来源 |
|---|---|---|
| SC-01 | P1真实完成次数、双方有效评价资格、最小提交/展示、记录及“我的”入口；适用记录双方分别确认同一完成事实；普通帖完成规则不变；匿名P0；增强信用展示P2，无信用分/权重/排行榜 | approved；当前用户明确指令 |
| SC-02 | P1楼中楼文本、点赞/取消、作者与匿名标识、至少一种稳定排序、本人/授权管理员删除、举报及必要审核；@/图评/未另批高级排序P2，八项保留 | approved；同上 |
| SC-03 | 图片收发P1；会话鉴权、真实类型/安全检测、隔离审核、EXIF/GPS、私有存储/生命周期及离线补拉幂等；基础文本/匿名/拉黑举报/可靠性不延期 | approved；同上 |
| SC-04 | 三分享物料均P1；M2实现主要能力，M3所需社交联动，M6实际平台与传播验证；真实资格/匿名/可见性/素材/真机仍待后续检查 | approved；同上 |
| SC-05 | M4实现基础反馈提交、存储、后台受理及回复；M6真实运营收集处理跟进；公开建议广场/投票P2；敏感不公开、授权访问审计 | approved；同上 |
| SC-06 | 1至5星、4或5星好评；有效好评数÷有效评价总数×100%；零有效评价显示“暂无评价”；每参与者每合格完成记录至多1条有效对方评价；正式无效的争议/撤销评价不统计；匿名资格/统计/展示P0 | approved；同上 |

来源角色、原话“全部同意”、未知时间/URL、35条/原14候选及影响/任务映射，见[批准登记](docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)、[批准记录](docs/reviews/M0-02/evidence/scope_approval_record.json)、[受控补充单](docs/reviews/M0-02/SCOPE_APPROVAL_CHANGE.md)。无效后的重评、争议处理、显示精度及生命周期可后续细化，不擅改有效唯一性和统计口径。没有新增平均分或信用算法。D045、未读提醒、反馈截图等残余项保留原来源，本次未重分P。

---

## PR #6 initial direction addition (09f32148; historical state)



## CR-APP-001 平台方向登记（2026-10-16）

- 原状态：BASE-005/D062微信原生小程序；D068严格模块化Monorepo。
- 新方向：Flutter + Dart Android/iOS独立App；FastAPI和Vue3等职责及既定产品、匿名P0/七分类/五栏/UI/M0–M6保留。方向已由current_user明确确认，原决定精确时刻/独立URL未知保持null，登记日期不冒充原批准时间。
- 授权仅独立迁移评估/文档/真实检查/独立PR；当前工程main尚为原文档。登录提供方、推送、SC-04小程序码替代、地域主体渠道及预算/设备需要后续决策。不能将旧BASE-005文字当当前客户端方向。
- SC-01～SC-06此前“全部同意”批准经PR #5固定HEAD证据核对；未独立取得外部原聊天。产品范围approved，M0-02最终人验not_reviewed；PR #5 open/draft/未合并。保留原评分口径、私信图片P1、评论分期及反馈M4/M6，不导入或改写该PR。
- [评估与CR](docs/reviews/CR-APP-001/README.md)；[来源/审批](docs/reviews/CR-APP-001/evidence/authorization_record.json)；[100D影响](docs/reviews/CR-APP-001/DECISION_IMPACT_MATRIX.md)。原100D和历史来源不改；本评估待人工审查，正式上线未批准，后续任务未授权。


---

## 来源：PROJECT_PROGRESS.md

# 2026-10-18｜M0-12 本地质量检查与CI入口

当前交付补充：精确工程提交501d274的20项检查全部通过；发布被自动审批阻断，尚未上传文件/创建PR或运行远端CI。须负责人明确批准完整发布清单到既有私有仓库wz901943-cmyk/campus-square，并创建Draft与运行无秘密基础CI；不绕过、不合并。见[当前验证状态](docs/reviews/M0-12/VALIDATION_REPORT.md)。下方“交付Draft”描述计划，不是已创建事实。

负责人“那你开始吧”明确启动M0-12。实时main基准为已合并PR #26的 `4e4fdd87b6306ae744cec3bd4f8c7d471d70f998`，独立分支 `feat/m0-12-quality-ci`。PR #26已合并，旧“不合并/不进入M0-12”属于当时停止点；本轮只替代当前工程质量任务的启动限制，产品/隐私与后续阶段门禁继续。

[交付入口](docs/reviews/M0-12/README.md)提供统一质量入口：Ruff格式/静态、Mypy类型、Prettier与Vue类型构建、Dart/Flutter检查、现有设计合同和匿名白名单、需求关联、有限秘密识别及Python/npm/Pub依赖公告审计。六层适用范围明确，241业务用例仍全部not_run，不宣称业务覆盖率。[实际验证](docs/reviews/M0-12/VALIDATION_REPORT.md)逐项记录失败修复、本地与远端结果，配置存在不当CI通过。

CI仅现有仓库的无秘密基础检查，contents:read、固定完整Action提交、单个标准临时runner/30分钟；安全元数据artifact保留7天，不上传含代码片段的原始子进程日志。未改main保护/敏感权限；本轮观察main protected=false，未声称仓库已经强制禁止绕过合并。无部署、Apple/签名、真实资料、采购或新服务账户。

本轮交付中文Draft PR，独立人工review仍not_reviewed，不自批GitHub APPROVE或M0整体验收，不合并或自动进入M0-13～15/M1。20外部缺口、3合同缺口、14风险和原APP待决保留。工具/新增开发依赖及原空壳格式调整属于当前工程细化；无新产品决定，不改决策日志或历史来源。完成当前检查与PR交付后停止。

<!-- M0_12_CURRENT_END -->

以下为M0-11及更早历史正文，原始字节保留；旧未合并和未启动状态按当时阅读。

---

# 2026-10-18｜M0-11 云端 iOS 模拟器构建补证

当前工程范围验收：engineering_scope_accepted_ios_simulator_build_verified。负责人按指导在Codemagic手动运行一次构建，随后提供结果/命令/SDK/机器日志截图与Runner.app.zip。构建输入为PR #26原提交f76f30f0ebe374545dbfde3ef8c22a3c219f3241；Flutter3.47.5/Dart3.13.4、Xcode26.6（17F113）、CocoaPods1.16.2，实际命令flutter build ios --debug --simulator成功。下载ZIP完整性及x86_64/arm64的iOSSimulator目标已实际核验。[补证与证据边界](docs/reviews/M0-11/CLOUD_IOS_BUILD.md)。

本次仅同步文档和脱敏结构化证据，不改工程代码/锁，不把原提交的编译称为更新后文档HEAD重建。完整原始日志、云端framework/engine精确提交、macOS完整版本及云端锁前后对比仍缺；模拟器启动、设备目标编译、真机、分发签名与TestFlight未验证。工程范围通过不等于M0整体或上线批准；241业务用例not_run，20外部缺口/3合同缺口/14风险及原APP待决继续保留。

本轮授权是更新并复验中文Draft PR #26，保持Draft、不合并、不改Ready，不进入M0-12～15/M1，不另触发云构建，不访问Apple/签名/付费/生产。独立人工review仍not_reviewed，不提交GitHub自批APPROVE。原202文件发布时的pending状态和32条运行记录为历史事实，以下原文保留。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 2026-10-18｜M0-11 本机工程骨架与可复现基础构建

负责人“好，开始下一步吧”启动M0-11，并选择“本机隔离搭建（推荐）”。基准main为已合并PR #25的5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。[本轮入口](docs/reviews/M0-11/README.md)与[验收状态](docs/reviews/M0-11/ACCEPTANCE.md)。本轮新授权替代下方旧“不启动M0-11/不建工程”的当时限制。

已建立Flutter Android/iOS空壳、Vue3管理端、FastAPI技术健康入口和worker包边界及真实依赖锁。Windows后端6项、Flutter分析/1项渲染、管理端构建与HTTP、Android debug APK及干净目录复现有实际成功证据；两个本机独立Linux引擎各6项基础用例、HTTP、Redis/Celery prefork合成闭环和双向隔离通过，探针/合成卷清理，引擎已停止。无M1业务、SQL迁移、CI、生产或真实学生数据。

仅本机工程交付具备证据，local_scope_ready_ios_native_build_pending；iOS尚无macOS/Xcode原生编译、签名和真机证据。Flutter3.47.5/Dart3.13.4实际配对锁定不批准最低OS/设备/iPad正式支持或性能预算。仅APP-DEC-05构建资源方向获批，其他APP待决、20外部缺口/3合同缺口/14风险及241业务用例not_run保持。本轮不自动接入云构建、采购、Apple账户、签名或发布，不进入M0-12～15/M1，不自批独立人工review或整体阶段验收；中文Draft交付实际状态以GitHub回读为准。

<!-- M0_11_CURRENT_END -->

以下为本轮前历史正文，保留原始字节。旧Draft/不合并/未启动只描述各自时点；原产品、隐私和审批约束继续有效。

---

# 2026-10-18｜APP-DEC-05 云端 iOS 构建方向受控登记

负责人已确认：iOS优先云端macOS + Xcode，Windows主要Flutter开发，优先现有iPhone真机测试；现有iPad作适用兼容验证，不自动扩大V1.0正式支持；实体Mac仅必要时备选，无当前采购计划。**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。**

基准main 9d8a0da94077c7423efd05ab311cd48669b21ece（PR #24已合并）。[登记与比较](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/README.md)、[原文与分项状态](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/owner_direction.json)、[最低成本路线](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/LOW_COST_PLAN.md)。供应商只为候选，最低OS、完整设备矩阵/iPad正式支持、性能及预算未定；APP-DEC-01/02/03/04/06待批，07原规划不变。D/SC/P级、匿名权限、数据政策与14风险保留。

仅文档/官方资料核验，分支docs/app-dec-05-cloud-ios-build交付中文Draft PR，human_acceptance=not_reviewed。最新指令不授权合并或改Ready，替代旧任务自动合并惯例；完成后停止。M0-11只读后已停，本轮不恢复；不建Flutter工程/CI/云任务，不购Mac、不开付费服务或Apple会员，不访问Apple账户/证书/私钥、不新增生产Secrets，不签名/上传/发布。241业务用例not_run，20外部缺口和3合同缺口保留。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-18｜M0-10 测试设计与M1–M6依赖修正

- 负责人“开始下一步吧”启动本轮，沿用委托助手验收及检查/审查通过后普通合并指令，仅当前测试/依赖准备设计。实时基准PR #23已合并`b7309f22e539f0ed290f40e571dcc6a3dc4729d1`，独立分支`docs/m0-10-test-design`；M0-09的23/23与37静态检查作为历史证据，不冒称本轮业务重跑。
- [M0-10入口](docs/reviews/M0-10/README.md)：241条六层计划用例、35扩展REQ与100D路线、18旧用例对应、57节点/191依赖、7阶段门禁、8类计划环境与8项测法/待批阈值。所有业务用例not_run、实际证据和执行人空；35不是全项目分母，静态完整不当功能通过。当前：设计交付委托验收通过；业务用例全部not_run；实际检查/审查见[验证](docs/reviews/M0-10/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-10/FINAL_ACCEPTANCE.md)，精确提交另复验。
- 审查补充[依赖修正](docs/reviews/M0-10/DEPENDENCY_CORRECTIONS.md)：responses基础未来phase60→40以落实既有M2响应，真实双方完成/评价仍M4；原M0-08目录/证据字节不改，M0-14首批27不扩。M1私有文件/生命周期、M2审核/帖子举报、M3图片/评论会话举报、M4反馈/M6运营前置明确；无环不等于阶段就绪。
- 搜索全筛选、公告读写、处罚申诉3项新合同缺口保持open；M0-09的20外部缺口、6APP/14平台风险及G-IDENTITY/ADMIN/FORM/FILE/DATA/HISTORY/SCENE/REVIEW继续。M0-07用途期限和原D/SC/UIC/P级保留，D044保留分支B06不解除。不自批性能/设备/预算、权限或新阶段承诺。
- 没有运行环境/CI/工具安装、业务代码、SQL迁移、真实API/并发/设备/恢复、真实学生资料、采购或生产操作。先中文Draft，验收及检查后核对精确远端HEAD/base/文件/评论/检查，按授权普通Merge；不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-11/M1，下一项M0-11工程骨架与可复现基础构建须负责人单独启动。

<!-- M0_10_CURRENT_END -->

**以下为M0-09及更早历史正文，原字节保留。PR #23已实际合并；旧不启动M0-10仅约束当时，本轮已由负责人单独启动。其他产品/隐私/敏感权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-09 三环境、外部服务与授权清单

- 负责人“下一步吧”及后续“继续”启动本轮M0-09；沿用“你帮我验收了就行”的委托验收与检查/审查通过后普通合并指令，仅当前文档任务。实时基准PR #22已合并`dea76eefcc8d3043d73d6941b9f4429286a9b7c3`，独立分支`docs/m0-09-environments`。M0-08精确合并HEAD 20/20是历史证据，本轮不冒称重跑其模型测试。
- [M0-09入口](docs/reviews/M0-09/README.md)提供3个非运行环境profile、19项服务清单、12拟角色、9受控流向、20开放缺口、10类未报价费用模型、34书面场景与生产申请模板；46来源/35REQ保持。当前：设计交付委托验收通过；真实环境与服务尚未就绪，实际结果见[验证](docs/reviews/M0-09/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-09/FINAL_ACCEPTANCE.md)，精确提交及合并后另复验。
- 仅已授权GitHub仓库元数据/能力实际核验；其他账户、云/微信/Apple/Secrets不访问，人员/资源/价格未知保持null。秘密仅占位引用，未建VM/engine、Docker、三环境、真实服务或新CI；静态审计不等于网络/IAM/TLS/扫描/恢复通过。
- M0-07已批用途期限与原D/SC/UIC/P级、图片/历史证据保留；6APP/14平台风险、D044保留分支B06及真实身份/文件/专业条件继续有效。没有采购/新预算、真实数据收集、权限变更、生产访问/删除/迁移/部署或上线批准。
- 本轮先中文Draft，适用检查和委托设计验收通过后核对精确远端HEAD/base/实际文件范围、评论和检查，按既有授权普通Merge；文件实际数量以本轮发布清单为准，不复用M0-08的38文件单独授权。不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-10/M0-11/M1；下一项为M0-10测试设计与依赖修正。

<!-- M0_09_CURRENT_END -->

**以下为M0-08及更早历史正文，原字节保留。PR #22已实际合并；旧不启动M0-09仅约束当时，本轮已由负责人单独启动。其余产品、隐私、敏感权限和上线门禁继续有效。**

---

# 2026-10-18｜M0-08 数据模型设计交付委托验收通过

- 负责人“好，下一步吧”启动本轮M0-08，沿用“你帮我验收了就行”的委托验收及检查/审查通过后普通合并授权；仅当前任务。基准PR #21已实际合并`f3d228e14f151037c3d24a2d4c1d185103fbbbb0`，独立分支`docs/m0-08-data-model`。
- [M0-08入口](docs/reviews/M0-08/README.md)提供80个分期实体/558列、131外键、161项含临时CHECK的结构化行检查、27首批静态依赖、29事务合同，7分类/11表单、51API、35REQ及45条书面场景。64个合成目录/关系/容量检查已实际运行；完整最终检查及验收见[报告](docs/reviews/M0-08/VALIDATION_REPORT.md)和[最终验收](docs/reviews/M0-08/FINAL_ACCEPTANCE.md)，预验收20/20已实际通过，设计交付通过委托验收；精确最终HEAD另复验。
- M1私有files前置、公告/反馈任务归属、真实双方完成/互评、同帖/同会话/同申请人及正式占额明确；P2不落首批表。旧DATABASE_DESIGN原文/原图/历史证据和原D/SC/UIC/P级不改，M0-07已确认用途/期限及批准快照保留。
- 字典/迁移顺序为设计记法，未解析执行SQL、未建库/跑Alembic/真实并发/恢复/设备测试。6APP/14风险、D044保留分支B06、身份/文件/数据专业条件、敏感任务/MFA、G-FORM/G-SCENE/G-HISTORY/G-REVIEW不解除，不收真实材料、不自批敏感权限或上线。
- 本轮先中文Draft，经委托最终验收/适用检查后核对精确远端HEAD、base、文件、评论和检查，普通Merge，结果以GitHub回读为准。不自批独立GitHub APPROVE；完成本轮后停止，不启动M0-09/M1、真实删除、迁移、采购或部署。

<!-- M0_08_CURRENT_END -->

**以下为M0-07及更早历史正文，原字节保留。PR #21已合并；旧M0-07待PR或不启动M0-08只描述原时点，本轮由负责人单独启动。其余政策/隐私/权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-07 用途与期限已确认，设计交付委托验收通过

- 负责人“继续下一步吧”启动本轮，继而明确“确认 POL-01～08，按方案继续验收与合并”。[批准原文/精确方案快照与哈希](docs/reviews/M0-07/evidence/owner_policy_approval.json)单列，政策批准不推定真实资料收集、专业核验或生产操作授权。
- 基准PR #20已合并`08d421890bd9161faa66856f0263b9a38ff685f2`；独立分支`docs/m0-07-data-lifecycle`。[M0-07入口](docs/reviews/M0-07/README.md)交付25类数据、12类期限、8项已确认政策、12项文件规则、40条书面走查与58个合成模型检查；来源49项、35REQ不改，实际最终验收见[阶段出口](docs/reviews/M0-07/STAGE_EXIT_REPORT.md)。
- 设计交付已通过委托助手最终验收，确认后预验收18/18；确认前记录按历史保留，当前HEAD另复验。中文Draft PR经检查/审查通过后核对精确远端HEAD、base、文件、评论和检查，再按明确授权普通Merge；实际结果以GitHub回读为准，不自批独立GitHub APPROVE。
- G-DATA的负责人用途/期限前置已满足，主体/处理依据/告知/专业与未成年人核验、服务/身份仍待齐备，不收真实证明。D044保留分支与Apple张力B06仍open；6APP/14风险及G-HISTORY/G-REVIEW、敏感任务/MFA、M1私有文件前置不解除。原D/SC/UIC/P级、原图与历史证据保留。
- 完成本轮最终审查与合并后停止，不自动启动M0-08/M1、真实删除、迁移、采购或部署；文档/合成检查不作为API、文件扫描、设备、数据库恢复或上线通过。

<!-- M0_07_CURRENT_END -->

**以下为PR #20基准及更早历史正文，原字节保留。PR #20已实际合并；本轮M0-07已获单独启动和用途/期限确认，其他门禁按当前证据保留。**

---

# 2026-10-18｜M0-06 API、DTO与业务状态合同

- “好，继续下一步吧”授权本轮M0-06，沿用“你帮我验收了就行”的委托审查；随后“没合并的就帮我合并了吧”明确授权审查/适用检查通过后的普通PR合并。独立分支`docs/m0-06-api-contracts`，main基准`6e2dfae5b1ecd5cf05c7541d7087c8ab1cdb1091`。
- PR #19已在精确HEAD复验13/13、核对无评论/review/thread/check-run后按授权普通Merge，M0-05已进入main；原独立人工review仍未发生。旧“不合并/不启动M0-06”仅为历史停止点；本轮不篡改旧证据。
- [M0-06入口](docs/reviews/M0-06/README.md)提供51个HTTP操作、68个封闭schema、WS stored确认/补拉、23条状态事件约束与40条书面场景。70个合成正例通过、47个负例被拒绝；设计交付已通过委托助手验收，17/17组预验收检查通过。schema/示例校验不代表API/权限/数据库并发已实现或通过。[验收记录](docs/reviews/M0-06/evidence/acceptance_record.json)。
- 明确8类实施门禁：登录提供方、敏感审批/MFA、未定分类字段、文件传输/检测、数据用途/期限、请求预览/历史、场景资格/代申请、匿名评价投影。6APP仍待批、14风险open；D/35REQ/SC/UIC/P级、原图和历史证据保留。
- 本轮先Draft，助手受托验收及检查通过后，核对精确远端HEAD/评论/检查并按已获授权普通Merge；结果以GitHub回读为准，不预先宣称合并。独立人工review、M0整体、运行/设备/上线分别记录，无GitHub自批APPROVE。
- 本轮完成后停止，不自动启动M0-07/M1、Flutter业务、迁移或部署；下一项为M0-07数据政策/文件/生命周期设计。

<!-- M0_06_CURRENT_END -->

**以下为M0-05及更早时点历史原文，原字节保留。PR #19待合并/不得合并及不得启动M0-06已由本轮明确授权与实际合并更新；其他产品、敏感权限、平台、数据及上线门禁继续有效。**

---

# 2026-10-18｜M0-05身份、匿名与敏感权限设计

- 负责人“好的，你执行下一步吧”授权本轮，随后“你帮我验收了就行”明确委托助手验收；独立分支`docs/m0-05-permission-matrix`，实时main基准`758589ed7768f93ccbc4390f3a613bd97bb108ef`。PR #17/#18均已合并，M0-03设计为accepted_by_delegated_assistant；原素材/横幅和图标暂选不变。
- [M0-05入口](docs/reviews/M0-05/README.md)交付14种逻辑身份/上下文角色、40条权限规则、单帖/单会话匿名标识范围、敏感字段/任务/MFA/撤权规则和67条书面场景。实际检查与委托验收见该入口；不将文档走查记为后端越权测试。
- 本轮M0-05设计交付已通过委托助手验收（accepted_by_delegated_assistant），验收者Codex助手；独立人工review仍not_reviewed。[验收记录](docs/reviews/M0-05/evidence/acceptance_record.json)绑定实际检查与开放实施门禁。M0-04前置资料已核对适用，原独立人验/未运行项不篡改；会话三个候选数值不定稿。
- APP-DEC-01～06仍待批、14风险open。敏感调阅/追溯/赋权/解冻无实际审批配置则拒绝；具体请求/历史/代申请/匿名聚合与数据政策仍留后续合同，不借文档批准缺失的权限。
- 本轮交付独立Draft PR，任务启动及委托验收不推定合并授权；不自批GitHub APPROVE、不修改main、不强推、不自动启动M0-06/07、M1或Flutter业务/数据库迁移/部署。D/35子REQ/SC/UIC/P级及原图/历史证据保留。

<!-- M0_05_CURRENT_END -->

**以下为PR #18及更早时点历史正文，按原字节保留。旧“不启动M0-05”已由本轮明确授权更新；旧PR待合并或M0-03未通过只表示原时点。其他产品/敏感权限/平台/数据/上线门禁继续有效。**

---

# 2026-10-17｜M0-03 补充设计确认与合并授权

负责人针对“补充设计确认”和“PR #18 审查/合并”明确指令：“好，帮我把这两项做了吧。”本轮据此完成首页横幅的委托助手设计验收（accepted_by_delegated_assistant），App图标仍为用户暂定，不推断最终冻结或独立人工逐项批准。[审查/范围与合并停止条件](docs/reviews/M0-03-ACCEPTANCE/CLOSEOUT_REVIEW.md)、[本轮授权和审查记录](docs/reviews/M0-03-ACCEPTANCE/evidence/closeout/review_record.json)。

PR #18已获检查通过后的明确合并授权，按精确审查HEAD普通Merge；此新授权替代下方旧“保持Draft/不得合并PR18”要求，实际执行结果以[GitHub PR18](https://github.com/wz901943-cmyk/campus-square/pull/18)回读为准，不提前声称已合并。横幅源PNG/提示词、47素材、38参考图和历史验收均保留；最新设计确认见横幅manifest及本轮记录。

本轮结束后停止：M0-03原设计阶段验收保留，6APP待决/14风险及M0整体/运行设备/上线门禁不变，不启动M0-05/M1/Flutter业务开发。

以下为本轮前历史正文，原始字节保留。旧待确认/未合并/禁止合并仅约束各自时点；当前以本轮明确授权和实时PR事实为准。

---

# 2026-10-17｜M0-03 首页欢迎横幅补充

负责人“好，那你补一下吧”授权本轮补齐首页校园欢迎横幅。[交付目录与预览](docs/design/banners/home-welcome-v1/README.md)保存2172×724的透明PNG、实际提示词、来源/哈希与核验记录；左侧留给真实文字，右侧为黄色卫衣白兔及校园场景。当前为 generated_pending_user_visual_review，待负责人查看成品，不自批最终视觉。

[补充记录](docs/reviews/M0-03-ACCEPTANCE/HOME_WELCOME_BANNER_ADDENDUM.md)区分文件交付、静态预览、实际实施和设备验收；原47素材、38原图、App图标暂选和历史验收保持。只补本横幅，6APP待决与14风险保持；现有PR #18保持Draft/未合并，不启动其他插画批量制作、图标平台导出或后续工程。

以下保留本轮前的历史正文，原字节不改。

---

# 2026-10-17｜M0-03 App 图标用户暂选补充

- 负责人查看圆角效果后明确：“可以，暂定这个了，是不是要写进M0-03”。当前暂选「右下探头兔」：奶白兔头、浅杏底、暖灰五官，折耳、斜向构图与简约纸片质感；状态仅为 user_provisionally_selected，非最终冻结。
- [图标及来源](docs/design/app-icon/v0-provisional/README.md)保存方形设计源图、圆角效果 PNG、实际提示词和 SHA-256；[M0-03 补充记录](docs/reviews/M0-03-ACCEPTANCE/APP_ICON_ADDENDUM.md)说明确认范围。圆角图是 AI 编辑预览；正式平台尺寸、蒙版、安全区与设备效果留待实施时导出验证。
- 原47素材、38原图、历史验收与 UIC-P01～03/D/SC/P 级保持；不引入专属吉祥物或互动功能。M0-03 原设计阶段委托验收结论保留，6 APP 待决与14风险仍开。本轮仅更新既有 PR #18 的设计记录，保持 Draft/未合并，不启动后续实施。

<!-- M0_03_APP_ICON_PROVISIONAL_END -->

以下为本次图标暂选补充前的历史正文，按原始字节保留；旧“本轮”检查与验收对应各自时点。

---

# 2026-10-17｜M0-03设计阶段委托验收通过

- 负责人再次明确委托“M0-03你帮我验收了吧”。助手复查后给出**M0-03设计阶段 accepted_by_delegated_assistant**，见[最终验收报告](docs/reviews/M0-03-ACCEPTANCE/FINAL_ACCEPTANCE.md)和[验收记录](docs/reviews/M0-03-ACCEPTANCE/evidence/final_acceptance.json)。不是独立人工review或上线验收。
- 原素材缺口已用46个独立图标和1张已认可示例的普通背包白兔补齐，共47张透明PNG；[素材清单](docs/design/assets/v1/manifest.json)逐项绑定用途、来源、哈希和实际提示词。来源为负责人ChatGPT声明及后续明确AI编辑授权，不打包未知字体/第三方素材库。
- 38张原图及历史证据不改，36图最终确认保留；两主题各18角色、23参数与32色对结论保留。其余整页场景插画为参考，后续用到时再登记独立文件，不将全量装饰抠图或未来真机验证加作本阶段门槛。
- UIC-P01～03原批准、D/SC/P级不回退，6APP待决和14风险仍开。M0-04 PR #17已合并；M0整体、M0-04独立人验和上线不因此通过。
- 本轮在`docs/m0-03-acceptance`更新PR #18，保持Draft/未合并；不推送main、不强推、不启动M0-05/M1/Flutter业务开发。实际HEAD及PR状态以GitHub回读为准。

<!-- M0_03_FINAL_ACCEPTANCE_CURRENT_END -->

**以下保留本轮补齐素材前及更早的历史原文，原字节不变。旧“素材缺失/完整阶段未通过”描述当时；本轮47素材和最终委托验收结论以上节及所链证据为准，其余产品/隐私/平台/上线边界继续保留。**

---

# 2026-10-17｜M0-03委托验收最新状态

- 负责人“你帮我验收了吧”授权本轮受托审查，随后明确这批图使用“ChatGPT 图片生成”。[验收报告](docs/reviews/M0-03-ACCEPTANCE/README.md)及[机器记录](docs/reviews/M0-03-ACCEPTANCE/evidence/acceptance_record.json)为当前叠加结论。
- **设计规范及M0-03C具体视觉参数通过委托设计审查；完整M0-03仍未通过，待独立可复用插画/图标及对应来源用途记录补齐。** 接受两主题各18角色、23参数及指定配色数学结果，不把整页图当生产素材，不追加真机/独立人工通过。
- 36图原最终确认、38图/源文件/历史记录与D/SC/P级不改；UIC-P01～03原批准保留，6项APP待决与14风险仍开。新查看9图，全部38图做文件完整性复查，不冒称本轮逐图全量视觉验收。
- 当前main基准`6c8f401ce9a3282e1e3dc1e9d9988cab7d648f64`，M0-04 PR #17已合并。本轮独立分支`docs/m0-03-acceptance`，交付Draft PR；不自动合并或启动M0-05/M1/客户端开发。
- 本次验收者为Codex助手；不是独立人工review，也不是负责人逐数值亲自确认。原候选/旧not_reviewed字段按当时保留，当前设计结论以本轮哈希绑定记录为准。

<!-- M0_03_ACCEPTANCE_CURRENT_END -->

**以下为基准main及更早时点的历史原文，原字节保留。旧“生成工具未知/参数未审查”由上方新来源与委托结论补充；完整阶段缺口及其他批准边界没有自动解除。**

---

# 2026-10-17｜M0-04技术版本与基础参数准备

- 最新核验基准main为`c6b03d4a213ec7a994672ce668189a6510178e47`，PR #16已合并；负责人“好，下一步吧”及“继续”授权本轮M0-04，独立分支`docs/m0-04-technical-baseline`。
- [M0-04入口](docs/reviews/M0-04/README.md)：版本与锁定选择、依赖冲突修正、37项候选参数、单校设计schema、实际兼容/中文检索探针。28个配置负例与6个SQL查询通过；失败及受限条件单列，不冒充业务、设备、完整性能或上线通过。
- 本轮普通工程选择有记录；字段/会话/幂等等数值是有单位/用途/来源的候选，涉及身份/数据/业务的合同仍待后续审查。APP-DEC-01～06仍待批，14风险open，UIC-P01～03原批准不回退；完整M0-03仍未验收。
- Flutter SDK/Dart配对、Android/iOS及Linux Redis/Celery实际兼容未运行；中文trgm优化候选未选，基础参数化ILIKE与Windows Selector异步探针通过。[真实结果与限制](docs/reviews/M0-04/VALIDATION_REPORT.md)。
- 本任务人工验收仍not_reviewed、人员/时刻/证据空。交付独立Draft PR；当前阶段启动授权不被解释为新PR合并批准，不自批、不修改main。实际PR/HEAD以GitHub回读为准。
- 没有业务工程、业务迁移、Flutter/HarmonyOS开发、真实服务采购/生产访问/部署；探针仅仓库外隔离合成数据。完成交付后停止，不自动启动M0-05/M1。

<!-- M0_04_CURRENT_END -->

**以下为PR #16及更早时点的历史记录，原字节保留。旧“M0-04未启动”及旧任务停止文字仅描述当时；本轮M0-04已获单独启动授权，其他产品/视觉/素材/平台/人验门禁不因此改变。**

---

# 2026-10-17｜M0-03C视觉候选、三项产品批准与阶段核对

- PR #14、#15均已合并；本轮实际GitHub main基准`edff736d212379f7b393d31a4b228a8b593e408d`（PR #15合并提交），独立分支`docs/m0-03c-ui-closure`开展用户“帮我继续做吧”授权的M0-03C。
- 本轮在具体三项方案问题下收到“批准上述三项方案”：**UIC-P01标题、UIC-P02固定话题、UIC-P03人数/代申请规则均approved**。详见[方案及影响](docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)、[批准原文/提案哈希](docs/reviews/M0-03C/evidence/product_approval.json)和DECISION_LOG最新层；只改变这三项，旧待决保留为历史。
- [本轮入口](docs/reviews/M0-03C/README.md)：两主题各18色角色、23参数候选、16组件/30状态映射、32组指定色对数学计算，以及素材来源盘点和阶段退出核对。候选值尚未获具体视觉批准；无新UI图，不修改38张原图。
- 原36图全部user_confirmed_final，旧2图及其详细视觉验收、两个归档人验仍not_reviewed；原索引/来源、D/SC及M0-03A/B证据不改写。独立素材/字体和许可凭据未提供，完整M0-03仍未完成/未验收，见[退出报告](docs/reviews/M0-03C/STAGE_EXIT_REPORT.md)。
- 常规文档审查/检查及合并沿用用户明确授权：先Draft，助手审查无文档阻断且检查通过后转Ready，以预期HEAD普通Merge，不直接推送main或强推、不伪造独立人工review。实际合并状态及最终main HEAD以GitHub回读和最终交付为准，见[审查](docs/reviews/M0-03C/evidence/review_record.json)/[验证](docs/reviews/M0-03C/evidence/validation_results.json)。
- APP-DEC-01～06仍待批、14风险open；本轮批准不覆盖平台/视觉/许可/阶段验收。M0-04、Flutter/HarmonyOS、业务实现、迁移/部署未启动。本轮已授权审查/合并后停止，不自动推进下一阶段。

<!-- M0_03C_CURRENT_END -->

**以下是PR #15及更早时点原始记录，按原字节保留。旧PR #15待合并及UIC-P01～03相关标题/话题/人数“待决”只描述当时；当前PR已合并、本轮三项已批准。其余视觉/素材/APP/归档与阶段验收门禁不因上述批准或合并自动改变。**

---

# 2026-10-17｜M0-03B文字规范补齐及委托审查/合并

- PR #14已按用户新增明确授权，经助手文档审查与13/13复验后合并。当前GitHub main基准 `41a9c6fec5ac2f050f4a5779e4da5557c0ccc05c`；M0-03A原结果不改写，未虚构独立人工APPROVE review。
- 用户“你能不能帮我补齐”授权本次M0-03B页面/字段/组件/角色/异常状态文字规范；随后“你要是审查完觉得没问题就替我合并了”进一步授权检查及助手审查通过后合并本次文档PR。**该新授权替代旧任务的不得合并/保持Draft停止边界，仅限本次文档及PR #14依赖，不授权产品改动或客户端开发。**
- 分支`docs/m0-03b-ui-state-spec`以最新main为基准，先提交Draft PR，检查/审查通过后转Ready并按预期HEAD普通Merge；不直接推送main或强推。合并结果/最终main以GitHub实际回读及最终交付为准，本段不预先宣称本次新PR已合并。
- [M0-03B入口](docs/reviews/M0-03B/README.md)：35个页面族含11表单、16组件、17动作、30通用状态、8类角色；38图及19审计状态组均有对应，原13项发现逐项写明处理/剩余边界。常规审查由助手承担，见[审查记录](docs/reviews/M0-03B/evidence/review_record.json)与[验证报告](docs/reviews/M0-03B/evidence/validation_results.json)。不把助手审查写成独立人工验收。
- 36图仍user_confirmed_final，另2张旧图及not_reviewed视觉验收保留；两次归档人工验收仍not_reviewed。原图/索引/来源、既有产品决定/P级、旧规范和历史证据不改写；APP-DEC-01～06仍待批，14风险open。标题、标签字典、多人占额、参数及素材/深色配色仍按明确的批准/待决性质处理。
- 本次补齐的是文字规范，完整M0-03未完成；M0-04、Flutter/HarmonyOS、业务实现、迁移/部署未启动。本次审查与已授权合并完成后停止，不自动推进下一阶段。

<!-- M0_03B_CURRENT_END -->

**以下为M0-03A及更早时点历史原文，按原字节保留。旧PR #14保持Draft/未合并/不启动M0-03B只描述当时状态；其PR已合并，本次有限补齐与条件合并授权以上节为准。旧人工验收或平台/产品限制不因合并自动改变。**

---

# 2026-10-17｜M0-03A有限子任务：现有UI对应审计

- **PR #11、#12、#13均已合并。** 本轮实时核对的GitHub main基准为 `32b39f9b0837d94fa3ffa52e919c920276cadc5e`（PR #13合并提交，北京时间14:16:48）；本次工作仅在 `docs/m0-03a-ui-crosscheck`，不修改main。
- 用户在M0-03A范围说明后回复“好的，你往下推进”，本轮已获准逐图对照38张原图、需求和文字规范，登记差异/缺口，更新必要状态与知识包并提交独立Draft PR。**该授权仅限M0-03A审计子任务，不授权完整M0-03或客户端实现。**
- 交付：[审计入口](docs/reviews/M0-03A/README.md)、[38图对应矩阵](docs/reviews/M0-03A/REFERENCE_REQUIREMENT_MATRIX.md)、[13项开放差异/19组状态记录](docs/reviews/M0-03A/DIFFERENCES_AND_GAPS.md)及可复核机器证据。逐图观察为静态AI审计；本任务人工验收仍 `not_reviewed`，评审人/时间/证据为空，不冒充独立人工审查。检查实际结果见[验证报告](docs/reviews/M0-03A/evidence/validation_results.json)。
- 36张批量原图仍全为 `user_confirmed_final`，原首页与三联图共2张及其 `not_reviewed` 详细视觉验收状态保留；合计38张。两次归档交付人工验收仍 `not_reviewed`。不因本次对应审计推断已验收图片、归档或产品口径。
- 不改原图/产品决策/P级，不新增UI；APP-DEC-01～06仍pending_user_approval，14项风险门禁仍open。完整M0-03、M0-04、Flutter/HarmonyOS及业务开发均未启动。四个澄清点仅供负责人审查，不代作默认决定。
- 本次PR保持 **Open / Draft / 未合并**；不改Ready、不合并、不提交main。文档及完整性检查完成并提交Draft PR后停止，等待负责人审查；最终交付HEAD以本次PR实际HEAD为准。

<!-- M0_03A_CURRENT_END -->

**以下为PR #13及更早时点原始记录，正文按原字节保留。旧“不得启动M0-03A”描述当时授权边界，已由本节有限授权更新；旧“本次PR/Draft/未合并/完成后停止”只约束相应历史任务。PR #11/#12/#13当前均已合并，但合并不等于图片最终确认、归档人工验收或本任务人工验收。当前执行以本节及M0-03A任务记录为准，其他产品/隐私/审批约束继续有效。**

---

# 2026-10-17｜PR #12 合并后当前状态

- **PR #11、PR #12 均已 closed / merged 到 main。** PR #11 合并提交 `06ac761c3df32dac52b62e9958427d4878e2cbdf`，北京时间13:44:25；PR #12 合并提交 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`，北京时间13:58:35。此次 GitHub 实时拉取的 **main HEAD 为 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`**，这是本轮基准，不能冒充本次新修正 PR 的最终 HEAD。
- 本次仅在独立分支 `docs/post-pr12-status-sync` 修正合并后状态并刷新知识包。本次新修正 PR 保持 **Open / Draft / 未合并**，人工验收 `not_reviewed`，不自批、不改 Ready、不修改 main、不合并本次新 PR；最终提交以该新 PR 实际 HEAD 为准。[本轮状态、审计和验证](docs/sync/POST_PR12_STATUS_SYNC_20261017.md)。
- **三个对象分别记录：** PR #11/#12 已合并；36张批量图片全部 `user_confirmed_final`；两次归档交付的人工验收仍 `not_reviewed`，评审人/时刻/证据保持空，不推断独立人工审查。另两张首页/三联规范原图同时保留，共38张，原图、索引、来源清单和已有产品决策不改写。
- APP-DEC-01～06 仍 `pending_user_approval`，十四项风险门禁仍 open。不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发，不新增 UI、不改图片，不构建、迁移、部署或替换外部 ChatGPT 附件。完成本次修正后停止，等待负责人审查。

<!-- POST_PR12_CURRENT_END -->

**以下为 PR #12 合并前及更早时点的历史记录，原始正文完整保留。旧“PR #12 未合并/保持 Draft/不得合并 PR #12”及“等待负责人审查 PR #12”仅约束当时任务，不再是当前执行指令；当前已合并事实与本次新 PR 的待审边界以上节为准。图片最终确认与归档人验继续独立，不用历史待确认文字回退36图。**

---

# 2026-10-17｜PR #11 合并后，PR #12 安全同步 main

- [PR #11](https://github.com/wz901943-cmyk/campus-square/pull/11) 已于北京时间 2026-10-17 13:44:25 合并；最新 main 核验基准 `06ac761c3df32dac52b62e9958427d4878e2cbdf`。本次只把该 main 通过普通双父 Merge 整合到既有 [PR #12](https://github.com/wz901943-cmyk/campus-square/pull/12) 分支 `docs/ui-reference-batch-20261017`；未修改本地或远端 main，也未合并 PR #12。
- PR #12 原 HEAD `1057ee12baecb17c79f382aa83f74db24f4fe15c`；五份重叠文档逐份协调：四份源文档保留双方新增正文与共同旧正文，知识包用未修改的原脚本重新生成。过程、精确基准与检查见 [同步报告](docs/sync/PR12_UI_ARCHIVE_RECONCILIATION_20261017.md)；最终交付 SHA 以 PR 实际 HEAD 为准。
- 36 张批量原图、UI-REF-001～036、逐图 `user_confirmed_final` 及用户最终确认依据继续有效；PR #11 的 `homepage-v2.png` 和 `ui-three-panel-v1.png` 同时保留，合计 38 张原图。原图、两个来源清单与批量索引不改写。图片最终确认、归档交付人验、PR 合并分别记录，不互相推断。
- 本次交付人工验收仍 `not_reviewed`，PR #12 保持 Open / Draft / 未合并，不改 Ready、不自批。APP-DEC-01～06 仍 `pending_user_approval`，十四风险门禁仍 open；不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发、构建、迁移、部署，不替换外部 ChatGPT 附件。完成本次交付后停止。

**下方两次归档内容保留各自交付时点的原文。旧“PR #11 未合并”“尚不导入另一分支”“缺图/待确认”只属历史，不覆盖本节及36图的 user_confirmed_final；既定产品与工程约束继续有效。**

---

# 2026-10-17｜36张最终确认 UI 参考图批量归档

- 本次只执行用户授权的 `picture.zip` 图片盘点、原图归档和索引，独立分支 `docs/ui-reference-batch-20261017`；main 基准 `c2e420a0822468d8786f09c004ded55fbcc3d003`，PR #11 仍 Open / Draft / 未合并。本分支不导入、不修改或合并 PR #11。
- 用户已明确确认包内全部 36 张图片为最终确认版本，逐图状态全部 `user_confirmed_final`，确认依据见 [UI-REF-FINAL-20261017](DECISION_LOG.md)。不同页面/交互状态不改变确认状态；本归档交付人工验收 `not_reviewed` 与图片最终确认是不同对象。
- [UI_REFERENCE_INDEX.md](docs/design/references/UI_REFERENCE_INDEX.md) 和 [机器清单](docs/design/references/UI_REFERENCE_MANIFEST.json) 登记 UI-REF-001～036、原名/目录、页面类型/具体状态、尺寸、SHA-256、备注和确认依据。ZIP 37 条目全部处理：1目录、36图（31PNG/5JPEG），保留原始字节且不裁切/压缩/覆盖；ZIP 不入库。
- 包内完全相同重复组 0，与 PR #11 两图的 SHA-256 完全相同匹配 0；相似页面不去重、不删图。所有原图逐张查看并完整解码，校验结果以本次 Draft PR 的实际记录为准。
- 36图均为 UI 参考截图，不是已交付的独立插画/图标/字体；素材权利证据仍未核实，不因此改变 user_confirmed_final。原始来源、冻结需求、旧审查证据保持字节；旧时点描述不覆盖本批明确确认。
- 本次不启动 M0-03A/完整 M0-03、不生成新图、不编写 Flutter/业务代码、不迁移/构建/部署；六项 APP-DEC 仍 pending_user_approval、十四风险门禁仍 open。知识包按原脚本生成并检查，生成 HEAD 仅为基准，不自动替换外部 ChatGPT 附件。
- 新交付保留 Draft / 未合并，人工审查等待负责人；与 PR #11 重叠的五份活动文档留待后续获授权时协调，不代替人工审核、不关闭门禁。完成本次归档后停止。

以下保留此前各时点记录；其中旧“当前”、缺图和待确认措辞不能覆盖本批36图的 user_confirmed_final。现有文字规范的技术细化与素材许可分别处理，不将本批最终参考图降级。

---

# 2026-10-17｜用户 UI 原图归档（待人工审查）

- 本次唯一授权为两张用户原图的原样归档、来源登记、必要文档/知识包同步及独立 Draft PR；不是完整 M0-03、客户端或新 UI 实施授权。
- main 实时基准 `c2e420a0822468d8786f09c004ded55fbcc3d003`（PR #10 已合并）；独立分支 `docs/ui-reference-archive-20261017`。新交付待合并、人工验收 `not_reviewed`，不自批、不改 Ready、不合并。
- [参考图来源登记](docs/design/references/README.md) 和 [机器清单](docs/design/references/sources.json) 登记 `首页.png` → `homepage-v2.png`、`三联UI图.png` → `ui-three-panel-v1.png`，保存原始字节、SHA-256、尺寸、来源和版本依据；未知作者/时间/许可/历史确认链接不编造。
- 本次只补齐“两张文件可在本分支读取”的事实。原图归档不等于详细视觉/素材权利确认；原 M0-00/M0-01 缺图记录保留历史原文，不关闭风险、不宣布完整 M0-03 ready 或完成。
- M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 pending_user_approval，14 项 B01–B07/R08–R14 门禁仍 open；没有新产品决策。
- 仅执行原始字节/PNG、来源与范围保护、文档链接和知识一致性检查；实际命令及结果见本次 Draft PR。业务、Flutter 构建、真机/性能、迁移、部署和上架未运行；知识包由原脚本真实刷新，生成 HEAD 不代表最终提交，未自动替换 ChatGPT 外部附件。

下方各旧“当前”、缺图、待审和 PR 状态均按原时点保留；原需求与治理约束继续生效。本次完成归档交付后停止，等待项目负责人人工审查及下一项明确授权。

---

# 2026-10-17｜PR #9 合并后权威状态同步

- GitHub 实时核验（UTC 2026-10-17T02:03:52.576Z）：**[PR #9](https://github.com/wz901943-cmyk/campus-square/pull/9) 已 closed / merged，目标 main**；北京时间 2026-10-17 09:53:49 合并。普通 Merge 提交及本轮基准 main HEAD 均为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`；这是观察/生成基准，最终交付提交以新 PR 的实际 HEAD 为准。
- 本轮仅进行文档治理、状态同步和知识包刷新，独立分支 `docs/post-pr9-status-sync`，交付新 Draft PR，人工验收 `not_reviewed`。PR #9 的历史 Open / Draft / 未合并、旧 main `16c060f7b626d6d8a78d030742943c9a9ed145a4` 均按原时点保留，不能覆盖本节；本轮新 PR 的待审状态不指 PR #9。
- PR #9 文档验证不等于业务代码、Flutter 客户端、真机/性能、部署或上架测试通过。M0-03 与任何后续任务仍须单独授权；本轮不批准、不合并、不改 Ready、不开发客户端。
- Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发；FastAPI 与既有架构不变。M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 `pending_user_approval`，SC-04 替代未批准，14 项风险门禁仍 open。D001–D100、七类/五栏、P0/P1/P2、奶油手绘 UI、黄色卫衣白兔局部插画不变。
- 双父、文件范围、检查、局限与独立活动证据见 [本轮同步记录](docs/sync/POST_PR9_STATUS_SYNC_20261017.md)。知识包由原脚本真实生成，时间/HEAD/18 源哈希分别核验；未上传或替换 ChatGPT 外部附件。

**以下各“当前”、旧 main 和待审措辞均为原交付时点历史记录；原需求/设计约束仍有效。本节新增事实优先于下方旧状态，不回填旧机器证据，也不推断 PR #9 的独立人工验收或业务验收。**

# 2026-10-17｜PR #8 后当前项目状态

- 本轮核验的 **main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6 已合并 `b11817290ed7d665cea0a676fcaca0a29582a9de`，PR #7 已合并 `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`，PR #8 已合并 `16c060f7b626d6d8a78d030742943c9a9ed145a4`。这是本轮分支起点/观察基准，不冒充本分支最终提交。
- **CR-APP-001 迁移影响评估已获项目负责人接受（accepted），PR #6 合并已获其明确授权并完成。** GitHub 原生 APPROVE review 因作者不能批准自己的 PR 而未创建；现有 review 列表为空，不声称有独立 reviewer approval。依据为负责人本次指令与已合并的合并后状态记录，原消息精确时刻/永久链接仍未知。
- 当前客户端方向：**Flutter + Dart，首期 Android 与 iOS；HarmonyOS 为后续第三客户端适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL/Redis/对象存储及既定产品不变。原微信小程序技术文字只属历史基线，不是当前实施指令。
- M0-02 accepted / PR #5 merged；SC-01～SC-06 approved，35 条稳定子 REQ，原14候选 11 P1 / 3 P2 / 0 pending。APP-DEC-01～06 全部 `pending_user_approval`；SC-04 小程序码替代未批准，B01–B07、R08–R14 全部 14 项风险门禁仍 open。D001–D100、P0/P1/P2、七类/五栏、奶油手绘 UI 与黄色卫衣白兔局部插画保持原约束。
- 本次仅为 **PR #8 后全局状态一致性审查与必要文档修复**，独立分支和新 Draft PR 待负责人审查；本任务人工验收 `not_reviewed`，不授权批准、合并或改为 Ready。M0-03、Flutter/HarmonyOS 工程、业务实现、业务/真机/性能测试、迁移和部署均未启动；已合并文档不等于客户端实现或测试通过。
- 本轮状态、逐条 A/B/C/D 分类、检查及局限见 [全局审查记录](docs/reviews/CR-APP-001/POST_PR8_STATE_AUDIT.md) 与 [当前机器状态](docs/reviews/CR-APP-001/evidence/post_pr8_audit/current_state.json)。知识包必须用既有生成器重建，并核对 18 源正文/哈希；源中冻结设计和历史记录按原时点阅读，不以覆盖说明代替生成。

**下方是各早期交付时点的记录。旧标题中的“当前”、PR #6/#7/#8 待合并/待审及旧 main SHA 仅描述当时，不覆盖本节；仍有效的需求与工程约束继续保留。PR #7 的“后续状态同步 PR”即已合并的 PR #7，本轮新 Draft PR 是另一独立交付。**

# 2026-10-17｜PR #6 合并后当前权威状态

> 本节是后于下方历史记录追加的当前状态覆盖层。遇到冲突时，以本节及最新合并的 main 为准；旧记录保留用于审计，不得把历史快照当成当前状态。

- **PR #6（CR-APP-001）已合并。** GitHub 合并时间：2026-10-17T00:36:58Z；普通 Merge 提交：[`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。合并提交第一父节点为原 main `428dd210df0db06ce7f272b3194b8dfb66925d88`，第二父节点为已审查 PR HEAD `203c5462071f643ab4e5950ddf63757acb145bae`；本次合并覆盖 63 个文件。
- 项目负责人于 2026-10-17 已审阅并接受该迁移影响评估，且明确授权合并；**当前项目方人工接受状态为 accepted**。GitHub 没有独立 APPROVE review：GitHub 拒绝 PR 作者批准自己的 PR（HTTP 422），因此不得声称存在独立 reviewer approval。
- 下方历史记录中关于 PR #6 的 `Open / Draft / 未合并`、该评估的 `not_reviewed` 以及“等待负责人最终审查”的表述，均保留为合并前时点记录，**不再代表当前 PR #6 状态**。其它关于客户端实现、业务测试、设备/性能测试、部署或上架验收的 `not_run` / `not_reviewed` 状态仍然适用。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁仍为 open。M0-02 仍 accepted，PR #5 仍 merged；D001–D100、35 条稳定子 REQ 与既有优先级不因 PR #6 合并而改变。
- PR #6 交付的是文档、迁移影响评估与治理证据，**不代表已实现或验收 Flutter 客户端**。没有启动 M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移或部署。
- 当前后续状态同步工作仅更新文档权威状态；其独立 PR 将保持 Draft / 未合并，等待项目负责人审查。本次授权不包含批准或合并该后续 PR，也不授权启动客户端开发。

---

# 2026-10-17｜CR-APP-001 AGENTS 客户端基线澄清

仅在 AGENTS.md「架构与工程」原 D062/D068 技术段旁追加历史/当前基线说明，引用既有 CR-APP-001 / APP-DEC-07；原句、冻结需求、待决状态与历史证据不变。本次文档/知识检查及提交结果见 PR #6 本次补充说明；未开发、未启动 M0-03，人工验收仍 not_reviewed。

# APP-DEC-07｜HarmonyOS 后续适配决策补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认：**Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。** HarmonyOS 不属于当前 Android/iOS 首期实施范围；后续启动须另建实施任务、技术评估、测试和人工验收。[APP-DEC-07 登记](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md)；批准来源为本次用户明确指令，精确时刻/原消息永久链接未知留空。

本次仅登记与文档同步，不重做下方已完成的 reconcile，不修改 D001–D100 或 Android/iOS 迁移结论。APP-DEC-01～06 仍全部 pending_user_approval；本决策不授予任何客户端开发、M0-03、PR #6 合并或人工验收权限。下方整合记录按其原时点保留；本补充只追加平台规划及客户端无关的架构约束。

本次文档交付对象为 APP-DEC-07 决策登记及必要同步；未启动客户端实施。检查结果与完整改动清单见[本次验证报告](docs/reviews/CR-APP-001/HARMONYOS_VALIDATION.md)，历史 reconcile 验证结果不冒充本次结果。完成后停止，等待项目负责人人工审查。

# CR-APP-001-RECONCILE｜当前整合状态

本轮仅将最新main通过普通Git Merge整合到既有PR #6分支并复验。核验main：`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6起点：`09f32148f396d763fb0762848127c94164709c23`。当前事实以本节及[整合记录](docs/reviews/CR-APP-001/RECONCILE_REPORT.md)为准。

- **M0-02 accepted，PR #5 merged**（GitHub实际合并时间2026-10-16T14:09:56Z）；SC-01～SC-06均approved，35条稳定子REQ，原14候选11 P1 / 3 P2 / 0 pending。原始产品批准、后来文档人验及PR合并分别有证据；业务实现not_started、业务测试not_run不变。原消息精确时刻未知仍null。
- 用户已确认 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七类/五栏、奶油手绘UI、黄色卫衣白兔局部插画及P0/P1/P2和M0–M6治理保留。原小程序技术原文属于冻结历史，不覆盖已确认方向。
- **APP-DEC-01～06全部pending_user_approval**；SC-04小程序码替代未批准，原三分享P1及M2/M3/M6分期不回退。当前评估人工验收not_reviewed，评审人/时刻/证据null；[待决与风险门禁](docs/reviews/CR-APP-001/PENDING_DECISIONS.md)。
- 本轮首次适用检查已实际27/27组、43/43隔离负例、18/18知识源一致；最终暂存和最终HEAD另完整复验，结果及失败单独留证。旧16/16仅为旧交付或本次旧基线复测，不能代表整合后的验证结果。18份权威源整合后使用原生成器刷新知识包，生成HEAD不当最终提交。
- PR #6继续Open / Draft / 未合并；仅授权将main整合进本分支，不授权将PR #6合并进main或改为Ready。合并/后续任务/业务实现/云资源/数据库迁移/发布均不在授权内。完成后停止，等用户最终人工审查。

---

以下来自各固定提交的历史记录，旧not_reviewed/open/未导入等仅指当时；不得覆盖上方当前M0-02 accepted与PR #5 merged事实。

## PR #6 initial assessment snapshot (09f32148; historical)

# PROJECT_PROGRESS｜当前CR-APP-001独立平台迁移评估

日期2026-10-16（Asia/Shanghai）。本轮从实时main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`独立目录/分支开始：`D:/suyin/cr-app-001` / `docs/cr-app-001-flutter-impact`；无业务实现。

独立[Draft PR #6](https://github.com/wz901943-cmyk/campus-square/pull/6)已创建并回读，内容提交`f491cce114914e7f348ff9295f91baccabd19f5d`；完整远端树与本地验证暂存树相等，证据见[交付记录](docs/reviews/CR-APP-001/evidence/pr_delivery.json)。随后仅补PR交接与真实验证证据，最终HEAD以PR为准。当前16/16适用文档检查通过，人工验收仍not_reviewed；未合并或启动后续任务。

2026-10-16 当前受控变更层：用户已确认目标客户端为 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七分类、五栏导航、奶油手绘UI及黄色卫衣白兔局部插画、P0/P1与P2边界、M0–M6治理继续保留。原微信小程序文本按冻结历史/待修订设计阅读，不得覆盖此明确方向。具体登录/推送/分享替代尚待决定，合规上线未验证。

[CR-APP-001独立评估](docs/reviews/CR-APP-001/README.md)是当前唯一授权任务；不创建Flutter工程、不写业务代码、不启动M0-03及以后、不合并PR或部署。PR #5的SC-01～SC-06产品范围已approved，但open/draft/未合并、M0-02最终人验not_reviewed；SC-04小程序码替代局部待批，其他批准不得回退。其历史日期/URL未知保留null。

本轮交付100D逐项影响、新旧架构与依赖图、14项风险/阻断、官方要求与未核实项、60 FPS/真机Profile/低端安卓/图片列表/减少动态效果/iOS需macOS的验收建议、M0-00～15与M1–M6及文档变更建议。完整文件清单与真实验证见[评估入口](docs/reviews/CR-APP-001/README.md)和[验证报告](docs/reviews/CR-APP-001/VALIDATION_REPORT.md)。

状态分离：documentation_status=completed（评估文档）；implementation_status=not_applicable；validation_status以[机器结果](docs/reviews/CR-APP-001/evidence/validation_results.json)为准（仅文档）；platform_direction_status=approved；assessment_human_acceptance_status=not_reviewed；deployment_status=not_run。没有业务代码/Flutter工程/平台真机/商店提交/迁移/部署。检查通过不等于性能或合规通过。

PR #5在本轮启动回读open/draft，HEAD `a6f191f6d7f752a6fdca531bd63e4c36f305d6fd`，reviews/comments为空。M0-01后续验收在该PR文档中有用户转述，不因PR #4合并自动推断。M0整体仍未验收；旧下文是此前时点快照。

Git直连/本地clone受凭据与Git shell权限失败，本轮复制可读本地Git对象到独立目录检出main基线；只改本任务Git库，原工作区只读。采用已连接GitHub精确对象/快进独立分支交付；命令失败与路径不可访问限制保留，不声称D:/Projects/campus-square前后一致。

独立PR/最终HEAD以[交付记录](docs/reviews/CR-APP-001/evidence/task_record.json)和远端回读为准，知识包生成HEAD只是检出基准；外部ChatGPT附件未替换。待确认APP-DEC-01～06，阻断点详见风险表。停止在用户审查，不合并、不进入下一任务。

---

以下为CR-APP-001之前的历史时点记录，不覆盖上方当前状态。


---

## main M0-02 delivery snapshot (428dd210; historical execution text)

# M0-02 合并前最终复验（2026-10-16）

- 任务 `M0-02-PREMERGE-VERIFY`：最新远端起点 `deedf8c99bb943a0c80f9933ca85d4249c6ed307`，main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；仅复验、派生知识包必要修复及既有PR #5证据交付。
- 本次重新运行已取得14/14组适用文档检查、22/22组隔离文档负例和18/18知识源正文/索引一致，另9组当前任务验收门禁负例通过；初测/换行修复中间失败与旧M0-01实际exit1单独保留。最终准备文件再次完整检查，见[本次复验报告](docs/reviews/M0-02/PREMERGE_VERIFY_20261016.md)，实际命令/退出码见其新证据。
- 当前任务human_acceptance=accepted、六组产品scope=approved；原14候选11P1/3P2/0pending、35ID/来源及业务not_started/not_run不变。历史scope_approval_record中的not_reviewed按原事件保留；pr_merge_authorization与next_task_authorization仍null。
- 现有Windows生成器恢复知识快照CRLF序列化，修复LF快照导致原有四行Markdown换行空格被当新增空白的问题；原18源正文、生成器、检查脚本、原件、旧证据均不改写。必要修复提交 `532067612c5c586c22baa0e22efafe7d367d74e2`；最终证据提交以PR实时HEAD为准。
- PR #5继续Draft/未合并，结论ready_for_merge_review仅供用户决定是否合并。PR #6五份共享管理文件均有临时文本合并探针冲突，未改其分支；客户端方向及APP-DEC-02仍走独立受控处理。M0整体/业务/平台/上线未通过，本轮停止，不合并、不启动M0-03及后续。

---

以下为复验前各时点记录，旧未重跑/待验收状态不覆盖上方当前复验与已有用户验收。

# 当前状态：M0-02 最终人工验收通过（2026-10-16）

- 用户已在当前ChatGPT对话明确确认M0-02最终人工验收通过：[人工验收登记](docs/reviews/M0-02/HUMAN_ACCEPTANCE_20261016.md)、[GitHub PR #5批准记录](https://github.com/wz901943-cmyk/campus-square/pull/5#issuecomment-6215375249)；任务当前`human_acceptance_status=accepted`。SC-01～06原产品范围批准及35条子REQ保持不变（原14候选11P1/3P2）。
- [PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5) 仍为Draft/open/未合并；main在登记前核验为`9d58836f5fc08e9040b6cb9fa86cccec72de55bc`。合并授权仍为空，不启动M0-03及后续任务。独立Flutter迁移评估PR #6仍待单独审查和合并决定。
- 原14/14适用文档检查和22/22负例为验收**之前**记录的真实结果；本次仅登记用户批准，未在Codex原Windows工作区重跑完整Python检查，未执行业务六层测试、构建、真机、数据库迁移或部署。历史报告的`not_reviewed`与失败记录按其时点保留；当前状态以上述批准证据为准。M0整体未验收。

---

以下为人工验收前的活动/历史状态快照，以上方新增记录为当前依据。

# PROJECT_PROGRESS.md

## 当前状态：2026-10-16 M0-02 六组范围批准登记

- 当前用户明确报告ChatGPT完整SC-01～SC-06方案后的“全部同意”，并在本次指令逐项重述、重申批准和授权登记/验证/更新既有PR。真实来源见[批准记录](docs/reviews/M0-02/evidence/scope_approval_record.json)，原消息未独立获取，原批准精确日期/时间/独立URL未知保持null。此次产品范围批准不代表M0-02最终人工验收。
- main启动回读仍为 `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；分支 `docs/m0-02-v1-scope-closure`，本轮起点 `06775ecc02c9fd3b8a26d3b8e6f1b9daa8eb52df`；沿用[Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)，无新分支/PR，最终HEAD从Git/PR回读。
- 六组产品范围现approved：P1最小评价/记录/我的入口；评论核心P1、@/图评/高级排序P2；私信图片P1；三分享P1且M2主要实现/M3联动/M6实际验证；反馈M4开发/M6运营；5星、4/5星好评及有效评价分母/零样本/有效唯一性/正式无效排除。匿名、权限、文件安全和可靠性P0不下调。
- 35个稳定子REQ与11父D保留，原14候选逐项转approved（11P1、3P2，pending0），其他21条保留基线来源性质。P2批准仅为分期，不是未定义细节已批准，不计首版分母。详见[批准矩阵](docs/reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md)。
- 更新DECISION_LOG、PRD和优先级的批准追加层，不改原100D选择/来源或旧行号；新增[后续任务映射](docs/reviews/M0-02/APPROVED_TASK_MAPPING.md)，原TASK_BACKLOG保留。五Word仍旧归档版本，未改版/渲染；原件、M0-00/01及此前验证/复核证据保留原字节。
- 本轮适用文档验证14/14组、22/22隔离文档负例已真实通过（退出码0）；新检查器增加六组批准/统计规则及负例，旧M0-01与此前M0-02的pending假设实际失败另留新文件，不覆盖旧结果。[本轮验证报告](docs/reviews/M0-02/VALIDATION_REPORT.md)区分当前结果与旧时点结果，知识包已用原脚本生成并核对18源，最终状态/文档更新后再次复验。
- 当前documentation_status=completed；validation_status=passed（14组适用文档检查/22类隔离负例，非业务测试）；scope_approval_status=approved（六组产品子范围）；human_acceptance_status=not_reviewed；implementation_status=not_applicable；deployment_status=not_run。子REQ业务实现not_started、业务验证not_run；没有业务代码、微信联调、迁移或部署。
- 停止点为用户审阅本轮文档/证据并单独人工验收M0-02。D045撤回/删除/搜索/图片预览、未读提醒、反馈截图等残余项继续来源追踪，未重新分P；合同/数据生命周期/争议工作流/真实平台检查和历史风险未整批关闭。PR保持Draft，不合并，不启动M0-03。

## 以下为06775ecc及更早交付时点的历史进度

下方14pending、SC待批准、旧验证统计等仅描述此前时点，不覆盖上方当前批准登记；旧证据哈希保持原值。

# PROJECT_PROGRESS.md

## 当前状态：2026-10-16 M0-02 独立复核与本地续验

- 用户在本次ChatGPT会话单独明确“我授权”启动 **M0-02文档范围工作**，不包括候选P级取舍自动批准、PR合并、M0-03或部署；原话准确时间/独立永久URL未知，不填造。
- 用户明确表示M0-00和M0-01均已人工验收通过；GitHub PR #4已于2026-10-16T02:11:44Z合并，main核对起点为 `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`。本节为后续当前事件；下方M0-01交付时“待人工验收、PR未合并”等文字按其历史时点阅读。
- 本轮在既有分支 `docs/m0-02-v1-scope-closure`、[Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)继续；main实时回读仍为 `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`，续验检出起点为 `a7c69f9cc56c6b6442c4fd31b584a5ed43a22c4d`。最终提交以Git/PR实时head为准，不把知识包生成基准当最终交付SHA。
- 独立目录 `D:\suyin\m0-02-scope-closure`，保护其他任务工作区；Git直连因TLS/凭据失败，改用已连接GitHub读取精确Git对象并校验SHA，本地 `git fsck`真实通过；连接限制及API回读见[传输证据](docs/reviews/M0-02/evidence/git_transport.json)。未创建新任务或新PR。
- 35条子REQ已独立逐条核对父D、来源、候选P、阶段、依赖和验收；14条候选保持pending，其余21条为来源映射且不表示子REQ已经人工批准。[独立复核](docs/reviews/M0-02/INDEPENDENT_REVIEW.md)保留7项发现与修复复验；修复双方确认评价资格、图片可靠性条件、管理员评论删除、敏感反馈不公开、阶段候选和工程约束溯源；不改原D001–D100。
- 适用文档验证13/13组、18项知识源和12类隔离负例已真实通过；初测保留知识包过期和负例设计错误的失败；旧M0-01检查器不适配新分支/白名单的失败单独保留。来源/历史/五Word/100D、链接/JSON、18源知识、范围/敏感信息与隔离负例的最终结果见[验证报告](docs/reviews/M0-02/VALIDATION_REPORT.md)，不作为业务功能测试。
- M0-02当前：documentation_status=completed（候选文档与独立复核交付）；implementation_status=not_applicable；validation_status=passed（13组适用文档检查、12类隔离负例，非业务测试）；human_acceptance_status=not_reviewed；approval_status=approved（仅M0-02文档/检查/修复/既有PR交付）；scope_approval_status=pending；deployment_status=not_run；blocker_status=partially_blocked。SC-01～SC-06、14条候选及残余原子项范围仍待用户确认，受影响范围签署停止；M0整体未通过，不执行M0-03。

## 以下为M0-01交付时的活动快照与更早历史

以下未合并/待人工验收/尚未启动M0-02等表述按当时状态阅读；当前状态以上方M0-02补记与本轮任务记录为准，不改M0-00/M0-01历史审查文件或旧哈希。


版本：V1.0 文档基线。更新时间：2026-10-16（M0-01来源与追踪登记交付）。主进度记录依据 D068、D070–D071；GitHub Issues/Projects用于具体任务，未配置项不计作完成。当前状态优先于下方明确标注的历史时点记录，不因计划存在计作实现。

- 远端候选审阅入口：[M0-02 Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)，真实状态open/draft，未合并；不视为产品取舍或验收通过。

## 当前工程状态

- 私有仓库 [wz901943-cmyk/campus-square](https://github.com/wz901943-cmyk/campus-square) 已存在，默认分支main。知识库整理PR #1已合并，核对基准为 `25ce87f5c78bcd4c0fa96eae7febb4583a066ea5`。
- [PR #3](https://github.com/wz901943-cmyk/campus-square/pull/3) 已于2026-10-15 21:06:54（Asia/Shanghai）合并，merge/main任务起点为 `ddd80c01f4442d820593e961e6999f77894e0aad`；首个原样导入提交为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`，整合提交为 `feb70a715e8e96cc6c8d00cc8760306b0fde5a5c`。
- 用户于2026-10-15明确人工验收M0-00三份审查材料、任务拆分及相关证据，并单独授权M0-01；[批准评论](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)作者为 `wz901943-cmyk`，评论留存时间22:26:51（Asia/Shanghai），不冒称人工审查的精确发生时刻。M0-00材料验收与PR合并为独立事件；17项风险及候选范围继续保留。
- 当前仅执行M0-01，独立克隆 `D:\suyin\m0-01-baseline-trace`、分支 `docs/m0-01-baseline-trace`；文档登记已交付、适用检查通过，真实检查见[M0-01验证报告](docs/reviews/M0-01/VALIDATION_REPORT.md)，自身人工验收为 `not_reviewed`。M0整体未通过，M0-02～M0-15及M1–M6未启动。
- 无业务代码、数据库迁移或部署成果；其他本地分支的未提交工程骨架不属于本次交付，原工作区未切换或覆盖。未创建批量Issue/Projects，不将已有PR或Issue计为M0-13已完成。

## 基线与来源

| 项目 | 状态 | 依据／限制 |
| --- | --- | --- |
| 首轮设计 D001–D100 | 已恢复并形成文档资料 | 用户提供分享对话；D100 反复选择 C |
| V1.0 设计冻结机制 | 已决定 | D100；核心变更须用户批准 |
| D029 编号说明 | 已记录来源歧义 | 用户误写第28题但谈 UI C；助手明确按29 C，保持28 A |
| 首版 P0/P1 与后续 P2 | 已分开记录 | D059、D098；不是100项全部首版实现 |
| 文档和仓库模板 | 已编制，交付以实际文件为准 | 不等于 Monorepo 或 CI 已建立 |
| 技术目标 | 已确定 | D062、D063、D068、D078 |
| 具体版本、阈值、留存期、告警、恢复目标 | 实施待确定 | 不编造数值或认定通过 |

## 里程碑状态

| 阶段 | 原定义 | 实施／验证／人工验收 | 状态 |
| --- | --- | --- | --- |
| M0 | 工程准备：文档、架构、数据库、Monorepo | M0-00材料已人工验收；仅M0-01获单独授权，本轮文档已交付、适用检查通过，自身待验收；未开展工程骨架 | 准备中，整体未通过 |
| M1 | 账号与认证：微信登录、学生认证、后台审核 | 均未开展 | 未开始 |
| M2 | 校园信息广场：七类、发帖、搜索、审核 | 均未开展 | 未开始 |
| M3 | 社交与消息：评论点赞关注私信通知 | 均未开展 | 未开始 |
| M4 | 校园场景与管理：失物活动运营 | 均未开展 | 未开始 |
| M5 | 集成测试与上线准备 | 均未开展 | 未开始 |
| M6 | 合规审核后校园试运行 | 未获上线批准，未部署或邀请用户 | 未开始 |

## P0/P1/P2 当前情况

P0 与 P1 均仅有设计和任务拆分，尚无业务代码、业务测试或验收证据。P2 保留后续路线；增强聊天、完整组织、高级主页、建议投票、复杂运营自动化和增强分析不计入首版必做。

当前不计算实现完成率。将来分母采用已批准首版需求清单，报告实现、验证、人工验收分别覆盖多少条；不得把100项设计决定作为首版功能完成率分母。

## 当前任务与后续任务

| 任务 | 状态 | 交付／证据要求 |
| --- | --- | --- |
| 恢复原分享对话及100项选择 | 已完成资料提取 | 静态数据解析；来源与编号保留 |
| 五份 Word、Markdown、ZIP 资料包 | 文档交付 | 查看实际交付清单；排版核验不计业务测试 |
| GitHub仓库与知识资料 | 私有仓库已存在，PR #1与PR #3均已合并 | 见上方真实仓库、PR与提交记录 |
| 工程Issues/Projects任务 | 此前记录尚未配置；本轮未创建，未全量重新核验 | 不把同步PR计作M0-13已完成 |
| M0-00审查材料 | 2026-10-15用户明确人工验收通过 | 批准评论及本轮批准快照；原三份审查文档与历史证据保持原样 |
| M0-01来源与追踪登记 | 已授权，文档已交付、适用验证通过，自身待人工验收 | 来源、追踪、冲突、状态规则及本轮真实证据；不启动M0-02 |
| M0 构建与质量检查骨架 | 未开展 | 复现说明、检查结果、人工验收 |
| M1–M4 核心实现 | 未开展 | 按批准任务执行闭环和测试 |
| M5 质量与合规验收 | 未开展 | 不预填通过或资质结论 |
| M6 部署与试运行 | 未开展 | 用户最终批准与真实环境记录 |

## 审批与上线条件

| 对象 | 状态 | 审批人／时间／证据 |
| --- | --- | --- |
| 本轮第100项基线策略 | 用户已选择 C | 原对话及本轮请求 |
| M0-00材料人工验收 | 用户已明确通过 | wz901943-cmyk；用户确认日期2026-10-15；PR #3评论6194460372，详见批准快照 |
| M0-01执行授权 | 用户单独授权 | 同一评论及本次用户明确指令；不含后续任务 |
| M0-01 / M0整体人工验收 | 均未通过 | 本任务待验收；M0整体未申请；评审人/时间/证据为空 |
| 重大需求变更 | 当前未发起 | 空 |
| 主体／类目／备案／微信平台审核／学校授权 | 未核验 | 空；独立运营，不暗示学校支持 |
| 最终上线批准 | 未申请／未获得 | 空 |
| 正式部署 | 未执行 | 空 |

## 更新字段与规则

任务记录 Issue ID、需求 D/REQ ID、基线、M 阶段、P 优先级、负责人、PR、实现、测试、人工验收、审批、部署、证据和阻塞项。每次工作后同步文档与任务；失败和遗留项保留，核心变化关联变更单。自动一致性检查仅辅助发现遗漏，真实测试与人工验收不能省略（D092–D093）。

当前停止点是完成M0-01文档与适用验证、提交独立PR，等待用户人工审查及验收；不自行合并，不启动M0-02。M0-00验收和M0-01授权均有后来明确记录，不再因旧快照待验收而重复阻断。本文件不授予正式部署、真实数据删除或破坏性迁移权限。


本轮补充确认 2026年10月14日：用户明确选择暂写“本校”，校名待配置。原D003及来源证据中的具体校名只作为历史原文，不代表当前目标配置；单校服务范围保持不变。该明确指示适用于全部文档与未来实现。

## M0-00 工程启动审查（2026-10-15）

以下为审查时记录。其“非Git目录、未访问远端、未创建PR”等表述只描述当时的资料目录和审查范围；现在的仓库/PR状态以上方“当前工程状态”为准。历史三份报告及证据原文未修改。

- 已完整阅读用户指定12份文件，补读相关工程资料并定向核对来源证据；审查材料已编制，待用户验收，M0整体仍为准备中。
- 交付：[审查报告](docs/reviews/M0-00/REVIEW_REPORT.md)、[风险清单](docs/reviews/M0-00/RISK_REGISTER.md)、[逐任务执行顺序](docs/reviews/M0-00/TASK_EXECUTION_ORDER.md)及证据目录。
- 实际结构核对：矩阵100个唯一决策ID、无缺号/重复，PRD选择字母与矩阵一致；输入原包manifest的24项哈希全部匹配。这不是业务测试、语义无冲突或人工验收结论。
- 主要待定：D014评价信用、D024完整评论及私信图片首版子范围；UI参考图来源/普通兔子插画边界；匿名和权限合同；数据库遗漏与阶段前置；技术参数和真实外部授权。
- M0-01–15为建议拆分，均未开始，未写回原任务清单或创建GitHub任务；用户未批准的候选范围不视为冻结基线变化。
- 未编写业务代码，未执行构建/业务测试/迁移/设备预览/外部联调，未访问生产或创建Issue/PR。当前目录实查非Git工作区；远端账户状态未核验。
- 人工验收：待验收；验收人/时间/批准证据为空。下一步停在本轮验收门禁，未开始M1–M6。
- 原进度与CHANGELOG已保存输入快照；原资料包manifest保留为输入包清单，本轮新增/更新文件由独立输出清单记录。

## 2026-10-15：GitHub知识库整理与PR #3同步（历史时点记录）

以下为PR #3合并和后来M0-00验收前的记录；其待审状态不覆盖上方已核实的当前事实。

- 恢复原有知识库整理事实：V1.0 Markdown已经提升至仓库根目录，五份Word位于 `docs/original_word/`；共享背景、交接、模板和知识脚本已入库。PR #1的整理已合并，不能继续写成尚未导入或待创建仓库。
- PR #3原样同步34份来源文件；初次提交新增9、修改4、删除0，旧仓库独有21份文件保留，Git历史未改写。
- 人工审查发现4份管理文档信息回退，本轮获准整合AGENTS/README/本进度/CHANGELOG，修正HANDOFF和SYNC_POLICY，并刷新现有静态知识包；不是M0-01或其他开发任务。
- 原始34份本地资料不变；活动文件相对来源的4项实际差异、导入提交和新哈希另行登记。`docs/reviews/M0-00/` 八个历史文件及全部旧哈希快照不改写。
- 适用检查和实际结果独立记录于 [PR #3文档验证](docs/sync/evidence/pr3_management_validation.json)，来源比较见 [差异登记](docs/sync/PR3_MANAGEMENT_INTEGRATION.md)。没有业务测试、人工产品验收、部署或上线通过记录。
- 当前停止点：PR #3待人工审核和合并决定；M0-00待人工验收；本轮文档修正本身也待人工验收，批准人/时间/证据为空。

## M0-01登记与交付状态

本轮来源基准、实际命令和结果以[来源登记](docs/reviews/M0-01/BASELINE_SOURCE_REGISTER.md)、[验证报告](docs/reviews/M0-01/VALIDATION_REPORT.md)和[任务状态](docs/reviews/M0-01/evidence/task_record.json)为准。独立[PR #4](https://github.com/wz901943-cmyk/campus-square/pull/4)已创建并回读，目标main、分支 `docs/m0-01-baseline-trace`，内容提交 `212c016aebc43cc5208e10dea91048f8cbe5f2dc`；随后仅补交接元数据，最终SHA以PR实时head为准。PR尚未合并，任务人工验收待进行。原始资料、五份Word、D001–D100及M0-00历史材料不改写；新批准事件另存，DECISION_LOG不制造新产品决策。文档/实现/验证/人工验收/授权/部署/阻断分别记录，不能由一个completed覆盖。


---

## 来源：HANDOFF.md

# 2026-10-18｜M0-12 本地质量检查与CI入口

当前交付补充：精确工程提交501d274的20项检查全部通过；发布被自动审批阻断，尚未上传文件/创建PR或运行远端CI。须负责人明确批准完整发布清单到既有私有仓库wz901943-cmyk/campus-square，并创建Draft与运行无秘密基础CI；不绕过、不合并。见[当前验证状态](docs/reviews/M0-12/VALIDATION_REPORT.md)。下方“交付Draft”描述计划，不是已创建事实。

负责人“那你开始吧”明确启动M0-12。实时main基准为已合并PR #26的 `4e4fdd87b6306ae744cec3bd4f8c7d471d70f998`，独立分支 `feat/m0-12-quality-ci`。PR #26已合并，旧“不合并/不进入M0-12”属于当时停止点；本轮只替代当前工程质量任务的启动限制，产品/隐私与后续阶段门禁继续。

[交付入口](docs/reviews/M0-12/README.md)提供统一质量入口：Ruff格式/静态、Mypy类型、Prettier与Vue类型构建、Dart/Flutter检查、现有设计合同和匿名白名单、需求关联、有限秘密识别及Python/npm/Pub依赖公告审计。六层适用范围明确，241业务用例仍全部not_run，不宣称业务覆盖率。[实际验证](docs/reviews/M0-12/VALIDATION_REPORT.md)逐项记录失败修复、本地与远端结果，配置存在不当CI通过。

CI仅现有仓库的无秘密基础检查，contents:read、固定完整Action提交、单个标准临时runner/30分钟；安全元数据artifact保留7天，不上传含代码片段的原始子进程日志。未改main保护/敏感权限；本轮观察main protected=false，未声称仓库已经强制禁止绕过合并。无部署、Apple/签名、真实资料、采购或新服务账户。

本轮交付中文Draft PR，独立人工review仍not_reviewed，不自批GitHub APPROVE或M0整体验收，不合并或自动进入M0-13～15/M1。20外部缺口、3合同缺口、14风险和原APP待决保留。工具/新增开发依赖及原空壳格式调整属于当前工程细化；无新产品决定，不改决策日志或历史来源。完成当前检查与PR交付后停止。

<!-- M0_12_CURRENT_END -->

以下为M0-11及更早历史正文，原始字节保留；旧未合并和未启动状态按当时阅读。

---

# 2026-10-18｜M0-11 云端 iOS 模拟器构建补证

当前工程范围验收：engineering_scope_accepted_ios_simulator_build_verified。负责人按指导在Codemagic手动运行一次构建，随后提供结果/命令/SDK/机器日志截图与Runner.app.zip。构建输入为PR #26原提交f76f30f0ebe374545dbfde3ef8c22a3c219f3241；Flutter3.47.5/Dart3.13.4、Xcode26.6（17F113）、CocoaPods1.16.2，实际命令flutter build ios --debug --simulator成功。下载ZIP完整性及x86_64/arm64的iOSSimulator目标已实际核验。[补证与证据边界](docs/reviews/M0-11/CLOUD_IOS_BUILD.md)。

本次仅同步文档和脱敏结构化证据，不改工程代码/锁，不把原提交的编译称为更新后文档HEAD重建。完整原始日志、云端framework/engine精确提交、macOS完整版本及云端锁前后对比仍缺；模拟器启动、设备目标编译、真机、分发签名与TestFlight未验证。工程范围通过不等于M0整体或上线批准；241业务用例not_run，20外部缺口/3合同缺口/14风险及原APP待决继续保留。

本轮授权是更新并复验中文Draft PR #26，保持Draft、不合并、不改Ready，不进入M0-12～15/M1，不另触发云构建，不访问Apple/签名/付费/生产。独立人工review仍not_reviewed，不提交GitHub自批APPROVE。原202文件发布时的pending状态和32条运行记录为历史事实，以下原文保留。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 2026-10-18｜M0-11 本机工程骨架与可复现基础构建

负责人“好，开始下一步吧”启动M0-11，并选择“本机隔离搭建（推荐）”。基准main为已合并PR #25的5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。[本轮入口](docs/reviews/M0-11/README.md)与[验收状态](docs/reviews/M0-11/ACCEPTANCE.md)。本轮新授权替代下方旧“不启动M0-11/不建工程”的当时限制。

已建立Flutter Android/iOS空壳、Vue3管理端、FastAPI技术健康入口和worker包边界及真实依赖锁。Windows后端6项、Flutter分析/1项渲染、管理端构建与HTTP、Android debug APK及干净目录复现有实际成功证据；两个本机独立Linux引擎各6项基础用例、HTTP、Redis/Celery prefork合成闭环和双向隔离通过，探针/合成卷清理，引擎已停止。无M1业务、SQL迁移、CI、生产或真实学生数据。

仅本机工程交付具备证据，local_scope_ready_ios_native_build_pending；iOS尚无macOS/Xcode原生编译、签名和真机证据。Flutter3.47.5/Dart3.13.4实际配对锁定不批准最低OS/设备/iPad正式支持或性能预算。仅APP-DEC-05构建资源方向获批，其他APP待决、20外部缺口/3合同缺口/14风险及241业务用例not_run保持。本轮不自动接入云构建、采购、Apple账户、签名或发布，不进入M0-12～15/M1，不自批独立人工review或整体阶段验收；中文Draft交付实际状态以GitHub回读为准。

<!-- M0_11_CURRENT_END -->

以下为本轮前历史正文，保留原始字节。旧Draft/不合并/未启动只描述各自时点；原产品、隐私和审批约束继续有效。

---

# 2026-10-18｜APP-DEC-05 云端 iOS 构建方向受控登记

负责人已确认：iOS优先云端macOS + Xcode，Windows主要Flutter开发，优先现有iPhone真机测试；现有iPad作适用兼容验证，不自动扩大V1.0正式支持；实体Mac仅必要时备选，无当前采购计划。**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。**

基准main 9d8a0da94077c7423efd05ab311cd48669b21ece（PR #24已合并）。[登记与比较](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/README.md)、[原文与分项状态](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/owner_direction.json)、[最低成本路线](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/LOW_COST_PLAN.md)。供应商只为候选，最低OS、完整设备矩阵/iPad正式支持、性能及预算未定；APP-DEC-01/02/03/04/06待批，07原规划不变。D/SC/P级、匿名权限、数据政策与14风险保留。

仅文档/官方资料核验，分支docs/app-dec-05-cloud-ios-build交付中文Draft PR，human_acceptance=not_reviewed。最新指令不授权合并或改Ready，替代旧任务自动合并惯例；完成后停止。M0-11只读后已停，本轮不恢复；不建Flutter工程/CI/云任务，不购Mac、不开付费服务或Apple会员，不访问Apple账户/证书/私钥、不新增生产Secrets，不签名/上传/发布。241业务用例not_run，20外部缺口和3合同缺口保留。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-18｜M0-10 测试设计与M1–M6依赖修正

- 负责人“开始下一步吧”启动本轮，沿用委托助手验收及检查/审查通过后普通合并指令，仅当前测试/依赖准备设计。实时基准PR #23已合并`b7309f22e539f0ed290f40e571dcc6a3dc4729d1`，独立分支`docs/m0-10-test-design`；M0-09的23/23与37静态检查作为历史证据，不冒称本轮业务重跑。
- [M0-10入口](docs/reviews/M0-10/README.md)：241条六层计划用例、35扩展REQ与100D路线、18旧用例对应、57节点/191依赖、7阶段门禁、8类计划环境与8项测法/待批阈值。所有业务用例not_run、实际证据和执行人空；35不是全项目分母，静态完整不当功能通过。当前：设计交付委托验收通过；业务用例全部not_run；实际检查/审查见[验证](docs/reviews/M0-10/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-10/FINAL_ACCEPTANCE.md)，精确提交另复验。
- 审查补充[依赖修正](docs/reviews/M0-10/DEPENDENCY_CORRECTIONS.md)：responses基础未来phase60→40以落实既有M2响应，真实双方完成/评价仍M4；原M0-08目录/证据字节不改，M0-14首批27不扩。M1私有文件/生命周期、M2审核/帖子举报、M3图片/评论会话举报、M4反馈/M6运营前置明确；无环不等于阶段就绪。
- 搜索全筛选、公告读写、处罚申诉3项新合同缺口保持open；M0-09的20外部缺口、6APP/14平台风险及G-IDENTITY/ADMIN/FORM/FILE/DATA/HISTORY/SCENE/REVIEW继续。M0-07用途期限和原D/SC/UIC/P级保留，D044保留分支B06不解除。不自批性能/设备/预算、权限或新阶段承诺。
- 没有运行环境/CI/工具安装、业务代码、SQL迁移、真实API/并发/设备/恢复、真实学生资料、采购或生产操作。先中文Draft，验收及检查后核对精确远端HEAD/base/文件/评论/检查，按授权普通Merge；不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-11/M1，下一项M0-11工程骨架与可复现基础构建须负责人单独启动。

<!-- M0_10_CURRENT_END -->

**以下为M0-09及更早历史正文，原字节保留。PR #23已实际合并；旧不启动M0-10仅约束当时，本轮已由负责人单独启动。其他产品/隐私/敏感权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-09 三环境、外部服务与授权清单

- 负责人“下一步吧”及后续“继续”启动本轮M0-09；沿用“你帮我验收了就行”的委托验收与检查/审查通过后普通合并指令，仅当前文档任务。实时基准PR #22已合并`dea76eefcc8d3043d73d6941b9f4429286a9b7c3`，独立分支`docs/m0-09-environments`。M0-08精确合并HEAD 20/20是历史证据，本轮不冒称重跑其模型测试。
- [M0-09入口](docs/reviews/M0-09/README.md)提供3个非运行环境profile、19项服务清单、12拟角色、9受控流向、20开放缺口、10类未报价费用模型、34书面场景与生产申请模板；46来源/35REQ保持。当前：设计交付委托验收通过；真实环境与服务尚未就绪，实际结果见[验证](docs/reviews/M0-09/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-09/FINAL_ACCEPTANCE.md)，精确提交及合并后另复验。
- 仅已授权GitHub仓库元数据/能力实际核验；其他账户、云/微信/Apple/Secrets不访问，人员/资源/价格未知保持null。秘密仅占位引用，未建VM/engine、Docker、三环境、真实服务或新CI；静态审计不等于网络/IAM/TLS/扫描/恢复通过。
- M0-07已批用途期限与原D/SC/UIC/P级、图片/历史证据保留；6APP/14平台风险、D044保留分支B06及真实身份/文件/专业条件继续有效。没有采购/新预算、真实数据收集、权限变更、生产访问/删除/迁移/部署或上线批准。
- 本轮先中文Draft，适用检查和委托设计验收通过后核对精确远端HEAD/base/实际文件范围、评论和检查，按既有授权普通Merge；文件实际数量以本轮发布清单为准，不复用M0-08的38文件单独授权。不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-10/M0-11/M1；下一项为M0-10测试设计与依赖修正。

<!-- M0_09_CURRENT_END -->

**以下为M0-08及更早历史正文，原字节保留。PR #22已实际合并；旧不启动M0-09仅约束当时，本轮已由负责人单独启动。其余产品、隐私、敏感权限和上线门禁继续有效。**

---

# 2026-10-18｜M0-08 数据模型设计交付委托验收通过

- 负责人“好，下一步吧”启动本轮M0-08，沿用“你帮我验收了就行”的委托验收及检查/审查通过后普通合并授权；仅当前任务。基准PR #21已实际合并`f3d228e14f151037c3d24a2d4c1d185103fbbbb0`，独立分支`docs/m0-08-data-model`。
- [M0-08入口](docs/reviews/M0-08/README.md)提供80个分期实体/558列、131外键、161项含临时CHECK的结构化行检查、27首批静态依赖、29事务合同，7分类/11表单、51API、35REQ及45条书面场景。64个合成目录/关系/容量检查已实际运行；完整最终检查及验收见[报告](docs/reviews/M0-08/VALIDATION_REPORT.md)和[最终验收](docs/reviews/M0-08/FINAL_ACCEPTANCE.md)，预验收20/20已实际通过，设计交付通过委托验收；精确最终HEAD另复验。
- M1私有files前置、公告/反馈任务归属、真实双方完成/互评、同帖/同会话/同申请人及正式占额明确；P2不落首批表。旧DATABASE_DESIGN原文/原图/历史证据和原D/SC/UIC/P级不改，M0-07已确认用途/期限及批准快照保留。
- 字典/迁移顺序为设计记法，未解析执行SQL、未建库/跑Alembic/真实并发/恢复/设备测试。6APP/14风险、D044保留分支B06、身份/文件/数据专业条件、敏感任务/MFA、G-FORM/G-SCENE/G-HISTORY/G-REVIEW不解除，不收真实材料、不自批敏感权限或上线。
- 本轮先中文Draft，经委托最终验收/适用检查后核对精确远端HEAD、base、文件、评论和检查，普通Merge，结果以GitHub回读为准。不自批独立GitHub APPROVE；完成本轮后停止，不启动M0-09/M1、真实删除、迁移、采购或部署。

<!-- M0_08_CURRENT_END -->

**以下为M0-07及更早历史正文，原字节保留。PR #21已合并；旧M0-07待PR或不启动M0-08只描述原时点，本轮由负责人单独启动。其余政策/隐私/权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-07 用途与期限已确认，设计交付委托验收通过

- 负责人“继续下一步吧”启动本轮，继而明确“确认 POL-01～08，按方案继续验收与合并”。[批准原文/精确方案快照与哈希](docs/reviews/M0-07/evidence/owner_policy_approval.json)单列，政策批准不推定真实资料收集、专业核验或生产操作授权。
- 基准PR #20已合并`08d421890bd9161faa66856f0263b9a38ff685f2`；独立分支`docs/m0-07-data-lifecycle`。[M0-07入口](docs/reviews/M0-07/README.md)交付25类数据、12类期限、8项已确认政策、12项文件规则、40条书面走查与58个合成模型检查；来源49项、35REQ不改，实际最终验收见[阶段出口](docs/reviews/M0-07/STAGE_EXIT_REPORT.md)。
- 设计交付已通过委托助手最终验收，确认后预验收18/18；确认前记录按历史保留，当前HEAD另复验。中文Draft PR经检查/审查通过后核对精确远端HEAD、base、文件、评论和检查，再按明确授权普通Merge；实际结果以GitHub回读为准，不自批独立GitHub APPROVE。
- G-DATA的负责人用途/期限前置已满足，主体/处理依据/告知/专业与未成年人核验、服务/身份仍待齐备，不收真实证明。D044保留分支与Apple张力B06仍open；6APP/14风险及G-HISTORY/G-REVIEW、敏感任务/MFA、M1私有文件前置不解除。原D/SC/UIC/P级、原图与历史证据保留。
- 完成本轮最终审查与合并后停止，不自动启动M0-08/M1、真实删除、迁移、采购或部署；文档/合成检查不作为API、文件扫描、设备、数据库恢复或上线通过。

<!-- M0_07_CURRENT_END -->

**以下为PR #20基准及更早历史正文，原字节保留。PR #20已实际合并；本轮M0-07已获单独启动和用途/期限确认，其他门禁按当前证据保留。**

---

# 2026-10-18｜M0-06 API、DTO与业务状态合同

- “好，继续下一步吧”授权本轮M0-06，沿用“你帮我验收了就行”的委托审查；随后“没合并的就帮我合并了吧”明确授权审查/适用检查通过后的普通PR合并。独立分支`docs/m0-06-api-contracts`，main基准`6e2dfae5b1ecd5cf05c7541d7087c8ab1cdb1091`。
- PR #19已在精确HEAD复验13/13、核对无评论/review/thread/check-run后按授权普通Merge，M0-05已进入main；原独立人工review仍未发生。旧“不合并/不启动M0-06”仅为历史停止点；本轮不篡改旧证据。
- [M0-06入口](docs/reviews/M0-06/README.md)提供51个HTTP操作、68个封闭schema、WS stored确认/补拉、23条状态事件约束与40条书面场景。70个合成正例通过、47个负例被拒绝；设计交付已通过委托助手验收，17/17组预验收检查通过。schema/示例校验不代表API/权限/数据库并发已实现或通过。[验收记录](docs/reviews/M0-06/evidence/acceptance_record.json)。
- 明确8类实施门禁：登录提供方、敏感审批/MFA、未定分类字段、文件传输/检测、数据用途/期限、请求预览/历史、场景资格/代申请、匿名评价投影。6APP仍待批、14风险open；D/35REQ/SC/UIC/P级、原图和历史证据保留。
- 本轮先Draft，助手受托验收及检查通过后，核对精确远端HEAD/评论/检查并按已获授权普通Merge；结果以GitHub回读为准，不预先宣称合并。独立人工review、M0整体、运行/设备/上线分别记录，无GitHub自批APPROVE。
- 本轮完成后停止，不自动启动M0-07/M1、Flutter业务、迁移或部署；下一项为M0-07数据政策/文件/生命周期设计。

<!-- M0_06_CURRENT_END -->

**以下为M0-05及更早时点历史原文，原字节保留。PR #19待合并/不得合并及不得启动M0-06已由本轮明确授权与实际合并更新；其他产品、敏感权限、平台、数据及上线门禁继续有效。**

---

# 2026-10-18｜M0-05身份、匿名与敏感权限设计

- 负责人“好的，你执行下一步吧”授权本轮，随后“你帮我验收了就行”明确委托助手验收；独立分支`docs/m0-05-permission-matrix`，实时main基准`758589ed7768f93ccbc4390f3a613bd97bb108ef`。PR #17/#18均已合并，M0-03设计为accepted_by_delegated_assistant；原素材/横幅和图标暂选不变。
- [M0-05入口](docs/reviews/M0-05/README.md)交付14种逻辑身份/上下文角色、40条权限规则、单帖/单会话匿名标识范围、敏感字段/任务/MFA/撤权规则和67条书面场景。实际检查与委托验收见该入口；不将文档走查记为后端越权测试。
- 本轮M0-05设计交付已通过委托助手验收（accepted_by_delegated_assistant），验收者Codex助手；独立人工review仍not_reviewed。[验收记录](docs/reviews/M0-05/evidence/acceptance_record.json)绑定实际检查与开放实施门禁。M0-04前置资料已核对适用，原独立人验/未运行项不篡改；会话三个候选数值不定稿。
- APP-DEC-01～06仍待批、14风险open。敏感调阅/追溯/赋权/解冻无实际审批配置则拒绝；具体请求/历史/代申请/匿名聚合与数据政策仍留后续合同，不借文档批准缺失的权限。
- 本轮交付独立Draft PR，任务启动及委托验收不推定合并授权；不自批GitHub APPROVE、不修改main、不强推、不自动启动M0-06/07、M1或Flutter业务/数据库迁移/部署。D/35子REQ/SC/UIC/P级及原图/历史证据保留。

<!-- M0_05_CURRENT_END -->

**以下为PR #18及更早时点历史正文，按原字节保留。旧“不启动M0-05”已由本轮明确授权更新；旧PR待合并或M0-03未通过只表示原时点。其他产品/敏感权限/平台/数据/上线门禁继续有效。**

---

# 2026-10-17｜M0-03 补充设计确认与合并授权

负责人针对“补充设计确认”和“PR #18 审查/合并”明确指令：“好，帮我把这两项做了吧。”本轮据此完成首页横幅的委托助手设计验收（accepted_by_delegated_assistant），App图标仍为用户暂定，不推断最终冻结或独立人工逐项批准。[审查/范围与合并停止条件](docs/reviews/M0-03-ACCEPTANCE/CLOSEOUT_REVIEW.md)、[本轮授权和审查记录](docs/reviews/M0-03-ACCEPTANCE/evidence/closeout/review_record.json)。

PR #18已获检查通过后的明确合并授权，按精确审查HEAD普通Merge；此新授权替代下方旧“保持Draft/不得合并PR18”要求，实际执行结果以[GitHub PR18](https://github.com/wz901943-cmyk/campus-square/pull/18)回读为准，不提前声称已合并。横幅源PNG/提示词、47素材、38参考图和历史验收均保留；最新设计确认见横幅manifest及本轮记录。

本轮结束后停止：M0-03原设计阶段验收保留，6APP待决/14风险及M0整体/运行设备/上线门禁不变，不启动M0-05/M1/Flutter业务开发。

以下为本轮前历史正文，原始字节保留。旧待确认/未合并/禁止合并仅约束各自时点；当前以本轮明确授权和实时PR事实为准。

---

# 2026-10-17｜M0-03 首页欢迎横幅补充

负责人“好，那你补一下吧”授权本轮补齐首页校园欢迎横幅。[交付目录与预览](docs/design/banners/home-welcome-v1/README.md)保存2172×724的透明PNG、实际提示词、来源/哈希与核验记录；左侧留给真实文字，右侧为黄色卫衣白兔及校园场景。当前为 generated_pending_user_visual_review，待负责人查看成品，不自批最终视觉。

[补充记录](docs/reviews/M0-03-ACCEPTANCE/HOME_WELCOME_BANNER_ADDENDUM.md)区分文件交付、静态预览、实际实施和设备验收；原47素材、38原图、App图标暂选和历史验收保持。只补本横幅，6APP待决与14风险保持；现有PR #18保持Draft/未合并，不启动其他插画批量制作、图标平台导出或后续工程。

以下保留本轮前的历史正文，原字节不改。

---

# 2026-10-17｜M0-03 App 图标用户暂选补充

- 负责人查看圆角效果后明确：“可以，暂定这个了，是不是要写进M0-03”。当前暂选「右下探头兔」：奶白兔头、浅杏底、暖灰五官，折耳、斜向构图与简约纸片质感；状态仅为 user_provisionally_selected，非最终冻结。
- [图标及来源](docs/design/app-icon/v0-provisional/README.md)保存方形设计源图、圆角效果 PNG、实际提示词和 SHA-256；[M0-03 补充记录](docs/reviews/M0-03-ACCEPTANCE/APP_ICON_ADDENDUM.md)说明确认范围。圆角图是 AI 编辑预览；正式平台尺寸、蒙版、安全区与设备效果留待实施时导出验证。
- 原47素材、38原图、历史验收与 UIC-P01～03/D/SC/P 级保持；不引入专属吉祥物或互动功能。M0-03 原设计阶段委托验收结论保留，6 APP 待决与14风险仍开。本轮仅更新既有 PR #18 的设计记录，保持 Draft/未合并，不启动后续实施。

<!-- M0_03_APP_ICON_PROVISIONAL_END -->

以下为本次图标暂选补充前的历史正文，按原始字节保留；旧“本轮”检查与验收对应各自时点。

---

# 2026-10-17｜M0-03设计阶段委托验收通过

- 负责人再次明确委托“M0-03你帮我验收了吧”。助手复查后给出**M0-03设计阶段 accepted_by_delegated_assistant**，见[最终验收报告](docs/reviews/M0-03-ACCEPTANCE/FINAL_ACCEPTANCE.md)和[验收记录](docs/reviews/M0-03-ACCEPTANCE/evidence/final_acceptance.json)。不是独立人工review或上线验收。
- 原素材缺口已用46个独立图标和1张已认可示例的普通背包白兔补齐，共47张透明PNG；[素材清单](docs/design/assets/v1/manifest.json)逐项绑定用途、来源、哈希和实际提示词。来源为负责人ChatGPT声明及后续明确AI编辑授权，不打包未知字体/第三方素材库。
- 38张原图及历史证据不改，36图最终确认保留；两主题各18角色、23参数与32色对结论保留。其余整页场景插画为参考，后续用到时再登记独立文件，不将全量装饰抠图或未来真机验证加作本阶段门槛。
- UIC-P01～03原批准、D/SC/P级不回退，6APP待决和14风险仍开。M0-04 PR #17已合并；M0整体、M0-04独立人验和上线不因此通过。
- 本轮在`docs/m0-03-acceptance`更新PR #18，保持Draft/未合并；不推送main、不强推、不启动M0-05/M1/Flutter业务开发。实际HEAD及PR状态以GitHub回读为准。

<!-- M0_03_FINAL_ACCEPTANCE_CURRENT_END -->

**以下保留本轮补齐素材前及更早的历史原文，原字节不变。旧“素材缺失/完整阶段未通过”描述当时；本轮47素材和最终委托验收结论以上节及所链证据为准，其余产品/隐私/平台/上线边界继续保留。**

---

# 2026-10-17｜M0-03委托验收最新状态

- 负责人“你帮我验收了吧”授权本轮受托审查，随后明确这批图使用“ChatGPT 图片生成”。[验收报告](docs/reviews/M0-03-ACCEPTANCE/README.md)及[机器记录](docs/reviews/M0-03-ACCEPTANCE/evidence/acceptance_record.json)为当前叠加结论。
- **设计规范及M0-03C具体视觉参数通过委托设计审查；完整M0-03仍未通过，待独立可复用插画/图标及对应来源用途记录补齐。** 接受两主题各18角色、23参数及指定配色数学结果，不把整页图当生产素材，不追加真机/独立人工通过。
- 36图原最终确认、38图/源文件/历史记录与D/SC/P级不改；UIC-P01～03原批准保留，6项APP待决与14风险仍开。新查看9图，全部38图做文件完整性复查，不冒称本轮逐图全量视觉验收。
- 当前main基准`6c8f401ce9a3282e1e3dc1e9d9988cab7d648f64`，M0-04 PR #17已合并。本轮独立分支`docs/m0-03-acceptance`，交付Draft PR；不自动合并或启动M0-05/M1/客户端开发。
- 本次验收者为Codex助手；不是独立人工review，也不是负责人逐数值亲自确认。原候选/旧not_reviewed字段按当时保留，当前设计结论以本轮哈希绑定记录为准。

<!-- M0_03_ACCEPTANCE_CURRENT_END -->

**以下为基准main及更早时点的历史原文，原字节保留。旧“生成工具未知/参数未审查”由上方新来源与委托结论补充；完整阶段缺口及其他批准边界没有自动解除。**

---

# 2026-10-17｜M0-04技术版本与基础参数准备

- 最新核验基准main为`c6b03d4a213ec7a994672ce668189a6510178e47`，PR #16已合并；负责人“好，下一步吧”及“继续”授权本轮M0-04，独立分支`docs/m0-04-technical-baseline`。
- [M0-04入口](docs/reviews/M0-04/README.md)：版本与锁定选择、依赖冲突修正、37项候选参数、单校设计schema、实际兼容/中文检索探针。28个配置负例与6个SQL查询通过；失败及受限条件单列，不冒充业务、设备、完整性能或上线通过。
- 本轮普通工程选择有记录；字段/会话/幂等等数值是有单位/用途/来源的候选，涉及身份/数据/业务的合同仍待后续审查。APP-DEC-01～06仍待批，14风险open，UIC-P01～03原批准不回退；完整M0-03仍未验收。
- Flutter SDK/Dart配对、Android/iOS及Linux Redis/Celery实际兼容未运行；中文trgm优化候选未选，基础参数化ILIKE与Windows Selector异步探针通过。[真实结果与限制](docs/reviews/M0-04/VALIDATION_REPORT.md)。
- 本任务人工验收仍not_reviewed、人员/时刻/证据空。交付独立Draft PR；当前阶段启动授权不被解释为新PR合并批准，不自批、不修改main。实际PR/HEAD以GitHub回读为准。
- 没有业务工程、业务迁移、Flutter/HarmonyOS开发、真实服务采购/生产访问/部署；探针仅仓库外隔离合成数据。完成交付后停止，不自动启动M0-05/M1。

<!-- M0_04_CURRENT_END -->

**以下为PR #16及更早时点的历史记录，原字节保留。旧“M0-04未启动”及旧任务停止文字仅描述当时；本轮M0-04已获单独启动授权，其他产品/视觉/素材/平台/人验门禁不因此改变。**

---

# 2026-10-17｜M0-03C视觉候选、三项产品批准与阶段核对

- PR #14、#15均已合并；本轮实际GitHub main基准`edff736d212379f7b393d31a4b228a8b593e408d`（PR #15合并提交），独立分支`docs/m0-03c-ui-closure`开展用户“帮我继续做吧”授权的M0-03C。
- 本轮在具体三项方案问题下收到“批准上述三项方案”：**UIC-P01标题、UIC-P02固定话题、UIC-P03人数/代申请规则均approved**。详见[方案及影响](docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)、[批准原文/提案哈希](docs/reviews/M0-03C/evidence/product_approval.json)和DECISION_LOG最新层；只改变这三项，旧待决保留为历史。
- [本轮入口](docs/reviews/M0-03C/README.md)：两主题各18色角色、23参数候选、16组件/30状态映射、32组指定色对数学计算，以及素材来源盘点和阶段退出核对。候选值尚未获具体视觉批准；无新UI图，不修改38张原图。
- 原36图全部user_confirmed_final，旧2图及其详细视觉验收、两个归档人验仍not_reviewed；原索引/来源、D/SC及M0-03A/B证据不改写。独立素材/字体和许可凭据未提供，完整M0-03仍未完成/未验收，见[退出报告](docs/reviews/M0-03C/STAGE_EXIT_REPORT.md)。
- 常规文档审查/检查及合并沿用用户明确授权：先Draft，助手审查无文档阻断且检查通过后转Ready，以预期HEAD普通Merge，不直接推送main或强推、不伪造独立人工review。实际合并状态及最终main HEAD以GitHub回读和最终交付为准，见[审查](docs/reviews/M0-03C/evidence/review_record.json)/[验证](docs/reviews/M0-03C/evidence/validation_results.json)。
- APP-DEC-01～06仍待批、14风险open；本轮批准不覆盖平台/视觉/许可/阶段验收。M0-04、Flutter/HarmonyOS、业务实现、迁移/部署未启动。本轮已授权审查/合并后停止，不自动推进下一阶段。

<!-- M0_03C_CURRENT_END -->

**以下是PR #15及更早时点原始记录，按原字节保留。旧PR #15待合并及UIC-P01～03相关标题/话题/人数“待决”只描述当时；当前PR已合并、本轮三项已批准。其余视觉/素材/APP/归档与阶段验收门禁不因上述批准或合并自动改变。**

---

# 2026-10-17｜M0-03B文字规范补齐及委托审查/合并

- PR #14已按用户新增明确授权，经助手文档审查与13/13复验后合并。当前GitHub main基准 `41a9c6fec5ac2f050f4a5779e4da5557c0ccc05c`；M0-03A原结果不改写，未虚构独立人工APPROVE review。
- 用户“你能不能帮我补齐”授权本次M0-03B页面/字段/组件/角色/异常状态文字规范；随后“你要是审查完觉得没问题就替我合并了”进一步授权检查及助手审查通过后合并本次文档PR。**该新授权替代旧任务的不得合并/保持Draft停止边界，仅限本次文档及PR #14依赖，不授权产品改动或客户端开发。**
- 分支`docs/m0-03b-ui-state-spec`以最新main为基准，先提交Draft PR，检查/审查通过后转Ready并按预期HEAD普通Merge；不直接推送main或强推。合并结果/最终main以GitHub实际回读及最终交付为准，本段不预先宣称本次新PR已合并。
- [M0-03B入口](docs/reviews/M0-03B/README.md)：35个页面族含11表单、16组件、17动作、30通用状态、8类角色；38图及19审计状态组均有对应，原13项发现逐项写明处理/剩余边界。常规审查由助手承担，见[审查记录](docs/reviews/M0-03B/evidence/review_record.json)与[验证报告](docs/reviews/M0-03B/evidence/validation_results.json)。不把助手审查写成独立人工验收。
- 36图仍user_confirmed_final，另2张旧图及not_reviewed视觉验收保留；两次归档人工验收仍not_reviewed。原图/索引/来源、既有产品决定/P级、旧规范和历史证据不改写；APP-DEC-01～06仍待批，14风险open。标题、标签字典、多人占额、参数及素材/深色配色仍按明确的批准/待决性质处理。
- 本次补齐的是文字规范，完整M0-03未完成；M0-04、Flutter/HarmonyOS、业务实现、迁移/部署未启动。本次审查与已授权合并完成后停止，不自动推进下一阶段。

<!-- M0_03B_CURRENT_END -->

**以下为M0-03A及更早时点历史原文，按原字节保留。旧PR #14保持Draft/未合并/不启动M0-03B只描述当时状态；其PR已合并，本次有限补齐与条件合并授权以上节为准。旧人工验收或平台/产品限制不因合并自动改变。**

---

# 2026-10-17｜M0-03A有限子任务：现有UI对应审计

- **PR #11、#12、#13均已合并。** 本轮实时核对的GitHub main基准为 `32b39f9b0837d94fa3ffa52e919c920276cadc5e`（PR #13合并提交，北京时间14:16:48）；本次工作仅在 `docs/m0-03a-ui-crosscheck`，不修改main。
- 用户在M0-03A范围说明后回复“好的，你往下推进”，本轮已获准逐图对照38张原图、需求和文字规范，登记差异/缺口，更新必要状态与知识包并提交独立Draft PR。**该授权仅限M0-03A审计子任务，不授权完整M0-03或客户端实现。**
- 交付：[审计入口](docs/reviews/M0-03A/README.md)、[38图对应矩阵](docs/reviews/M0-03A/REFERENCE_REQUIREMENT_MATRIX.md)、[13项开放差异/19组状态记录](docs/reviews/M0-03A/DIFFERENCES_AND_GAPS.md)及可复核机器证据。逐图观察为静态AI审计；本任务人工验收仍 `not_reviewed`，评审人/时间/证据为空，不冒充独立人工审查。检查实际结果见[验证报告](docs/reviews/M0-03A/evidence/validation_results.json)。
- 36张批量原图仍全为 `user_confirmed_final`，原首页与三联图共2张及其 `not_reviewed` 详细视觉验收状态保留；合计38张。两次归档交付人工验收仍 `not_reviewed`。不因本次对应审计推断已验收图片、归档或产品口径。
- 不改原图/产品决策/P级，不新增UI；APP-DEC-01～06仍pending_user_approval，14项风险门禁仍open。完整M0-03、M0-04、Flutter/HarmonyOS及业务开发均未启动。四个澄清点仅供负责人审查，不代作默认决定。
- 本次PR保持 **Open / Draft / 未合并**；不改Ready、不合并、不提交main。文档及完整性检查完成并提交Draft PR后停止，等待负责人审查；最终交付HEAD以本次PR实际HEAD为准。

<!-- M0_03A_CURRENT_END -->

**以下为PR #13及更早时点原始记录，正文按原字节保留。旧“不得启动M0-03A”描述当时授权边界，已由本节有限授权更新；旧“本次PR/Draft/未合并/完成后停止”只约束相应历史任务。PR #11/#12/#13当前均已合并，但合并不等于图片最终确认、归档人工验收或本任务人工验收。当前执行以本节及M0-03A任务记录为准，其他产品/隐私/审批约束继续有效。**

---

# 2026-10-17｜PR #12 合并后当前状态

- **PR #11、PR #12 均已 closed / merged 到 main。** PR #11 合并提交 `06ac761c3df32dac52b62e9958427d4878e2cbdf`，北京时间13:44:25；PR #12 合并提交 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`，北京时间13:58:35。此次 GitHub 实时拉取的 **main HEAD 为 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`**，这是本轮基准，不能冒充本次新修正 PR 的最终 HEAD。
- 本次仅在独立分支 `docs/post-pr12-status-sync` 修正合并后状态并刷新知识包。本次新修正 PR 保持 **Open / Draft / 未合并**，人工验收 `not_reviewed`，不自批、不改 Ready、不修改 main、不合并本次新 PR；最终提交以该新 PR 实际 HEAD 为准。[本轮状态、审计和验证](docs/sync/POST_PR12_STATUS_SYNC_20261017.md)。
- **三个对象分别记录：** PR #11/#12 已合并；36张批量图片全部 `user_confirmed_final`；两次归档交付的人工验收仍 `not_reviewed`，评审人/时刻/证据保持空，不推断独立人工审查。另两张首页/三联规范原图同时保留，共38张，原图、索引、来源清单和已有产品决策不改写。
- APP-DEC-01～06 仍 `pending_user_approval`，十四项风险门禁仍 open。不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发，不新增 UI、不改图片，不构建、迁移、部署或替换外部 ChatGPT 附件。完成本次修正后停止，等待负责人审查。

<!-- POST_PR12_CURRENT_END -->

**以下为 PR #12 合并前及更早时点的历史记录，原始正文完整保留。旧“PR #12 未合并/保持 Draft/不得合并 PR #12”及“等待负责人审查 PR #12”仅约束当时任务，不再是当前执行指令；当前已合并事实与本次新 PR 的待审边界以上节为准。图片最终确认与归档人验继续独立，不用历史待确认文字回退36图。**

---

# 2026-10-17｜PR #11 合并后，PR #12 安全同步 main

- [PR #11](https://github.com/wz901943-cmyk/campus-square/pull/11) 已于北京时间 2026-10-17 13:44:25 合并；最新 main 核验基准 `06ac761c3df32dac52b62e9958427d4878e2cbdf`。本次只把该 main 通过普通双父 Merge 整合到既有 [PR #12](https://github.com/wz901943-cmyk/campus-square/pull/12) 分支 `docs/ui-reference-batch-20261017`；未修改本地或远端 main，也未合并 PR #12。
- PR #12 原 HEAD `1057ee12baecb17c79f382aa83f74db24f4fe15c`；五份重叠文档逐份协调：四份源文档保留双方新增正文与共同旧正文，知识包用未修改的原脚本重新生成。过程、精确基准与检查见 [同步报告](docs/sync/PR12_UI_ARCHIVE_RECONCILIATION_20261017.md)；最终交付 SHA 以 PR 实际 HEAD 为准。
- 36 张批量原图、UI-REF-001～036、逐图 `user_confirmed_final` 及用户最终确认依据继续有效；PR #11 的 `homepage-v2.png` 和 `ui-three-panel-v1.png` 同时保留，合计 38 张原图。原图、两个来源清单与批量索引不改写。图片最终确认、归档交付人验、PR 合并分别记录，不互相推断。
- 本次交付人工验收仍 `not_reviewed`，PR #12 保持 Open / Draft / 未合并，不改 Ready、不自批。APP-DEC-01～06 仍 `pending_user_approval`，十四风险门禁仍 open；不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发、构建、迁移、部署，不替换外部 ChatGPT 附件。完成本次交付后停止。

**下方两次归档内容保留各自交付时点的原文。旧“PR #11 未合并”“尚不导入另一分支”“缺图/待确认”只属历史，不覆盖本节及36图的 user_confirmed_final；既定产品与工程约束继续有效。**

---

# 2026-10-17｜交接：UI-REF-001～036 原图归档及最终确认

- 本次只执行用户授权的 `picture.zip` 图片盘点、原图归档和索引，独立分支 `docs/ui-reference-batch-20261017`；main 基准 `c2e420a0822468d8786f09c004ded55fbcc3d003`，PR #11 仍 Open / Draft / 未合并。本分支不导入、不修改或合并 PR #11。
- 用户已明确确认包内全部 36 张图片为最终确认版本，逐图状态全部 `user_confirmed_final`，确认依据见 [UI-REF-FINAL-20261017](DECISION_LOG.md)。不同页面/交互状态不改变确认状态；本归档交付人工验收 `not_reviewed` 与图片最终确认是不同对象。
- [UI_REFERENCE_INDEX.md](docs/design/references/UI_REFERENCE_INDEX.md) 和 [机器清单](docs/design/references/UI_REFERENCE_MANIFEST.json) 登记 UI-REF-001～036、原名/目录、页面类型/具体状态、尺寸、SHA-256、备注和确认依据。ZIP 37 条目全部处理：1目录、36图（31PNG/5JPEG），保留原始字节且不裁切/压缩/覆盖；ZIP 不入库。
- 包内完全相同重复组 0，与 PR #11 两图的 SHA-256 完全相同匹配 0；相似页面不去重、不删图。所有原图逐张查看并完整解码，校验结果以本次 Draft PR 的实际记录为准。
- 36图均为 UI 参考截图，不是已交付的独立插画/图标/字体；素材权利证据仍未核实，不因此改变 user_confirmed_final。原始来源、冻结需求、旧审查证据保持字节；旧时点描述不覆盖本批明确确认。
- 本次不启动 M0-03A/完整 M0-03、不生成新图、不编写 Flutter/业务代码、不迁移/构建/部署；六项 APP-DEC 仍 pending_user_approval、十四风险门禁仍 open。知识包按原脚本生成并检查，生成 HEAD 仅为基准，不自动替换外部 ChatGPT 附件。
- 新交付保留 Draft / 未合并，人工审查等待负责人；与 PR #11 重叠的五份活动文档留待后续获授权时协调，不代替人工审核、不关闭门禁。完成本次归档后停止。

以下保留此前各时点记录；其中旧“当前”、缺图和待确认措辞不能覆盖本批36图的 user_confirmed_final。现有文字规范的技术细化与素材许可分别处理，不将本批最终参考图降级。

---

# 2026-10-17｜交接：两张 UI 原图已在独立归档分支保存

- 本次唯一授权为两张用户原图的原样归档、来源登记、必要文档/知识包同步及独立 Draft PR；不是完整 M0-03、客户端或新 UI 实施授权。
- main 实时基准 `c2e420a0822468d8786f09c004ded55fbcc3d003`（PR #10 已合并）；独立分支 `docs/ui-reference-archive-20261017`。新交付待合并、人工验收 `not_reviewed`，不自批、不改 Ready、不合并。
- [参考图来源登记](docs/design/references/README.md) 和 [机器清单](docs/design/references/sources.json) 登记 `首页.png` → `homepage-v2.png`、`三联UI图.png` → `ui-three-panel-v1.png`，保存原始字节、SHA-256、尺寸、来源和版本依据；未知作者/时间/许可/历史确认链接不编造。
- 本次只补齐“两张文件可在本分支读取”的事实。原图归档不等于详细视觉/素材权利确认；原 M0-00/M0-01 缺图记录保留历史原文，不关闭风险、不宣布完整 M0-03 ready 或完成。
- M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 pending_user_approval，14 项 B01–B07/R08–R14 门禁仍 open；没有新产品决策。
- 仅执行原始字节/PNG、来源与范围保护、文档链接和知识一致性检查；实际命令及结果见本次 Draft PR。业务、Flutter 构建、真机/性能、迁移、部署和上架未运行；知识包由原脚本真实刷新，生成 HEAD 不代表最终提交，未自动替换 ChatGPT 外部附件。

下方各旧“当前”、缺图、待审和 PR 状态均按原时点保留；原需求与治理约束继续生效。本次完成归档交付后停止，等待项目负责人人工审查及下一项明确授权。

---

# 2026-10-17｜PR #9 合并后权威状态同步

- GitHub 实时核验（UTC 2026-10-17T02:03:52.576Z）：**[PR #9](https://github.com/wz901943-cmyk/campus-square/pull/9) 已 closed / merged，目标 main**；北京时间 2026-10-17 09:53:49 合并。普通 Merge 提交及本轮基准 main HEAD 均为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`；这是观察/生成基准，最终交付提交以新 PR 的实际 HEAD 为准。
- 本轮仅进行文档治理、状态同步和知识包刷新，独立分支 `docs/post-pr9-status-sync`，交付新 Draft PR，人工验收 `not_reviewed`。PR #9 的历史 Open / Draft / 未合并、旧 main `16c060f7b626d6d8a78d030742943c9a9ed145a4` 均按原时点保留，不能覆盖本节；本轮新 PR 的待审状态不指 PR #9。
- PR #9 文档验证不等于业务代码、Flutter 客户端、真机/性能、部署或上架测试通过。M0-03 与任何后续任务仍须单独授权；本轮不批准、不合并、不改 Ready、不开发客户端。
- Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发；FastAPI 与既有架构不变。M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 `pending_user_approval`，SC-04 替代未批准，14 项风险门禁仍 open。D001–D100、七类/五栏、P0/P1/P2、奶油手绘 UI、黄色卫衣白兔局部插画不变。
- 双父、文件范围、检查、局限与独立活动证据见 [本轮同步记录](docs/sync/POST_PR9_STATUS_SYNC_20261017.md)。知识包由原脚本真实生成，时间/HEAD/18 源哈希分别核验；未上传或替换 ChatGPT 外部附件。

**以下各“当前”、旧 main 和待审措辞均为原交付时点历史记录；原需求/设计约束仍有效。本节新增事实优先于下方旧状态，不回填旧机器证据，也不推断 PR #9 的独立人工验收或业务验收。**

# 2026-10-17｜PR #8 后当前项目状态

- 本轮核验的 **main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6 已合并 `b11817290ed7d665cea0a676fcaca0a29582a9de`，PR #7 已合并 `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`，PR #8 已合并 `16c060f7b626d6d8a78d030742943c9a9ed145a4`。这是本轮分支起点/观察基准，不冒充本分支最终提交。
- **CR-APP-001 迁移影响评估已获项目负责人接受（accepted），PR #6 合并已获其明确授权并完成。** GitHub 原生 APPROVE review 因作者不能批准自己的 PR 而未创建；现有 review 列表为空，不声称有独立 reviewer approval。依据为负责人本次指令与已合并的合并后状态记录，原消息精确时刻/永久链接仍未知。
- 当前客户端方向：**Flutter + Dart，首期 Android 与 iOS；HarmonyOS 为后续第三客户端适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL/Redis/对象存储及既定产品不变。原微信小程序技术文字只属历史基线，不是当前实施指令。
- M0-02 accepted / PR #5 merged；SC-01～SC-06 approved，35 条稳定子 REQ，原14候选 11 P1 / 3 P2 / 0 pending。APP-DEC-01～06 全部 `pending_user_approval`；SC-04 小程序码替代未批准，B01–B07、R08–R14 全部 14 项风险门禁仍 open。D001–D100、P0/P1/P2、七类/五栏、奶油手绘 UI 与黄色卫衣白兔局部插画保持原约束。
- 本次仅为 **PR #8 后全局状态一致性审查与必要文档修复**，独立分支和新 Draft PR 待负责人审查；本任务人工验收 `not_reviewed`，不授权批准、合并或改为 Ready。M0-03、Flutter/HarmonyOS 工程、业务实现、业务/真机/性能测试、迁移和部署均未启动；已合并文档不等于客户端实现或测试通过。
- 本轮状态、逐条 A/B/C/D 分类、检查及局限见 [全局审查记录](docs/reviews/CR-APP-001/POST_PR8_STATE_AUDIT.md) 与 [当前机器状态](docs/reviews/CR-APP-001/evidence/post_pr8_audit/current_state.json)。知识包必须用既有生成器重建，并核对 18 源正文/哈希；源中冻结设计和历史记录按原时点阅读，不以覆盖说明代替生成。

**下方是各早期交付时点的记录。旧标题中的“当前”、PR #6/#7/#8 待合并/待审及旧 main SHA 仅描述当时，不覆盖本节；仍有效的需求与工程约束继续保留。PR #7 的“后续状态同步 PR”即已合并的 PR #7，本轮新 Draft PR 是另一独立交付。**

# 2026-10-17｜PR #6 合并后当前权威状态

> 本节是后于下方历史记录追加的当前状态覆盖层。遇到冲突时，以本节及最新合并的 main 为准；旧记录保留用于审计，不得把历史快照当成当前状态。

- **PR #6（CR-APP-001）已合并。** GitHub 合并时间：2026-10-17T00:36:58Z；普通 Merge 提交：[`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。合并提交第一父节点为原 main `428dd210df0db06ce7f272b3194b8dfb66925d88`，第二父节点为已审查 PR HEAD `203c5462071f643ab4e5950ddf63757acb145bae`；本次合并覆盖 63 个文件。
- 项目负责人于 2026-10-17 已审阅并接受该迁移影响评估，且明确授权合并；**当前项目方人工接受状态为 accepted**。GitHub 没有独立 APPROVE review：GitHub 拒绝 PR 作者批准自己的 PR（HTTP 422），因此不得声称存在独立 reviewer approval。
- 下方历史记录中关于 PR #6 的 `Open / Draft / 未合并`、该评估的 `not_reviewed` 以及“等待负责人最终审查”的表述，均保留为合并前时点记录，**不再代表当前 PR #6 状态**。其它关于客户端实现、业务测试、设备/性能测试、部署或上架验收的 `not_run` / `not_reviewed` 状态仍然适用。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁仍为 open。M0-02 仍 accepted，PR #5 仍 merged；D001–D100、35 条稳定子 REQ 与既有优先级不因 PR #6 合并而改变。
- PR #6 交付的是文档、迁移影响评估与治理证据，**不代表已实现或验收 Flutter 客户端**。没有启动 M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移或部署。
- 当前后续状态同步工作仅更新文档权威状态；其独立 PR 将保持 Draft / 未合并，等待项目负责人审查。本次授权不包含批准或合并该后续 PR，也不授权启动客户端开发。

---

# 2026-10-17｜CR-APP-001 AGENTS 客户端基线澄清

读取 AGENTS.md「架构与工程」的就地说明：原微信小程序段为历史基线；当前 Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发。仅澄清既有决策并按规则同步进度/日志/知识包；PR #6 保持 Draft/未合并，人工验收 not_reviewed，完成后停止等负责人审查。

# APP-DEC-07｜HarmonyOS 后续适配决策补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认：**Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。** HarmonyOS 不属于当前 Android/iOS 首期实施范围；后续启动须另建实施任务、技术评估、测试和人工验收。[APP-DEC-07 登记](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md)；批准来源为本次用户明确指令，精确时刻/原消息永久链接未知留空。

本次仅登记与文档同步，不重做下方已完成的 reconcile，不修改 D001–D100 或 Android/iOS 迁移结论。APP-DEC-01～06 仍全部 pending_user_approval；本决策不授予任何客户端开发、M0-03、PR #6 合并或人工验收权限。下方整合记录按其原时点保留；本补充只追加平台规划及客户端无关的架构约束。

接手先读 APP-DEC-07 及[本次验证报告](docs/reviews/CR-APP-001/HARMONYOS_VALIDATION.md)。APP-DEC-07 的规划批准与 PR/交付人验分开：人工验收 not_reviewed，评审人/时刻/证据 null；PR #6 仍 Open / Draft / 未合并。后续 HarmonyOS 需独立实施任务、技术评估、测试及人工验收；当前不要配置工具链或创建工程。完成此次登记即停。

# CR-APP-001-RECONCILE｜当前整合状态

本轮仅将最新main通过普通Git Merge整合到既有PR #6分支并复验。核验main：`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6起点：`09f32148f396d763fb0762848127c94164709c23`。当前事实以本节及[整合记录](docs/reviews/CR-APP-001/RECONCILE_REPORT.md)为准。

- **M0-02 accepted，PR #5 merged**（GitHub实际合并时间2026-10-16T14:09:56Z）；SC-01～SC-06均approved，35条稳定子REQ，原14候选11 P1 / 3 P2 / 0 pending。原始产品批准、后来文档人验及PR合并分别有证据；业务实现not_started、业务测试not_run不变。原消息精确时刻未知仍null。
- 用户已确认 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七类/五栏、奶油手绘UI、黄色卫衣白兔局部插画及P0/P1/P2和M0–M6治理保留。原小程序技术原文属于冻结历史，不覆盖已确认方向。
- **APP-DEC-01～06全部pending_user_approval**；SC-04小程序码替代未批准，原三分享P1及M2/M3/M6分期不回退。当前评估人工验收not_reviewed，评审人/时刻/证据null；[待决与风险门禁](docs/reviews/CR-APP-001/PENDING_DECISIONS.md)。
- 本轮首次适用检查已实际27/27组、43/43隔离负例、18/18知识源一致；最终暂存和最终HEAD另完整复验，结果及失败单独留证。旧16/16仅为旧交付或本次旧基线复测，不能代表整合后的验证结果。18份权威源整合后使用原生成器刷新知识包，生成HEAD不当最终提交。
- PR #6继续Open / Draft / 未合并；仅授权将main整合进本分支，不授权将PR #6合并进main或改为Ready。合并/后续任务/业务实现/云资源/数据库迁移/发布均不在授权内。完成后停止，等用户最终人工审查。

---

以下来自各固定提交的历史记录，旧not_reviewed/open/未导入等仅指当时；不得覆盖上方当前M0-02 accepted与PR #5 merged事实。

## PR #6 initial assessment snapshot (09f32148; historical)

# HANDOFF｜CR-APP-001当前交接

日期2026-10-16；先读AGENTS→PROJECT_CONTEXT→DECISION_LOG→PROJECT_PROGRESS→本文件，再看[CR入口](docs/reviews/CR-APP-001/README.md)、[任务记录](docs/reviews/CR-APP-001/evidence/task_record.json)与独立PR实际HEAD。

交付入口为[Draft PR #6](https://github.com/wz901943-cmyk/campus-square/pull/6)，内容提交f491cce114914e7f348ff9295f91baccabd19f5d已回读；初次完整远端树49c37b8cdf1516004b2372ab6b1b42e7b30019f5与本地验证树一致。本轮补充交接后再次复验并按expected SHA快进同一独立分支，最终HEAD从PR回读，不把内容提交当最后补充提交。PR与评估均待人工审查。

2026-10-16 当前受控变更层：用户已确认目标客户端为 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七分类、五栏导航、奶油手绘UI及黄色卫衣白兔局部插画、P0/P1与P2边界、M0–M6治理继续保留。原微信小程序文本按冻结历史/待修订设计阅读，不得覆盖此明确方向。具体登录/推送/分享替代尚待决定，合规上线未验证。

[CR-APP-001独立评估](docs/reviews/CR-APP-001/README.md)是当前唯一授权任务；不创建Flutter工程、不写业务代码、不启动M0-03及以后、不合并PR或部署。PR #5的SC-01～SC-06产品范围已approved，但open/draft/未合并、M0-02最终人验not_reviewed；SC-04小程序码替代局部待批，其他批准不得回退。其历史日期/URL未知保留null。

本轮根目录D:/suyin/cr-app-001，独立分支docs/cr-app-001-flutter-impact；main起点9d58836f5fc08e9040b6cb9fa86cccec72de55bc。原34来源/五Word/100D及M0-00/01历史未改。PR #5作为a6f191f6d7f752a6fdca531bd63e4c36f305d6fd固定输入，批准证据单独复制并核对blob；未导入其提交或修改原工作区。

本轮只有影响评估；[逐D矩阵](docs/reviews/CR-APP-001/DECISION_IMPACT_MATRIX.md)、[架构依赖](docs/reviews/CR-APP-001/ARCHITECTURE_AND_DEPENDENCIES.md)、[风险合规](docs/reviews/CR-APP-001/RISK_AND_COMPLIANCE.md)、[性能建议](docs/reviews/CR-APP-001/UI_PERFORMANCE_ACCEPTANCE.md)、[阶段/文档映射](docs/reviews/CR-APP-001/MILESTONE_AND_DOCUMENT_PLAN.md)及真实验证证据均待人工审查。人工验收人/时刻/证据null；不使用AI复核代替用户验收。

待用户确认：APP-DEC-01账号登录/实名与iOS等价选项、02三分享替代、03地域主体渠道、04推送通道、05OS/设备/Mac/性能预算、06匿名聊天审查应对。SC已批准六组不重复索批；仅SC-04平台替代和受影响合同单独阻断。Apple匿名聊天限制、账号删除/保留冲突、备案与主体未实证、SDK隐私和iOS构建资源为关键后续门禁；不承诺个人主体上架。

后续接手先回读main和两个PR的真实状态，不能把本CR的方向确认当PR已合并或M0-02已最终验收。两个PR活动入口可能冲突，应人工协调并保留批准层与历史；当前停止，不启动M0-03/04、工程生成、账户开通、部署或内测分发。

真实检查/失败/未运行见[验证报告](docs/reviews/CR-APP-001/VALIDATION_REPORT.md)。既有知识生成/检查脚本刷新18源，外部ChatGPT附件未同步。D:/Projects/campus-square只读status被拒绝，未修改但无法证明其前后一致；其他可访问工作区证据由本轮快照提供。最终PR地址/HEAD和交付状态由任务记录回读，避免把知识包生成基准当最终提交。

---

以下为CR-APP-001之前的历史时点记录，不覆盖上方当前状态。


---

## main M0-02 delivery snapshot (428dd210; historical execution text)

# M0-02 合并前最终复验（2026-10-16）

- 任务 `M0-02-PREMERGE-VERIFY`：最新远端起点 `deedf8c99bb943a0c80f9933ca85d4249c6ed307`，main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；仅复验、派生知识包必要修复及既有PR #5证据交付。
- 本次重新运行已取得14/14组适用文档检查、22/22组隔离文档负例和18/18知识源正文/索引一致，另9组当前任务验收门禁负例通过；初测/换行修复中间失败与旧M0-01实际exit1单独保留。最终准备文件再次完整检查，见[本次复验报告](docs/reviews/M0-02/PREMERGE_VERIFY_20261016.md)，实际命令/退出码见其新证据。
- 当前任务human_acceptance=accepted、六组产品scope=approved；原14候选11P1/3P2/0pending、35ID/来源及业务not_started/not_run不变。历史scope_approval_record中的not_reviewed按原事件保留；pr_merge_authorization与next_task_authorization仍null。
- 现有Windows生成器恢复知识快照CRLF序列化，修复LF快照导致原有四行Markdown换行空格被当新增空白的问题；原18源正文、生成器、检查脚本、原件、旧证据均不改写。必要修复提交 `532067612c5c586c22baa0e22efafe7d367d74e2`；最终证据提交以PR实时HEAD为准。
- PR #5继续Draft/未合并，结论ready_for_merge_review仅供用户决定是否合并。PR #6五份共享管理文件均有临时文本合并探针冲突，未改其分支；客户端方向及APP-DEC-02仍走独立受控处理。M0整体/业务/平台/上线未通过，本轮停止，不合并、不启动M0-03及后续。

---

以下为复验前各时点记录，旧未重跑/待验收状态不覆盖上方当前复验与已有用户验收。

# 最新交接：M0-02 已获用户最终人工验收（2026-10-16）

- 当前`human_acceptance_status=accepted`，是用户在当前ChatGPT会话明确确认的结果。[验收事件](docs/reviews/M0-02/HUMAN_ACCEPTANCE_20261016.md) · [结构化记录](docs/reviews/M0-02/evidence/human_acceptance_20261016.json) · [PR #5会话证据](https://github.com/wz901943-cmyk/campus-square/pull/5#issuecomment-6215375249)。此评论是ChatGPT依据用户原话登记，不冒充GitHub原生Review；用户原消息精确时刻/永久URL未知。
- 35条子需求、SC-01～06、14项候选的11P1/3P2、原100项D及历史Word不变；原14/14文档检查、22/22负例仍是以前运行的记录，新批准状态不是新的业务或设备测试。
- 仅在既有分支`docs/m0-02-v1-scope-closure`登记；[PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)继续Draft未合并。**禁止未经用户另行授权合并PR #5、修改main、启动M0-03/后续任务或部署。** Flutter CR-APP-001 PR #6保持独立待审批；新的平台特定决定不可通过此次人验偷换。

---

以下为人工验收前的活动/历史状态快照，以上方新增记录为当前依据。

# M0-02 当前交接：六组产品范围已批准，任务仍待人工验收

2026-10-16登记；仓库wz901943-cmyk/campus-square；既有分支 `docs/m0-02-v1-scope-closure` / [Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)。启动main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`，本轮起点 `06775ecc02c9fd3b8a26d3b8e6f1b9daa8eb52df`，最终HEAD以实时PR/Git为准。

- 用户当前指令转述ChatGPT完整方案后的“全部同意”，并完整重申SC-01～SC-06及本次登记授权。产品批准已记录，不再将六组当pending；未知原批准时间/日期/独立链接仍null，不冒称独立读取外部原消息。详见[批准来源](docs/reviews/M0-02/evidence/scope_approval_record.json)。
- 原14候选现14approved（11P1/3P2，0pending），35ID不变；全部六组规则见[决策登记](docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)和[机器规则](docs/reviews/M0-02/evidence/scope_decisions.json)。SC-06每人每合格记录至多一条有效对方评价；无效后重评/修改工作流不自动允许或禁止，留后续合同且不得破坏有效唯一性。P0底线、普通帖完成与残余来源能力均不变。
- 主文档和35条范围记录已更新，PRD/优先级/决策日志仅追加批准层，旧Word/原件/历史证据不改。[后续映射](docs/reviews/M0-02/APPROVED_TASK_MAPPING.md)明确M2实现主要分享/M3联动/M6真实验证及M4反馈开发/M6运营，没有启动这些任务。
- 本轮真实文档验证14/14组、22/22隔离负例及18源知识包正文/索引已通过；最终文档状态更新后再复验，最新结果见[验证报告](docs/reviews/M0-02/VALIDATION_REPORT.md)及[任务状态](docs/reviews/M0-02/evidence/task_record.json)。旧13组通过/失败与14pending快照属于此前HEAD，不能代表本轮已验证或当前产品仍待批准。ChatGPT附件未替换。
- 独立目录 `D:\suyin\m0-02-scope-closure`，启动工作区干净，其他任务未提交内容不动。只更新既有分支/PR，不强推main，不自批验收/合并，不启动M0-03/业务代码/迁移/部署。
- 停止点：用户人工审查本轮交付并单独给M0-02最终验收。human_acceptance仍not_reviewed，验收人/时间/证据null；产品scope_approval为approved。后续合同、争议/生命周期、平台真机和残余原子项边界保留，不把范围批准当业务或上线通过。

## 下方是06775ecc及更早的历史交接

原“等待SC-01～SC-06范围确认”“14pending”等历史文字不覆盖上方本次批准记录；不据旧交接重复发起M0-02或索取已给出的批准。

# 新 ChatGPT / Codex 会话交接

## 当前最新交接补记：M0-02 独立续验（2026-10-16）

- 最新核验：main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；PR #4 merged，合并提交同main；用户已明确M0-01人工验收通过。旧“PR #4 open/M0-01待验收”段落仅是原M0-01的历史交接快照。
- 用户当前会话明确授权 **继续M0-02文档编制、检查、修复及既有PR交付**；分支 `docs/m0-02-v1-scope-closure`。未批准任何候选P1/P2取舍、M0-03/外部生产操作、合并或本任务人工验收。
- 新登记：`docs/reviews/M0-02/` 的子REQ矩阵/候选范围/影响分析/验收条件/结构预检。首版是否纳入最小评价、@/图评、私信图片及反馈阶段承诺，等待逐项批准；D020三种传播物料保留原决定。
- 已在独立目录 `D:\suyin\m0-02-scope-closure`续验，原检出HEAD为 `a7c69f9cc56c6b6442c4fd31b584a5ed43a22c4d`；沿用[Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)。Git TLS/凭据直连失败，用已连接GitHub读取精确blob/tree/commit并校验原SHA后检出，保留原5个M0-02提交；`git fsck`通过。最终SHA由Git/PR回读，不填造自身提交SHA。
- 原始34份资料、五Word、冻结产品文件和M0-00/01历史文件保留；其他分支未提交工程内容不动。35条子REQ/14条pending已独立复核并修正文档歧义；独立AI复核不代表用户人工验收。[逐条复核](docs/reviews/M0-02/INDEPENDENT_REVIEW.md)、[范围决策](docs/reviews/M0-02/SCOPE_DECISION_REGISTER.md)、[真实验证](docs/reviews/M0-02/VALIDATION_REPORT.md)、[任务状态](docs/reviews/M0-02/evidence/task_record.json)分别记录。
- 适用本地文档验证13/13组、18项知识源正文/索引及12类隔离负例已真实通过，知识包已用原脚本生成；初次失败/修复/复验均留存。文档交付completed、验证passed；范围批准pending、人工验收not_reviewed。ChatGPT附件未上传/替换，未运行任何业务功能测试、设备/微信联调、迁移或部署。
- 停止点：等用户逐REQ确认SC-01～SC-06（含好评口径、分享/反馈阶段）并人工验收M0-02。D045等未完全拆解的原子项继续保留并记录缺口；不自批范围、不合并、不执行M0-03及后续任务。后续只读最新PR head恢复，勿从下方旧交接重复创建M0-02。

## 以下为M0-01交付及更早时点的历史交接

下方“PR #4 open/待验收、M0-02未授权”等只描述当时，不覆盖上方后续事件；原始审查证据不回填。


**日期：2026-10-16｜仓库：wz901943-cmyk/campus-square**

- M0-02当前远端审阅入口：[Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)（open，未合并）；后续同分支执行本地验证、用户决策和人工验收。

## 已确定
- V1.0 产品决策 D001–D100 与五份 Word 已归档。
- 私有GitHub仓库已存在；知识库整理PR #1已合并，main核对基准为 `25ce87f5c78bcd4c0fa96eae7febb4583a066ea5`。
- [PR #3](https://github.com/wz901943-cmyk/campus-square/pull/3)已合并，merge及M0-01起点为 `ddd80c01f4442d820593e961e6999f77894e0aad`；原样导入为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`。M0-00材料于2026-10-15获用户明确人工验收，并有[M0-01单独授权记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。本轮开始已回读作者、原文、评论时间及远端状态，见[批准快照](docs/reviews/M0-01/evidence/approval_record.json)。
- 当前独立克隆为 `D:\suyin\m0-01-baseline-trace`，分支 `docs/m0-01-baseline-trace`。原共享worktree及 `D:\Projects\campus-square` 的其他分支和未提交工程内容不修改、不混入；独立克隆避免改写共享Git管理目录。其他设备使用自己的Git根目录。
- 原始34份资料位于 `D:\suyin\campus_square_v1`；原件、五份Word和M0-00三份报告/五份证据保持不变。本轮重新登记[来源](docs/reviews/M0-01/BASELINE_SOURCE_REGISTER.md)、[需求追踪](docs/reviews/M0-01/REQUIREMENT_TRACEABILITY.md)、[冲突](docs/reviews/M0-01/CONFLICT_REGISTER.md)与[独立状态字段](docs/reviews/M0-01/STATUS_RECORD_RULES.md)。17项历史风险继续保留，候选方案不因材料验收自动获批。
- M0-01文档已交付、适用验证通过，自身人工验收为 `not_reviewed`；M0整体未通过，M0-02～15及M1–M6未启动，无业务实现、业务测试、线上部署或上线批准记录。真实执行结果以[验证报告](docs/reviews/M0-01/VALIDATION_REPORT.md)为准。

## 待确认设计资料
- 《校园信息广场 V1.0 · 发布表单公共规范》已入库至 docs/design/PUBLISH_FORM_COMMON_SPEC.md，状态：**设计初稿，待确认**。包含公共字段、八步发布流程、匿名与审核等约束。
- 不要将该初稿等同于新审批通过的冻结范围；进入 M2 发布模块开发前，需按正式需求/历史 D001–D100 核对并取得用户确认。

## 下一步（按顺序）
1. 获准M0-01文档和适用检查已交付，独立[PR #4](https://github.com/wz901943-cmyk/campus-square/pull/4)已创建并回读，状态open、未合并；已知内容提交 `212c016aebc43cc5208e10dea91048f8cbe5f2dc`，其后仅补本交接，最终HEAD由Git/PR实时回读。等待用户人工审查和M0-01验收，不自批或合并。
2. 完成后停止。M0-00的后来验收已生效，旧历史材料中的待验收不再作为启动阻断；M0-02及后续任务仍未授权，不自行启动工程骨架。
3. 新会话按AGENTS顺序读取，核对分支/HEAD/工作树及实际PR状态，查看[M0-01任务记录](docs/reviews/M0-01/evidence/task_record.json)和[命令日志](docs/reviews/M0-01/evidence/command_runs.json)。知识包生成时HEAD仅代表检出基准，不是最终提交；完整M0-01交付文件以真实PR head读取，不用旧知识包替代。
4. ChatGPT项目指令和附件不会自动更新；仅在用户授权相应外部操作时替换，未操作前保持未同步外部附件状态。

## 会话结束时必须更新
- 时间、作者/会话；仓库、分支和 HEAD SHA；
- 对应 Issue/PR/CR、改动文件；
- 实际执行的命令/测试/证据，失败和风险；
- 未提交修改、未做事项、下一任务与所需审批。

## 停止条件
不得把设计文档当作业务实现。重大需求变更、正式部署、真实数据删除、破坏性数据库操作和生产资源变更须先获用户明确批准。

本轮验证仅为文档、链接、快照、来源与敏感信息检查；业务测试、构建、迁移、UI预览不适用/未运行。M0-01人工验收人、时间及通过证据为空，M0-00真实后来验收单独登记。知识包可用现有脚本从指定工作区刷新，本轮不自动替换ChatGPT附件，M0-00历史证据及原始Word不更新。


---

## 来源：SYNC_POLICY.md

# 2026-10-17｜PR #9 合并后权威状态同步

- GitHub 实时核验（UTC 2026-10-17T02:03:52.576Z）：**[PR #9](https://github.com/wz901943-cmyk/campus-square/pull/9) 已 closed / merged，目标 main**；北京时间 2026-10-17 09:53:49 合并。普通 Merge 提交及本轮基准 main HEAD 均为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`；这是观察/生成基准，最终交付提交以新 PR 的实际 HEAD 为准。
- 本轮仅进行文档治理、状态同步和知识包刷新，独立分支 `docs/post-pr9-status-sync`，交付新 Draft PR，人工验收 `not_reviewed`。PR #9 的历史 Open / Draft / 未合并、旧 main `16c060f7b626d6d8a78d030742943c9a9ed145a4` 均按原时点保留，不能覆盖本节；本轮新 PR 的待审状态不指 PR #9。
- PR #9 文档验证不等于业务代码、Flutter 客户端、真机/性能、部署或上架测试通过。M0-03 与任何后续任务仍须单独授权；本轮不批准、不合并、不改 Ready、不开发客户端。
- Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发；FastAPI 与既有架构不变。M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 `pending_user_approval`，SC-04 替代未批准，14 项风险门禁仍 open。D001–D100、七类/五栏、P0/P1/P2、奶油手绘 UI、黄色卫衣白兔局部插画不变。
- 双父、文件范围、检查、局限与独立活动证据见 [本轮同步记录](docs/sync/POST_PR9_STATUS_SYNC_20261017.md)。知识包由原脚本真实生成，时间/HEAD/18 源哈希分别核验；未上传或替换 ChatGPT 外部附件。

**以下各“当前”、旧 main 和待审措辞均为原交付时点历史记录；原需求/设计约束仍有效。本节新增事实优先于下方旧状态，不回填旧机器证据，也不推断 PR #9 的独立人工验收或业务验收。**

# 2026-10-17｜PR #8 后当前项目状态

- 本轮核验的 **main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6 已合并 `b11817290ed7d665cea0a676fcaca0a29582a9de`，PR #7 已合并 `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`，PR #8 已合并 `16c060f7b626d6d8a78d030742943c9a9ed145a4`。这是本轮分支起点/观察基准，不冒充本分支最终提交。
- **CR-APP-001 迁移影响评估已获项目负责人接受（accepted），PR #6 合并已获其明确授权并完成。** GitHub 原生 APPROVE review 因作者不能批准自己的 PR 而未创建；现有 review 列表为空，不声称有独立 reviewer approval。依据为负责人本次指令与已合并的合并后状态记录，原消息精确时刻/永久链接仍未知。
- 当前客户端方向：**Flutter + Dart，首期 Android 与 iOS；HarmonyOS 为后续第三客户端适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL/Redis/对象存储及既定产品不变。原微信小程序技术文字只属历史基线，不是当前实施指令。
- M0-02 accepted / PR #5 merged；SC-01～SC-06 approved，35 条稳定子 REQ，原14候选 11 P1 / 3 P2 / 0 pending。APP-DEC-01～06 全部 `pending_user_approval`；SC-04 小程序码替代未批准，B01–B07、R08–R14 全部 14 项风险门禁仍 open。D001–D100、P0/P1/P2、七类/五栏、奶油手绘 UI 与黄色卫衣白兔局部插画保持原约束。
- 本次仅为 **PR #8 后全局状态一致性审查与必要文档修复**，独立分支和新 Draft PR 待负责人审查；本任务人工验收 `not_reviewed`，不授权批准、合并或改为 Ready。M0-03、Flutter/HarmonyOS 工程、业务实现、业务/真机/性能测试、迁移和部署均未启动；已合并文档不等于客户端实现或测试通过。
- 本轮状态、逐条 A/B/C/D 分类、检查及局限见 [全局审查记录](docs/reviews/CR-APP-001/POST_PR8_STATE_AUDIT.md) 与 [当前机器状态](docs/reviews/CR-APP-001/evidence/post_pr8_audit/current_state.json)。知识包必须用既有生成器重建，并核对 18 源正文/哈希；源中冻结设计和历史记录按原时点阅读，不以覆盖说明代替生成。

**下方是各早期交付时点的记录。旧标题中的“当前”、PR #6/#7/#8 待合并/待审及旧 main SHA 仅描述当时，不覆盖本节；仍有效的需求与工程约束继续保留。PR #7 的“后续状态同步 PR”即已合并的 PR #7，本轮新 Draft PR 是另一独立交付。**

# 2026-10-17｜PR #6 合并后当前权威状态

> 本节是后于下方历史记录追加的当前状态覆盖层。遇到冲突时，以本节及最新合并的 main 为准；旧记录保留用于审计，不得把历史快照当成当前状态。

- **PR #6（CR-APP-001）已合并。** GitHub 合并时间：2026-10-17T00:36:58Z；普通 Merge 提交：[`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。合并提交第一父节点为原 main `428dd210df0db06ce7f272b3194b8dfb66925d88`，第二父节点为已审查 PR HEAD `203c5462071f643ab4e5950ddf63757acb145bae`；本次合并覆盖 63 个文件。
- 项目负责人于 2026-10-17 已审阅并接受该迁移影响评估，且明确授权合并；**当前项目方人工接受状态为 accepted**。GitHub 没有独立 APPROVE review：GitHub 拒绝 PR 作者批准自己的 PR（HTTP 422），因此不得声称存在独立 reviewer approval。
- 下方历史记录中关于 PR #6 的 `Open / Draft / 未合并`、该评估的 `not_reviewed` 以及“等待负责人最终审查”的表述，均保留为合并前时点记录，**不再代表当前 PR #6 状态**。其它关于客户端实现、业务测试、设备/性能测试、部署或上架验收的 `not_run` / `not_reviewed` 状态仍然适用。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁仍为 open。M0-02 仍 accepted，PR #5 仍 merged；D001–D100、35 条稳定子 REQ 与既有优先级不因 PR #6 合并而改变。
- PR #6 交付的是文档、迁移影响评估与治理证据，**不代表已实现或验收 Flutter 客户端**。没有启动 M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移或部署。
- 当前后续状态同步工作仅更新文档权威状态；其独立 PR 将保持 Draft / 未合并，等待项目负责人审查。本次授权不包含批准或合并该后续 PR，也不授权启动客户端开发。

---

# APP-DEC-07｜HarmonyOS 后续适配决策补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认：**Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。** HarmonyOS 不属于当前 Android/iOS 首期实施范围；后续启动须另建实施任务、技术评估、测试和人工验收。[APP-DEC-07 登记](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md)；批准来源为本次用户明确指令，精确时刻/原消息永久链接未知留空。

本次仅登记与文档同步，不重做下方已完成的 reconcile，不修改 D001–D100 或 Android/iOS 迁移结论。APP-DEC-01～06 仍全部 pending_user_approval；本决策不授予任何客户端开发、M0-03、PR #6 合并或人工验收权限。下方整合记录按其原时点保留；本补充只追加平台规划及客户端无关的架构约束。

# CR-APP-001-RECONCILE｜当前整合状态

本轮仅将最新main通过普通Git Merge整合到既有PR #6分支并复验。核验main：`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6起点：`09f32148f396d763fb0762848127c94164709c23`。当前事实以本节及[整合记录](docs/reviews/CR-APP-001/RECONCILE_REPORT.md)为准。

- **M0-02 accepted，PR #5 merged**（GitHub实际合并时间2026-10-16T14:09:56Z）；SC-01～SC-06均approved，35条稳定子REQ，原14候选11 P1 / 3 P2 / 0 pending。原始产品批准、后来文档人验及PR合并分别有证据；业务实现not_started、业务测试not_run不变。原消息精确时刻未知仍null。
- 用户已确认 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七类/五栏、奶油手绘UI、黄色卫衣白兔局部插画及P0/P1/P2和M0–M6治理保留。原小程序技术原文属于冻结历史，不覆盖已确认方向。
- **APP-DEC-01～06全部pending_user_approval**；SC-04小程序码替代未批准，原三分享P1及M2/M3/M6分期不回退。当前评估人工验收not_reviewed，评审人/时刻/证据null；[待决与风险门禁](docs/reviews/CR-APP-001/PENDING_DECISIONS.md)。
- 本轮首次适用检查已实际27/27组、43/43隔离负例、18/18知识源一致；最终暂存和最终HEAD另完整复验，结果及失败单独留证。旧16/16仅为旧交付或本次旧基线复测，不能代表整合后的验证结果。18份权威源整合后使用原生成器刷新知识包，生成HEAD不当最终提交。
- PR #6继续Open / Draft / 未合并；仅授权将main整合进本分支，不授权将PR #6合并进main或改为Ready。合并/后续任务/业务实现/云资源/数据库迁移/发布均不在授权内。完成后停止，等用户最终人工审查。

---

以下来自各固定提交的历史记录，旧not_reviewed/open/未导入等仅指当时；不得覆盖上方当前M0-02 accepted与PR #5 merged事实。

# CR-APP-001 当前平台决定与任务边界

2026-10-16 当前受控变更层：用户已确认目标客户端为 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七分类、五栏导航、奶油手绘UI及黄色卫衣白兔局部插画、P0/P1与P2边界、M0–M6治理继续保留。原微信小程序文本按冻结历史/待修订设计阅读，不得覆盖此明确方向。具体登录/推送/分享替代尚待决定，合规上线未验证。

[CR-APP-001独立评估](docs/reviews/CR-APP-001/README.md)是当前唯一授权任务；不创建Flutter工程、不写业务代码、不启动M0-03及以后、不合并PR或部署。PR #5的SC-01～SC-06产品范围已approved，但open/draft/未合并、M0-02最终人验not_reviewed；SC-04小程序码替代局部待批，其他批准不得回退。其历史日期/URL未知保留null。

以下保留原文及当时状态；当前方向和已核实的后来事件以上述CR层为准。

---

# ChatGPT × Codex × GitHub 知识同步政策

**GitHub main中合并的资料和代码是已生效工程事实；待合并PR必须另标状态。** 产品决定以V1.0原始来源和用户明确批准的受控变更为准。用户指定 `D:\suyin\campus_square_v1` 的34份资料为导入来源，PR #3现已合并；用户随后[明确验收M0-00并单独授权M0-01](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。本轮仅建立来源/版本/追踪与状态规则；不能以旧附件、远端旧文件或静态知识包反向覆盖原始本地资料。M0-01分支的改动在其PR合并前仍为待审工程变更。

1. Codex 完成具体 Issue 后，保留真实代码、测试日志与必要文档更新；同步更新 PROJECT_PROGRESS.md、HANDOFF.md 与 CHANGELOG.md。
2. 只有用户明确批准后的新产品决策，才能更新 DECISION_LOG.md、PRD、相关技术与验收资料；核心变更用 CR_TEMPLATE.md。
3. 以当前Git根目录为工作目录，先运行 `python scripts/build_chatgpt_pack.py`，再运行 `python scripts/check_knowledge.py`。检查文档链接、来源差异、敏感信息和Git diff后，只在已授权分支提交/推送；PR须人工审查，合并另需用户授权。脚本本身不提交、推送或部署。
4. ChatGPT 项目附件不会随 GitHub 自动刷新：手动替换过期 CHATGPT_KNOWLEDGE_PACK.md；若连接工具可读最新 GitHub，查询时仍要确认分支和版本。
5. 新聊天或新的 Codex 会话，首先阅读 AGENTS.md、PROJECT_CONTEXT.md、DECISION_LOG.md、PROJECT_PROGRESS.md、HANDOFF.md；再看实际 Issue、PR、代码和测试。
6. 无法访问最新仓库时必须说明“仅有静态快照，不能核实最新工程状态”。不要伪造测试、审批、已部署或账户授权。

## 原始来源、活动文档和历史证据

- 原始34份资料不改写；原样导入提交为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`。导入映射为 `repository/*` 到Git根目录、`word/*` 到 `docs/original_word/*`。`docs/archive/` 的旧清单保留原路径及原哈希，不是当前树的清单。
- AGENTS、README、PROJECT_PROGRESS、CHANGELOG是活动管理文档，本次获准在保留V1.0决定基础上整合；它们应如实不同于原始资料。差异和原始/当前SHA-256登记在 [整合记录](docs/sync/PR3_MANAGEMENT_INTEGRATION.md)及 [比较清单](docs/sync/evidence/pr3_source_comparison.json)。不为追求旧哈希而省略实际更新。
- `docs/reviews/M0-00/` 的三份报告、五个证据文件和旧哈希保持不变。历史输出清单的9项按导入提交核验；其中活动进度/日志现有2项不同是有意整合，另外7项仍应匹配。历史“未建立仓库/未创建PR”只描述当时审查，不覆盖现在工程状态。
- 代码、测试、文档、人工验收、批准和部署分别记录。M0-00材料人工验收与PR #3合并已分别发生，来源见本轮[批准快照](docs/reviews/M0-01/evidence/approval_record.json)；旧历史证据中的待验收按其原时点保留。M0-01自身待人工验收，M0整体未通过，不启动M0-02及后续任务，也不提前建立M0-13外部体系。

## 静态知识包的生成基准

现有生成脚本的“Git HEAD”是生成时工作区的检出基准，正文可能包含该基准之后尚未提交的本轮文档修改；不能将它称为快照最终提交或main已合并版本。最终提交使用PR实际head；每个内嵌来源另有哈希索引，检查应核对正文和源文件一致。

脚本的源哈希使用读取文本后统一换行的UTF-8内容；原始字节SHA-256见对应版本比较清单，两种口径分别核验。本轮用已有生成器刷新派生快照，不修改生成器或业务代码，不自动上传ChatGPT附件。现有结构脚本不检查完整语义或业务功能；M0-01补充结果另存[本轮验证](docs/reviews/M0-01/VALIDATION_REPORT.md)，不覆盖M0-00或PR #3历史结果。

## M0-01起的同步流程与触发条件

1. 接到具体授权后核实最新main、分支、来源版本与批准范围；先读五个入口文件。原始历史材料、当前活动文档、Word归档、UI资产和知识包分层登记，基准见[来源索引](docs/reviews/M0-01/BASELINE_SOURCE_REGISTER.md)。
2. 已授权需求/工程文档更新、状态变化、来源新增或批准实际发生时，关联D/REQ与任务，更新活动文件并保留原批准证据。审批和验收晚于历史快照时，新增后来事件，不修改旧快照的待审批字段。批准人/时间未知保持null。
3. Word归档只建立[格式映射](docs/reviews/M0-01/evidence/word_markdown_mapping.json)，不将不同格式哈希等同、不默默覆盖。需要实质同步时先列受影响章节、范围、版本及审批，按获准任务另存版本并执行真实排版核验；M0-01不修改原件。
4. UI规范/参考图/字体/素材分别登记版本、来源、用途、确认与许可。缺图或缺批准就记缺口；方向确认、详细初稿和候选建议分开。M0-03再处理具体视觉和素材确认，本轮不生成资产。
5. 发生文档/状态更新后从指定工作区运行原有知识包生成与检查命令，再核验18项源文本、正文和索引。生成脚本仅写本地派生文件；经当前授权的独立PR明确提交其更新，保留旧版本Git历史，不自动更新ChatGPT项目指令或附件。
6. 对来源或冻结选择冲突，保存双方路径/版本/原始字节哈希，列入[冲突登记](docs/reviews/M0-01/CONFLICT_REGISTER.md)；核心含义无法解释则停止受影响部分交用户裁决。不要择一覆盖历史，不将未完成的匿名、隐私和权限设计降低优先级。
7. 在独立分支记录实际检查、失败/修复/复验、未运行项及风险；检查diff/删除/秘密后提交PR。按[统一状态规则](docs/reviews/M0-01/STATUS_RECORD_RULES.md)分别记录文档、实现、验证、人工验收、授权、部署、阻断。人工审查和验收后才登记真实结论；合并仍另由用户决定，完成即停。


---

## 来源：AGENTS.md

# 2026-10-18｜M0-12 本地质量检查与CI入口

当前交付补充：精确工程提交501d274的20项检查全部通过；发布被自动审批阻断，尚未上传文件/创建PR或运行远端CI。须负责人明确批准完整发布清单到既有私有仓库wz901943-cmyk/campus-square，并创建Draft与运行无秘密基础CI；不绕过、不合并。见[当前验证状态](docs/reviews/M0-12/VALIDATION_REPORT.md)。下方“交付Draft”描述计划，不是已创建事实。

负责人“那你开始吧”明确启动M0-12。实时main基准为已合并PR #26的 `4e4fdd87b6306ae744cec3bd4f8c7d471d70f998`，独立分支 `feat/m0-12-quality-ci`。PR #26已合并，旧“不合并/不进入M0-12”属于当时停止点；本轮只替代当前工程质量任务的启动限制，产品/隐私与后续阶段门禁继续。

[交付入口](docs/reviews/M0-12/README.md)提供统一质量入口：Ruff格式/静态、Mypy类型、Prettier与Vue类型构建、Dart/Flutter检查、现有设计合同和匿名白名单、需求关联、有限秘密识别及Python/npm/Pub依赖公告审计。六层适用范围明确，241业务用例仍全部not_run，不宣称业务覆盖率。[实际验证](docs/reviews/M0-12/VALIDATION_REPORT.md)逐项记录失败修复、本地与远端结果，配置存在不当CI通过。

CI仅现有仓库的无秘密基础检查，contents:read、固定完整Action提交、单个标准临时runner/30分钟；安全元数据artifact保留7天，不上传含代码片段的原始子进程日志。未改main保护/敏感权限；本轮观察main protected=false，未声称仓库已经强制禁止绕过合并。无部署、Apple/签名、真实资料、采购或新服务账户。

本轮交付中文Draft PR，独立人工review仍not_reviewed，不自批GitHub APPROVE或M0整体验收，不合并或自动进入M0-13～15/M1。20外部缺口、3合同缺口、14风险和原APP待决保留。工具/新增开发依赖及原空壳格式调整属于当前工程细化；无新产品决定，不改决策日志或历史来源。完成当前检查与PR交付后停止。

<!-- M0_12_CURRENT_END -->

以下为M0-11及更早历史正文，原始字节保留；旧未合并和未启动状态按当时阅读。

---

# 2026-10-18｜M0-11 云端 iOS 模拟器构建补证

当前工程范围验收：engineering_scope_accepted_ios_simulator_build_verified。负责人按指导在Codemagic手动运行一次构建，随后提供结果/命令/SDK/机器日志截图与Runner.app.zip。构建输入为PR #26原提交f76f30f0ebe374545dbfde3ef8c22a3c219f3241；Flutter3.47.5/Dart3.13.4、Xcode26.6（17F113）、CocoaPods1.16.2，实际命令flutter build ios --debug --simulator成功。下载ZIP完整性及x86_64/arm64的iOSSimulator目标已实际核验。[补证与证据边界](docs/reviews/M0-11/CLOUD_IOS_BUILD.md)。

本次仅同步文档和脱敏结构化证据，不改工程代码/锁，不把原提交的编译称为更新后文档HEAD重建。完整原始日志、云端framework/engine精确提交、macOS完整版本及云端锁前后对比仍缺；模拟器启动、设备目标编译、真机、分发签名与TestFlight未验证。工程范围通过不等于M0整体或上线批准；241业务用例not_run，20外部缺口/3合同缺口/14风险及原APP待决继续保留。

本轮授权是更新并复验中文Draft PR #26，保持Draft、不合并、不改Ready，不进入M0-12～15/M1，不另触发云构建，不访问Apple/签名/付费/生产。独立人工review仍not_reviewed，不提交GitHub自批APPROVE。原202文件发布时的pending状态和32条运行记录为历史事实，以下原文保留。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 2026-10-18｜M0-11 本机工程骨架与可复现基础构建

负责人“好，开始下一步吧”启动M0-11，并选择“本机隔离搭建（推荐）”。基准main为已合并PR #25的5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。[本轮入口](docs/reviews/M0-11/README.md)与[验收状态](docs/reviews/M0-11/ACCEPTANCE.md)。本轮新授权替代下方旧“不启动M0-11/不建工程”的当时限制。

已建立Flutter Android/iOS空壳、Vue3管理端、FastAPI技术健康入口和worker包边界及真实依赖锁。Windows后端6项、Flutter分析/1项渲染、管理端构建与HTTP、Android debug APK及干净目录复现有实际成功证据；两个本机独立Linux引擎各6项基础用例、HTTP、Redis/Celery prefork合成闭环和双向隔离通过，探针/合成卷清理，引擎已停止。无M1业务、SQL迁移、CI、生产或真实学生数据。

仅本机工程交付具备证据，local_scope_ready_ios_native_build_pending；iOS尚无macOS/Xcode原生编译、签名和真机证据。Flutter3.47.5/Dart3.13.4实际配对锁定不批准最低OS/设备/iPad正式支持或性能预算。仅APP-DEC-05构建资源方向获批，其他APP待决、20外部缺口/3合同缺口/14风险及241业务用例not_run保持。本轮不自动接入云构建、采购、Apple账户、签名或发布，不进入M0-12～15/M1，不自批独立人工review或整体阶段验收；中文Draft交付实际状态以GitHub回读为准。

<!-- M0_11_CURRENT_END -->

以下为本轮前历史正文，保留原始字节。旧Draft/不合并/未启动只描述各自时点；原产品、隐私和审批约束继续有效。

---

# 2026-10-18｜APP-DEC-05 云端 iOS 构建方向受控登记

负责人已确认：iOS优先云端macOS + Xcode，Windows主要Flutter开发，优先现有iPhone真机测试；现有iPad作适用兼容验证，不自动扩大V1.0正式支持；实体Mac仅必要时备选，无当前采购计划。**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。**

基准main 9d8a0da94077c7423efd05ab311cd48669b21ece（PR #24已合并）。[登记与比较](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/README.md)、[原文与分项状态](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/owner_direction.json)、[最低成本路线](docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/LOW_COST_PLAN.md)。供应商只为候选，最低OS、完整设备矩阵/iPad正式支持、性能及预算未定；APP-DEC-01/02/03/04/06待批，07原规划不变。D/SC/P级、匿名权限、数据政策与14风险保留。

仅文档/官方资料核验，分支docs/app-dec-05-cloud-ios-build交付中文Draft PR，human_acceptance=not_reviewed。最新指令不授权合并或改Ready，替代旧任务自动合并惯例；完成后停止。M0-11只读后已停，本轮不恢复；不建Flutter工程/CI/云任务，不购Mac、不开付费服务或Apple会员，不访问Apple账户/证书/私钥、不新增生产Secrets，不签名/上传/发布。241业务用例not_run，20外部缺口和3合同缺口保留。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-18｜M0-10 测试设计与M1–M6依赖修正

- 负责人“开始下一步吧”启动本轮，沿用委托助手验收及检查/审查通过后普通合并指令，仅当前测试/依赖准备设计。实时基准PR #23已合并`b7309f22e539f0ed290f40e571dcc6a3dc4729d1`，独立分支`docs/m0-10-test-design`；M0-09的23/23与37静态检查作为历史证据，不冒称本轮业务重跑。
- [M0-10入口](docs/reviews/M0-10/README.md)：241条六层计划用例、35扩展REQ与100D路线、18旧用例对应、57节点/191依赖、7阶段门禁、8类计划环境与8项测法/待批阈值。所有业务用例not_run、实际证据和执行人空；35不是全项目分母，静态完整不当功能通过。当前：设计交付委托验收通过；业务用例全部not_run；实际检查/审查见[验证](docs/reviews/M0-10/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-10/FINAL_ACCEPTANCE.md)，精确提交另复验。
- 审查补充[依赖修正](docs/reviews/M0-10/DEPENDENCY_CORRECTIONS.md)：responses基础未来phase60→40以落实既有M2响应，真实双方完成/评价仍M4；原M0-08目录/证据字节不改，M0-14首批27不扩。M1私有文件/生命周期、M2审核/帖子举报、M3图片/评论会话举报、M4反馈/M6运营前置明确；无环不等于阶段就绪。
- 搜索全筛选、公告读写、处罚申诉3项新合同缺口保持open；M0-09的20外部缺口、6APP/14平台风险及G-IDENTITY/ADMIN/FORM/FILE/DATA/HISTORY/SCENE/REVIEW继续。M0-07用途期限和原D/SC/UIC/P级保留，D044保留分支B06不解除。不自批性能/设备/预算、权限或新阶段承诺。
- 没有运行环境/CI/工具安装、业务代码、SQL迁移、真实API/并发/设备/恢复、真实学生资料、采购或生产操作。先中文Draft，验收及检查后核对精确远端HEAD/base/文件/评论/检查，按授权普通Merge；不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-11/M1，下一项M0-11工程骨架与可复现基础构建须负责人单独启动。

<!-- M0_10_CURRENT_END -->

**以下为M0-09及更早历史正文，原字节保留。PR #23已实际合并；旧不启动M0-10仅约束当时，本轮已由负责人单独启动。其他产品/隐私/敏感权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-09 三环境、外部服务与授权清单

- 负责人“下一步吧”及后续“继续”启动本轮M0-09；沿用“你帮我验收了就行”的委托验收与检查/审查通过后普通合并指令，仅当前文档任务。实时基准PR #22已合并`dea76eefcc8d3043d73d6941b9f4429286a9b7c3`，独立分支`docs/m0-09-environments`。M0-08精确合并HEAD 20/20是历史证据，本轮不冒称重跑其模型测试。
- [M0-09入口](docs/reviews/M0-09/README.md)提供3个非运行环境profile、19项服务清单、12拟角色、9受控流向、20开放缺口、10类未报价费用模型、34书面场景与生产申请模板；46来源/35REQ保持。当前：设计交付委托验收通过；真实环境与服务尚未就绪，实际结果见[验证](docs/reviews/M0-09/VALIDATION_REPORT.md)和[验收](docs/reviews/M0-09/FINAL_ACCEPTANCE.md)，精确提交及合并后另复验。
- 仅已授权GitHub仓库元数据/能力实际核验；其他账户、云/微信/Apple/Secrets不访问，人员/资源/价格未知保持null。秘密仅占位引用，未建VM/engine、Docker、三环境、真实服务或新CI；静态审计不等于网络/IAM/TLS/扫描/恢复通过。
- M0-07已批用途期限与原D/SC/UIC/P级、图片/历史证据保留；6APP/14平台风险、D044保留分支B06及真实身份/文件/专业条件继续有效。没有采购/新预算、真实数据收集、权限变更、生产访问/删除/迁移/部署或上线批准。
- 本轮先中文Draft，适用检查和委托设计验收通过后核对精确远端HEAD/base/实际文件范围、评论和检查，按既有授权普通Merge；文件实际数量以本轮发布清单为准，不复用M0-08的38文件单独授权。不自批GitHub独立APPROVE，独立人工完整审查仍not_reviewed。完成后停止，不启动M0-10/M0-11/M1；下一项为M0-10测试设计与依赖修正。

<!-- M0_09_CURRENT_END -->

**以下为M0-08及更早历史正文，原字节保留。PR #22已实际合并；旧不启动M0-09仅约束当时，本轮已由负责人单独启动。其余产品、隐私、敏感权限和上线门禁继续有效。**

---

# 2026-10-18｜M0-08 数据模型设计交付委托验收通过

- 负责人“好，下一步吧”启动本轮M0-08，沿用“你帮我验收了就行”的委托验收及检查/审查通过后普通合并授权；仅当前任务。基准PR #21已实际合并`f3d228e14f151037c3d24a2d4c1d185103fbbbb0`，独立分支`docs/m0-08-data-model`。
- [M0-08入口](docs/reviews/M0-08/README.md)提供80个分期实体/558列、131外键、161项含临时CHECK的结构化行检查、27首批静态依赖、29事务合同，7分类/11表单、51API、35REQ及45条书面场景。64个合成目录/关系/容量检查已实际运行；完整最终检查及验收见[报告](docs/reviews/M0-08/VALIDATION_REPORT.md)和[最终验收](docs/reviews/M0-08/FINAL_ACCEPTANCE.md)，预验收20/20已实际通过，设计交付通过委托验收；精确最终HEAD另复验。
- M1私有files前置、公告/反馈任务归属、真实双方完成/互评、同帖/同会话/同申请人及正式占额明确；P2不落首批表。旧DATABASE_DESIGN原文/原图/历史证据和原D/SC/UIC/P级不改，M0-07已确认用途/期限及批准快照保留。
- 字典/迁移顺序为设计记法，未解析执行SQL、未建库/跑Alembic/真实并发/恢复/设备测试。6APP/14风险、D044保留分支B06、身份/文件/数据专业条件、敏感任务/MFA、G-FORM/G-SCENE/G-HISTORY/G-REVIEW不解除，不收真实材料、不自批敏感权限或上线。
- 本轮先中文Draft，经委托最终验收/适用检查后核对精确远端HEAD、base、文件、评论和检查，普通Merge，结果以GitHub回读为准。不自批独立GitHub APPROVE；完成本轮后停止，不启动M0-09/M1、真实删除、迁移、采购或部署。

<!-- M0_08_CURRENT_END -->

**以下为M0-07及更早历史正文，原字节保留。PR #21已合并；旧M0-07待PR或不启动M0-08只描述原时点，本轮由负责人单独启动。其余政策/隐私/权限/上线门禁继续有效。**

---

# 2026-10-18｜M0-07 用途与期限已确认，设计交付委托验收通过

- 负责人“继续下一步吧”启动本轮，继而明确“确认 POL-01～08，按方案继续验收与合并”。[批准原文/精确方案快照与哈希](docs/reviews/M0-07/evidence/owner_policy_approval.json)单列，政策批准不推定真实资料收集、专业核验或生产操作授权。
- 基准PR #20已合并`08d421890bd9161faa66856f0263b9a38ff685f2`；独立分支`docs/m0-07-data-lifecycle`。[M0-07入口](docs/reviews/M0-07/README.md)交付25类数据、12类期限、8项已确认政策、12项文件规则、40条书面走查与58个合成模型检查；来源49项、35REQ不改，实际最终验收见[阶段出口](docs/reviews/M0-07/STAGE_EXIT_REPORT.md)。
- 设计交付已通过委托助手最终验收，确认后预验收18/18；确认前记录按历史保留，当前HEAD另复验。中文Draft PR经检查/审查通过后核对精确远端HEAD、base、文件、评论和检查，再按明确授权普通Merge；实际结果以GitHub回读为准，不自批独立GitHub APPROVE。
- G-DATA的负责人用途/期限前置已满足，主体/处理依据/告知/专业与未成年人核验、服务/身份仍待齐备，不收真实证明。D044保留分支与Apple张力B06仍open；6APP/14风险及G-HISTORY/G-REVIEW、敏感任务/MFA、M1私有文件前置不解除。原D/SC/UIC/P级、原图与历史证据保留。
- 完成本轮最终审查与合并后停止，不自动启动M0-08/M1、真实删除、迁移、采购或部署；文档/合成检查不作为API、文件扫描、设备、数据库恢复或上线通过。

<!-- M0_07_CURRENT_END -->

**以下为PR #20基准及更早历史正文，原字节保留。PR #20已实际合并；本轮M0-07已获单独启动和用途/期限确认，其他门禁按当前证据保留。**

---

# 2026-10-18｜M0-06 API、DTO与业务状态合同

- “好，继续下一步吧”授权本轮M0-06，沿用“你帮我验收了就行”的委托审查；随后“没合并的就帮我合并了吧”明确授权审查/适用检查通过后的普通PR合并。独立分支`docs/m0-06-api-contracts`，main基准`6e2dfae5b1ecd5cf05c7541d7087c8ab1cdb1091`。
- PR #19已在精确HEAD复验13/13、核对无评论/review/thread/check-run后按授权普通Merge，M0-05已进入main；原独立人工review仍未发生。旧“不合并/不启动M0-06”仅为历史停止点；本轮不篡改旧证据。
- [M0-06入口](docs/reviews/M0-06/README.md)提供51个HTTP操作、68个封闭schema、WS stored确认/补拉、23条状态事件约束与40条书面场景。70个合成正例通过、47个负例被拒绝；设计交付已通过委托助手验收，17/17组预验收检查通过。schema/示例校验不代表API/权限/数据库并发已实现或通过。[验收记录](docs/reviews/M0-06/evidence/acceptance_record.json)。
- 明确8类实施门禁：登录提供方、敏感审批/MFA、未定分类字段、文件传输/检测、数据用途/期限、请求预览/历史、场景资格/代申请、匿名评价投影。6APP仍待批、14风险open；D/35REQ/SC/UIC/P级、原图和历史证据保留。
- 本轮先Draft，助手受托验收及检查通过后，核对精确远端HEAD/评论/检查并按已获授权普通Merge；结果以GitHub回读为准，不预先宣称合并。独立人工review、M0整体、运行/设备/上线分别记录，无GitHub自批APPROVE。
- 本轮完成后停止，不自动启动M0-07/M1、Flutter业务、迁移或部署；下一项为M0-07数据政策/文件/生命周期设计。

<!-- M0_06_CURRENT_END -->

**以下为M0-05及更早时点历史原文，原字节保留。PR #19待合并/不得合并及不得启动M0-06已由本轮明确授权与实际合并更新；其他产品、敏感权限、平台、数据及上线门禁继续有效。**

---

# 2026-10-18｜M0-05身份、匿名与敏感权限设计

- 负责人“好的，你执行下一步吧”授权本轮，随后“你帮我验收了就行”明确委托助手验收；独立分支`docs/m0-05-permission-matrix`，实时main基准`758589ed7768f93ccbc4390f3a613bd97bb108ef`。PR #17/#18均已合并，M0-03设计为accepted_by_delegated_assistant；原素材/横幅和图标暂选不变。
- [M0-05入口](docs/reviews/M0-05/README.md)交付14种逻辑身份/上下文角色、40条权限规则、单帖/单会话匿名标识范围、敏感字段/任务/MFA/撤权规则和67条书面场景。实际检查与委托验收见该入口；不将文档走查记为后端越权测试。
- 本轮M0-05设计交付已通过委托助手验收（accepted_by_delegated_assistant），验收者Codex助手；独立人工review仍not_reviewed。[验收记录](docs/reviews/M0-05/evidence/acceptance_record.json)绑定实际检查与开放实施门禁。M0-04前置资料已核对适用，原独立人验/未运行项不篡改；会话三个候选数值不定稿。
- APP-DEC-01～06仍待批、14风险open。敏感调阅/追溯/赋权/解冻无实际审批配置则拒绝；具体请求/历史/代申请/匿名聚合与数据政策仍留后续合同，不借文档批准缺失的权限。
- 本轮交付独立Draft PR，任务启动及委托验收不推定合并授权；不自批GitHub APPROVE、不修改main、不强推、不自动启动M0-06/07、M1或Flutter业务/数据库迁移/部署。D/35子REQ/SC/UIC/P级及原图/历史证据保留。

<!-- M0_05_CURRENT_END -->

**以下为PR #18及更早时点历史正文，按原字节保留。旧“不启动M0-05”已由本轮明确授权更新；旧PR待合并或M0-03未通过只表示原时点。其他产品/敏感权限/平台/数据/上线门禁继续有效。**

---

# 2026-10-17｜M0-03 补充设计确认与合并授权

负责人针对“补充设计确认”和“PR #18 审查/合并”明确指令：“好，帮我把这两项做了吧。”本轮据此完成首页横幅的委托助手设计验收（accepted_by_delegated_assistant），App图标仍为用户暂定，不推断最终冻结或独立人工逐项批准。[审查/范围与合并停止条件](docs/reviews/M0-03-ACCEPTANCE/CLOSEOUT_REVIEW.md)、[本轮授权和审查记录](docs/reviews/M0-03-ACCEPTANCE/evidence/closeout/review_record.json)。

PR #18已获检查通过后的明确合并授权，按精确审查HEAD普通Merge；此新授权替代下方旧“保持Draft/不得合并PR18”要求，实际执行结果以[GitHub PR18](https://github.com/wz901943-cmyk/campus-square/pull/18)回读为准，不提前声称已合并。横幅源PNG/提示词、47素材、38参考图和历史验收均保留；最新设计确认见横幅manifest及本轮记录。

本轮结束后停止：M0-03原设计阶段验收保留，6APP待决/14风险及M0整体/运行设备/上线门禁不变，不启动M0-05/M1/Flutter业务开发。

以下为本轮前历史正文，原始字节保留。旧待确认/未合并/禁止合并仅约束各自时点；当前以本轮明确授权和实时PR事实为准。

---

# 2026-10-17｜M0-03设计阶段委托验收通过

- 负责人再次明确委托“M0-03你帮我验收了吧”。助手复查后给出**M0-03设计阶段 accepted_by_delegated_assistant**，见[最终验收报告](docs/reviews/M0-03-ACCEPTANCE/FINAL_ACCEPTANCE.md)和[验收记录](docs/reviews/M0-03-ACCEPTANCE/evidence/final_acceptance.json)。不是独立人工review或上线验收。
- 原素材缺口已用46个独立图标和1张已认可示例的普通背包白兔补齐，共47张透明PNG；[素材清单](docs/design/assets/v1/manifest.json)逐项绑定用途、来源、哈希和实际提示词。来源为负责人ChatGPT声明及后续明确AI编辑授权，不打包未知字体/第三方素材库。
- 38张原图及历史证据不改，36图最终确认保留；两主题各18角色、23参数与32色对结论保留。其余整页场景插画为参考，后续用到时再登记独立文件，不将全量装饰抠图或未来真机验证加作本阶段门槛。
- UIC-P01～03原批准、D/SC/P级不回退，6APP待决和14风险仍开。M0-04 PR #17已合并；M0整体、M0-04独立人验和上线不因此通过。
- 本轮在`docs/m0-03-acceptance`更新PR #18，保持Draft/未合并；不推送main、不强推、不启动M0-05/M1/Flutter业务开发。实际HEAD及PR状态以GitHub回读为准。

<!-- M0_03_FINAL_ACCEPTANCE_CURRENT_END -->

**以下保留本轮补齐素材前及更早的历史原文，原字节不变。旧“素材缺失/完整阶段未通过”描述当时；本轮47素材和最终委托验收结论以上节及所链证据为准，其余产品/隐私/平台/上线边界继续保留。**

---

# 2026-10-17｜M0-03委托验收最新状态

- 负责人“你帮我验收了吧”授权本轮受托审查，随后明确这批图使用“ChatGPT 图片生成”。[验收报告](docs/reviews/M0-03-ACCEPTANCE/README.md)及[机器记录](docs/reviews/M0-03-ACCEPTANCE/evidence/acceptance_record.json)为当前叠加结论。
- **设计规范及M0-03C具体视觉参数通过委托设计审查；完整M0-03仍未通过，待独立可复用插画/图标及对应来源用途记录补齐。** 接受两主题各18角色、23参数及指定配色数学结果，不把整页图当生产素材，不追加真机/独立人工通过。
- 36图原最终确认、38图/源文件/历史记录与D/SC/P级不改；UIC-P01～03原批准保留，6项APP待决与14风险仍开。新查看9图，全部38图做文件完整性复查，不冒称本轮逐图全量视觉验收。
- 当前main基准`6c8f401ce9a3282e1e3dc1e9d9988cab7d648f64`，M0-04 PR #17已合并。本轮独立分支`docs/m0-03-acceptance`，交付Draft PR；不自动合并或启动M0-05/M1/客户端开发。
- 本次验收者为Codex助手；不是独立人工review，也不是负责人逐数值亲自确认。原候选/旧not_reviewed字段按当时保留，当前设计结论以本轮哈希绑定记录为准。

<!-- M0_03_ACCEPTANCE_CURRENT_END -->

**以下为基准main及更早时点的历史原文，原字节保留。旧“生成工具未知/参数未审查”由上方新来源与委托结论补充；完整阶段缺口及其他批准边界没有自动解除。**

---

# 2026-10-17｜M0-04技术版本与基础参数准备

- 最新核验基准main为`c6b03d4a213ec7a994672ce668189a6510178e47`，PR #16已合并；负责人“好，下一步吧”及“继续”授权本轮M0-04，独立分支`docs/m0-04-technical-baseline`。
- [M0-04入口](docs/reviews/M0-04/README.md)：版本与锁定选择、依赖冲突修正、37项候选参数、单校设计schema、实际兼容/中文检索探针。28个配置负例与6个SQL查询通过；失败及受限条件单列，不冒充业务、设备、完整性能或上线通过。
- 本轮普通工程选择有记录；字段/会话/幂等等数值是有单位/用途/来源的候选，涉及身份/数据/业务的合同仍待后续审查。APP-DEC-01～06仍待批，14风险open，UIC-P01～03原批准不回退；完整M0-03仍未验收。
- Flutter SDK/Dart配对、Android/iOS及Linux Redis/Celery实际兼容未运行；中文trgm优化候选未选，基础参数化ILIKE与Windows Selector异步探针通过。[真实结果与限制](docs/reviews/M0-04/VALIDATION_REPORT.md)。
- 本任务人工验收仍not_reviewed、人员/时刻/证据空。交付独立Draft PR；当前阶段启动授权不被解释为新PR合并批准，不自批、不修改main。实际PR/HEAD以GitHub回读为准。
- 没有业务工程、业务迁移、Flutter/HarmonyOS开发、真实服务采购/生产访问/部署；探针仅仓库外隔离合成数据。完成交付后停止，不自动启动M0-05/M1。

<!-- M0_04_CURRENT_END -->

**以下为PR #16及更早时点的历史记录，原字节保留。旧“M0-04未启动”及旧任务停止文字仅描述当时；本轮M0-04已获单独启动授权，其他产品/视觉/素材/平台/人验门禁不因此改变。**

---

# 2026-10-17｜M0-03C视觉候选、三项产品批准与阶段核对

- PR #14、#15均已合并；本轮实际GitHub main基准`edff736d212379f7b393d31a4b228a8b593e408d`（PR #15合并提交），独立分支`docs/m0-03c-ui-closure`开展用户“帮我继续做吧”授权的M0-03C。
- 本轮在具体三项方案问题下收到“批准上述三项方案”：**UIC-P01标题、UIC-P02固定话题、UIC-P03人数/代申请规则均approved**。详见[方案及影响](docs/reviews/M0-03C/PRODUCT_DECISION_PROPOSALS.md)、[批准原文/提案哈希](docs/reviews/M0-03C/evidence/product_approval.json)和DECISION_LOG最新层；只改变这三项，旧待决保留为历史。
- [本轮入口](docs/reviews/M0-03C/README.md)：两主题各18色角色、23参数候选、16组件/30状态映射、32组指定色对数学计算，以及素材来源盘点和阶段退出核对。候选值尚未获具体视觉批准；无新UI图，不修改38张原图。
- 原36图全部user_confirmed_final，旧2图及其详细视觉验收、两个归档人验仍not_reviewed；原索引/来源、D/SC及M0-03A/B证据不改写。独立素材/字体和许可凭据未提供，完整M0-03仍未完成/未验收，见[退出报告](docs/reviews/M0-03C/STAGE_EXIT_REPORT.md)。
- 常规文档审查/检查及合并沿用用户明确授权：先Draft，助手审查无文档阻断且检查通过后转Ready，以预期HEAD普通Merge，不直接推送main或强推、不伪造独立人工review。实际合并状态及最终main HEAD以GitHub回读和最终交付为准，见[审查](docs/reviews/M0-03C/evidence/review_record.json)/[验证](docs/reviews/M0-03C/evidence/validation_results.json)。
- APP-DEC-01～06仍待批、14风险open；本轮批准不覆盖平台/视觉/许可/阶段验收。M0-04、Flutter/HarmonyOS、业务实现、迁移/部署未启动。本轮已授权审查/合并后停止，不自动推进下一阶段。

<!-- M0_03C_CURRENT_END -->

**以下是PR #15及更早时点原始记录，按原字节保留。旧PR #15待合并及UIC-P01～03相关标题/话题/人数“待决”只描述当时；当前PR已合并、本轮三项已批准。其余视觉/素材/APP/归档与阶段验收门禁不因上述批准或合并自动改变。**

---

# 2026-10-17｜M0-03B文字规范补齐及委托审查/合并

- PR #14已按用户新增明确授权，经助手文档审查与13/13复验后合并。当前GitHub main基准 `41a9c6fec5ac2f050f4a5779e4da5557c0ccc05c`；M0-03A原结果不改写，未虚构独立人工APPROVE review。
- 用户“你能不能帮我补齐”授权本次M0-03B页面/字段/组件/角色/异常状态文字规范；随后“你要是审查完觉得没问题就替我合并了”进一步授权检查及助手审查通过后合并本次文档PR。**该新授权替代旧任务的不得合并/保持Draft停止边界，仅限本次文档及PR #14依赖，不授权产品改动或客户端开发。**
- 分支`docs/m0-03b-ui-state-spec`以最新main为基准，先提交Draft PR，检查/审查通过后转Ready并按预期HEAD普通Merge；不直接推送main或强推。合并结果/最终main以GitHub实际回读及最终交付为准，本段不预先宣称本次新PR已合并。
- [M0-03B入口](docs/reviews/M0-03B/README.md)：35个页面族含11表单、16组件、17动作、30通用状态、8类角色；38图及19审计状态组均有对应，原13项发现逐项写明处理/剩余边界。常规审查由助手承担，见[审查记录](docs/reviews/M0-03B/evidence/review_record.json)与[验证报告](docs/reviews/M0-03B/evidence/validation_results.json)。不把助手审查写成独立人工验收。
- 36图仍user_confirmed_final，另2张旧图及not_reviewed视觉验收保留；两次归档人工验收仍not_reviewed。原图/索引/来源、既有产品决定/P级、旧规范和历史证据不改写；APP-DEC-01～06仍待批，14风险open。标题、标签字典、多人占额、参数及素材/深色配色仍按明确的批准/待决性质处理。
- 本次补齐的是文字规范，完整M0-03未完成；M0-04、Flutter/HarmonyOS、业务实现、迁移/部署未启动。本次审查与已授权合并完成后停止，不自动推进下一阶段。

<!-- M0_03B_CURRENT_END -->

**以下为M0-03A及更早时点历史原文，按原字节保留。旧PR #14保持Draft/未合并/不启动M0-03B只描述当时状态；其PR已合并，本次有限补齐与条件合并授权以上节为准。旧人工验收或平台/产品限制不因合并自动改变。**

---

# 2026-10-17｜M0-03A有限子任务：现有UI对应审计

- **PR #11、#12、#13均已合并。** 本轮实时核对的GitHub main基准为 `32b39f9b0837d94fa3ffa52e919c920276cadc5e`（PR #13合并提交，北京时间14:16:48）；本次工作仅在 `docs/m0-03a-ui-crosscheck`，不修改main。
- 用户在M0-03A范围说明后回复“好的，你往下推进”，本轮已获准逐图对照38张原图、需求和文字规范，登记差异/缺口，更新必要状态与知识包并提交独立Draft PR。**该授权仅限M0-03A审计子任务，不授权完整M0-03或客户端实现。**
- 交付：[审计入口](docs/reviews/M0-03A/README.md)、[38图对应矩阵](docs/reviews/M0-03A/REFERENCE_REQUIREMENT_MATRIX.md)、[13项开放差异/19组状态记录](docs/reviews/M0-03A/DIFFERENCES_AND_GAPS.md)及可复核机器证据。逐图观察为静态AI审计；本任务人工验收仍 `not_reviewed`，评审人/时间/证据为空，不冒充独立人工审查。检查实际结果见[验证报告](docs/reviews/M0-03A/evidence/validation_results.json)。
- 36张批量原图仍全为 `user_confirmed_final`，原首页与三联图共2张及其 `not_reviewed` 详细视觉验收状态保留；合计38张。两次归档交付人工验收仍 `not_reviewed`。不因本次对应审计推断已验收图片、归档或产品口径。
- 不改原图/产品决策/P级，不新增UI；APP-DEC-01～06仍pending_user_approval，14项风险门禁仍open。完整M0-03、M0-04、Flutter/HarmonyOS及业务开发均未启动。四个澄清点仅供负责人审查，不代作默认决定。
- 本次PR保持 **Open / Draft / 未合并**；不改Ready、不合并、不提交main。文档及完整性检查完成并提交Draft PR后停止，等待负责人审查；最终交付HEAD以本次PR实际HEAD为准。

<!-- M0_03A_CURRENT_END -->

**以下为PR #13及更早时点原始记录，正文按原字节保留。旧“不得启动M0-03A”描述当时授权边界，已由本节有限授权更新；旧“本次PR/Draft/未合并/完成后停止”只约束相应历史任务。PR #11/#12/#13当前均已合并，但合并不等于图片最终确认、归档人工验收或本任务人工验收。当前执行以本节及M0-03A任务记录为准，其他产品/隐私/审批约束继续有效。**

---

# 2026-10-17｜PR #12 合并后当前状态

- **PR #11、PR #12 均已 closed / merged 到 main。** PR #11 合并提交 `06ac761c3df32dac52b62e9958427d4878e2cbdf`，北京时间13:44:25；PR #12 合并提交 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`，北京时间13:58:35。此次 GitHub 实时拉取的 **main HEAD 为 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`**，这是本轮基准，不能冒充本次新修正 PR 的最终 HEAD。
- 本次仅在独立分支 `docs/post-pr12-status-sync` 修正合并后状态并刷新知识包。本次新修正 PR 保持 **Open / Draft / 未合并**，人工验收 `not_reviewed`，不自批、不改 Ready、不修改 main、不合并本次新 PR；最终提交以该新 PR 实际 HEAD 为准。[本轮状态、审计和验证](docs/sync/POST_PR12_STATUS_SYNC_20261017.md)。
- **三个对象分别记录：** PR #11/#12 已合并；36张批量图片全部 `user_confirmed_final`；两次归档交付的人工验收仍 `not_reviewed`，评审人/时刻/证据保持空，不推断独立人工审查。另两张首页/三联规范原图同时保留，共38张，原图、索引、来源清单和已有产品决策不改写。
- APP-DEC-01～06 仍 `pending_user_approval`，十四项风险门禁仍 open。不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发，不新增 UI、不改图片，不构建、迁移、部署或替换外部 ChatGPT 附件。完成本次修正后停止，等待负责人审查。

<!-- POST_PR12_CURRENT_END -->

**以下为 PR #12 合并前及更早时点的历史记录，原始正文完整保留。旧“PR #12 未合并/保持 Draft/不得合并 PR #12”及“等待负责人审查 PR #12”仅约束当时任务，不再是当前执行指令；当前已合并事实与本次新 PR 的待审边界以上节为准。图片最终确认与归档人验继续独立，不用历史待确认文字回退36图。**

---

# 2026-10-17｜本次任务边界与最新状态

PR #11 已于北京时间13:44:25合并，main核验基准 `06ac761c3df32dac52b62e9958427d4878e2cbdf`；本次仅获授权将其安全同步到既有 PR #12，协调五份重叠文档、刷新知识包并执行适用检查。PR #12 保持 Open / Draft / 未合并，交付人验 not_reviewed；36图均 user_confirmed_final，另两张首页/三联图同时保留。下方各旧“PR #11 未合并”和此前任务授权文字按原时点保留；当前授权与停止条件以本节、PROJECT_PROGRESS、HANDOFF及[同步报告](docs/sync/PR12_UI_ARCHIVE_RECONCILIATION_20261017.md)为准。不修改main、不合并PR #12、不启动M0-03A/完整M0-03或Flutter开发；完成后停止。

---

# 2026-10-17｜PR #9 合并后权威状态同步

- GitHub 实时核验（UTC 2026-10-17T02:03:52.576Z）：**[PR #9](https://github.com/wz901943-cmyk/campus-square/pull/9) 已 closed / merged，目标 main**；北京时间 2026-10-17 09:53:49 合并。普通 Merge 提交及本轮基准 main HEAD 均为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`；这是观察/生成基准，最终交付提交以新 PR 的实际 HEAD 为准。
- 本轮仅进行文档治理、状态同步和知识包刷新，独立分支 `docs/post-pr9-status-sync`，交付新 Draft PR，人工验收 `not_reviewed`。PR #9 的历史 Open / Draft / 未合并、旧 main `16c060f7b626d6d8a78d030742943c9a9ed145a4` 均按原时点保留，不能覆盖本节；本轮新 PR 的待审状态不指 PR #9。
- PR #9 文档验证不等于业务代码、Flutter 客户端、真机/性能、部署或上架测试通过。M0-03 与任何后续任务仍须单独授权；本轮不批准、不合并、不改 Ready、不开发客户端。
- Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发；FastAPI 与既有架构不变。M0-02 accepted / PR #5 merged、SC-01～06 approved、35 条稳定 REQ 保持；APP-DEC-01～06 全部 `pending_user_approval`，SC-04 替代未批准，14 项风险门禁仍 open。D001–D100、七类/五栏、P0/P1/P2、奶油手绘 UI、黄色卫衣白兔局部插画不变。
- 双父、文件范围、检查、局限与独立活动证据见 [本轮同步记录](docs/sync/POST_PR9_STATUS_SYNC_20261017.md)。知识包由原脚本真实生成，时间/HEAD/18 源哈希分别核验；未上传或替换 ChatGPT 外部附件。

**以下各“当前”、旧 main 和待审措辞均为原交付时点历史记录；原需求/设计约束仍有效。本节新增事实优先于下方旧状态，不回填旧机器证据，也不推断 PR #9 的独立人工验收或业务验收。**

# 2026-10-17｜PR #8 后当前项目状态

- 本轮核验的 **main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6 已合并 `b11817290ed7d665cea0a676fcaca0a29582a9de`，PR #7 已合并 `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`，PR #8 已合并 `16c060f7b626d6d8a78d030742943c9a9ed145a4`。这是本轮分支起点/观察基准，不冒充本分支最终提交。
- **CR-APP-001 迁移影响评估已获项目负责人接受（accepted），PR #6 合并已获其明确授权并完成。** GitHub 原生 APPROVE review 因作者不能批准自己的 PR 而未创建；现有 review 列表为空，不声称有独立 reviewer approval。依据为负责人本次指令与已合并的合并后状态记录，原消息精确时刻/永久链接仍未知。
- 当前客户端方向：**Flutter + Dart，首期 Android 与 iOS；HarmonyOS 为后续第三客户端适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL/Redis/对象存储及既定产品不变。原微信小程序技术文字只属历史基线，不是当前实施指令。
- M0-02 accepted / PR #5 merged；SC-01～SC-06 approved，35 条稳定子 REQ，原14候选 11 P1 / 3 P2 / 0 pending。APP-DEC-01～06 全部 `pending_user_approval`；SC-04 小程序码替代未批准，B01–B07、R08–R14 全部 14 项风险门禁仍 open。D001–D100、P0/P1/P2、七类/五栏、奶油手绘 UI 与黄色卫衣白兔局部插画保持原约束。
- 本次仅为 **PR #8 后全局状态一致性审查与必要文档修复**，独立分支和新 Draft PR 待负责人审查；本任务人工验收 `not_reviewed`，不授权批准、合并或改为 Ready。M0-03、Flutter/HarmonyOS 工程、业务实现、业务/真机/性能测试、迁移和部署均未启动；已合并文档不等于客户端实现或测试通过。
- 本轮状态、逐条 A/B/C/D 分类、检查及局限见 [全局审查记录](docs/reviews/CR-APP-001/POST_PR8_STATE_AUDIT.md) 与 [当前机器状态](docs/reviews/CR-APP-001/evidence/post_pr8_audit/current_state.json)。知识包必须用既有生成器重建，并核对 18 源正文/哈希；源中冻结设计和历史记录按原时点阅读，不以覆盖说明代替生成。

**下方是各早期交付时点的记录。旧标题中的“当前”、PR #6/#7/#8 待合并/待审及旧 main SHA 仅描述当时，不覆盖本节；仍有效的需求与工程约束继续保留。PR #7 的“后续状态同步 PR”即已合并的 PR #7，本轮新 Draft PR 是另一独立交付。**

# 2026-10-17｜PR #6 合并后当前权威状态

> 本节是后于下方历史记录追加的当前状态覆盖层。遇到冲突时，以本节及最新合并的 main 为准；旧记录保留用于审计，不得把历史快照当成当前状态。

- **PR #6（CR-APP-001）已合并。** GitHub 合并时间：2026-10-17T00:36:58Z；普通 Merge 提交：[`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。合并提交第一父节点为原 main `428dd210df0db06ce7f272b3194b8dfb66925d88`，第二父节点为已审查 PR HEAD `203c5462071f643ab4e5950ddf63757acb145bae`；本次合并覆盖 63 个文件。
- 项目负责人于 2026-10-17 已审阅并接受该迁移影响评估，且明确授权合并；**当前项目方人工接受状态为 accepted**。GitHub 没有独立 APPROVE review：GitHub 拒绝 PR 作者批准自己的 PR（HTTP 422），因此不得声称存在独立 reviewer approval。
- 下方历史记录中关于 PR #6 的 `Open / Draft / 未合并`、该评估的 `not_reviewed` 以及“等待负责人最终审查”的表述，均保留为合并前时点记录，**不再代表当前 PR #6 状态**。其它关于客户端实现、业务测试、设备/性能测试、部署或上架验收的 `not_run` / `not_reviewed` 状态仍然适用。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁仍为 open。M0-02 仍 accepted，PR #5 仍 merged；D001–D100、35 条稳定子 REQ 与既有优先级不因 PR #6 合并而改变。
- PR #6 交付的是文档、迁移影响评估与治理证据，**不代表已实现或验收 Flutter 客户端**。没有启动 M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移或部署。
- 当前后续状态同步工作仅更新文档权威状态；其独立 PR 将保持 Draft / 未合并，等待项目负责人审查。本次授权不包含批准或合并该后续 PR，也不授权启动客户端开发。

---

# APP-DEC-07｜HarmonyOS 后续适配决策补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认：**Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。** HarmonyOS 不属于当前 Android/iOS 首期实施范围；后续启动须另建实施任务、技术评估、测试和人工验收。[APP-DEC-07 登记](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md)；批准来源为本次用户明确指令，精确时刻/原消息永久链接未知留空。

本次仅登记与文档同步，不重做下方已完成的 reconcile，不修改 D001–D100 或 Android/iOS 迁移结论。APP-DEC-01～06 仍全部 pending_user_approval；本决策不授予任何客户端开发、M0-03、PR #6 合并或人工验收权限。下方整合记录按其原时点保留；本补充只追加平台规划及客户端无关的架构约束。

# CR-APP-001-RECONCILE｜当前整合状态

本轮仅将最新main通过普通Git Merge整合到既有PR #6分支并复验。核验main：`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6起点：`09f32148f396d763fb0762848127c94164709c23`。当前事实以本节及[整合记录](docs/reviews/CR-APP-001/RECONCILE_REPORT.md)为准。

- **M0-02 accepted，PR #5 merged**（GitHub实际合并时间2026-10-16T14:09:56Z）；SC-01～SC-06均approved，35条稳定子REQ，原14候选11 P1 / 3 P2 / 0 pending。原始产品批准、后来文档人验及PR合并分别有证据；业务实现not_started、业务测试not_run不变。原消息精确时刻未知仍null。
- 用户已确认 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七类/五栏、奶油手绘UI、黄色卫衣白兔局部插画及P0/P1/P2和M0–M6治理保留。原小程序技术原文属于冻结历史，不覆盖已确认方向。
- **APP-DEC-01～06全部pending_user_approval**；SC-04小程序码替代未批准，原三分享P1及M2/M3/M6分期不回退。当前评估人工验收not_reviewed，评审人/时刻/证据null；[待决与风险门禁](docs/reviews/CR-APP-001/PENDING_DECISIONS.md)。
- 本轮首次适用检查已实际27/27组、43/43隔离负例、18/18知识源一致；最终暂存和最终HEAD另完整复验，结果及失败单独留证。旧16/16仅为旧交付或本次旧基线复测，不能代表整合后的验证结果。18份权威源整合后使用原生成器刷新知识包，生成HEAD不当最终提交。
- PR #6继续Open / Draft / 未合并；仅授权将main整合进本分支，不授权将PR #6合并进main或改为Ready。合并/后续任务/业务实现/云资源/数据库迁移/发布均不在授权内。完成后停止，等用户最终人工审查。

---

以下来自各固定提交的历史记录，旧not_reviewed/open/未导入等仅指当时；不得覆盖上方当前M0-02 accepted与PR #5 merged事实。

# CR-APP-001 当前平台决定与任务边界

2026-10-16 当前受控变更层：用户已确认目标客户端为 **Flutter + Dart，支持 Android 与 iOS**；FastAPI、Vue 3、七分类、五栏导航、奶油手绘UI及黄色卫衣白兔局部插画、P0/P1与P2边界、M0–M6治理继续保留。原微信小程序文本按冻结历史/待修订设计阅读，不得覆盖此明确方向。具体登录/推送/分享替代尚待决定，合规上线未验证。

[CR-APP-001独立评估](docs/reviews/CR-APP-001/README.md)是当前唯一授权任务；不创建Flutter工程、不写业务代码、不启动M0-03及以后、不合并PR或部署。PR #5的SC-01～SC-06产品范围已approved，但open/draft/未合并、M0-02最终人验not_reviewed；SC-04小程序码替代局部待批，其他批准不得回退。其历史日期/URL未知保留null。

以下保留原文及当时状态；当前方向和已核实的后来事件以上述CR层为准。

---

# AGENTS.md

适用：校园信息广场 Monorepo。版本：设计基线 V1.0；2026-10-14。来源：首轮 D001–D100，详见 `docs/requirements/DECISION_MATRIX.md` 与来源证据。此文件是工程约束，不代表项目已开发、测试或上线。

## 开始任务

以当前 Git 工作区根目录为工作目录（普通克隆或独立 worktree 均可），依次阅读本文件、`PROJECT_CONTEXT.md`、`DECISION_LOG.md`、`PROJECT_PROGRESS.md`、`HANDOFF.md`，再读当前任务相关需求、设计、Issue/PR 与验收条件。检查实际分支、HEAD、远端及未提交修改，确认基线、M 阶段、P 优先级、允许范围、前置条件和停止条件；源文与实现冲突时先记录，不自行改需求。阅读启动模板不等于获准启动任务。

## 冻结范围

- D100：V1.0 冻结、受控变更、M0–M6 交付；非关键技术细节可按规范细化，核心变化先影响分析并取得用户批准。
- D059、D098：首版只完成 P0/P1；P2 保留后续。P0 身份权限、匿名、必要审核、隐私数据安全、基础部署上线验收贯穿阶段。
- P1 为微信登录、学生与校友认证、七类发帖与搜索、评论、基础私信、点赞收藏关注、消息中心、用户主页、失物招领、基础活动报名、必要后台。
- P2 包括增强聊天、完整组织管理、高级主页个性化、建议投票、复杂运营自动化和增强分析。不得混入首版完成率。
- 不经手交易资金；不设邀请奖励、紧急专区、帖子草稿／重新上架／重新发布／编辑历史、专属吉祥物（D013、D020–D021、D027–D028、D040、D096）。

## 架构与工程

D062、D068：微信原生小程序、FastAPI、Vue 3；PostgreSQL、Redis、对象存储按阶段接入；模块化 Monorepo。遵守模块边界、统一契约和服务端权限。D069 使用功能分支、PR、合并前测试、代码审核、版本标签和更新日志；正式发布另行批准。D070–D071、D092 关联需求、Issue、PR、代码、测试、文档和版本，同步更新进度及相关说明。

> **当前客户端基线说明：** 上段 D062、D068 中的微信原生小程序技术记录属于历史基线，原始冻结选择与来源保留；当前受控客户端方向以 [CR-APP-001](docs/reviews/CR-APP-001/README.md) 和 [APP-DEC-07](docs/reviews/CR-APP-001/HARMONYOS_DECISION.md) 为准：**Flutter + Dart 首期支持 Android 与 iOS；HarmonyOS 为后续适配目标，当前不开发**。FastAPI、Vue 3、PostgreSQL、Redis、对象存储及既定产品需求不变；本说明不增加业务实现范围。

## Codex 权限

D072 允许当前授权范围内编码、测试、文档、功能分支、开发任务及隔离开发／测试环境操作。下列操作必须用户明确批准：正式部署、真实学生数据删除、破坏性迁移、敏感权限变更、生产云资源删除。核心需求、隐私安全和优先级调整遵守 D092、D100。不得自批 PR 的人工审核、任务人工验收或上线。

D075–D076 临时阻断、限流、停止放量和兼容应用回退仅按预先批准规则执行；数据库恢复另有兼容方案。费用告警不自动生产停服，生产资源缩减或删除须批准（D091）。既定集成不等于本次所有账户、服务和外部操作均已授权。

## 匿名、隐私与安全

D011、D017、D043 全分类匿名且匿名私信与真实身份隔离。检查接口、主页、通知、分享、作者标识、文件链接、日志和导出，避免间接关联真实作者。学生认证资料、私信正文和匿名真实身份始终保护。

D073、D081–D086：实际秘密不入代码、日志、文档或聊天；三环境独立凭据与数据，生产 Secrets Manager，最小权限和轮换。上传校验真实格式、隔离审核、恶意扫描、清理 GPS/EXIF，公开图片／私信图片／认证材料分权。后台敏感访问限授权任务，记录人员时间理由类型；普通管理员不得任意查匿名身份。超级管理员与身份审核员 MFA，敏感操作再次验证；冻结注销撤销会话。

## 验证与完成

D067 六层测试：单元、接口、数据库、前端组件、端到端、回归。重点匿名身份、认证权限、聊天可靠性；未来组织模块需权限隔离。弱网重试须幂等，不误报成功，不新增草稿或复杂离线队列（D088）。D080 迁移须版本管理、备份、隔离预演、兼容验证和恢复方案。

交付列明基线、环境、构建、数据、预期、实际及证据；未执行、模拟、失败、待人工验收分别说明。更新文档、CHANGELOG 和 PROJECT_PROGRESS；不虚构测试或审批。D093 阻断问题未解决不得正式发布；只有用户最终批准方可部署。

## 阶段与上线

D099 原阶段：M0 工程准备，M1 账号认证，M2 信息广场，M3 社交消息，M4 场景管理，M5 集成测试上线准备，M6 校园试运行。每阶段可运行闭环、自动化证据和人工验收齐备后推进。

D094–D095 上线前核验主体、类目、备案、平台审核与隐私内容治理；独立运营，不暗示学校授权。D060、D096–D097 内部测试后约 50–100 自愿用户，再逐步开放；不得制造假用户内容。当前没有上线资格满足证据。


## 学校配置

本轮用户确认正式产品描述暂写“本校”，校名待配置。不得把原来源中的具体学校名称写死或自动当作校方授权；单校服务范围不变。

## 三端共享知识规则（2026-10-15整合）

- ChatGPT、Codex、GitHub共用上述读取顺序。已合并Git历史、代码、Issue/PR和真实测试是工程事实；待合并分支的改动单独标明。用户明确指定的本地来源及其授权范围必须保留，不用旧知识快照或远端旧文件覆盖；产品决定仍以V1.0、原始来源及明确批准的受控变更为准。
- 严格区分“已定稿文档 / 已实现 / 已测试 / 已人工验收 / 已上线”；ChatGPT附件与聊天不会自动和GitHub实时同步。静态知识包只提供恢复上下文，必须核对生成基准、源文件哈希与当前分支。
- 保留已确认的V1.0奶油白、浅杏、柔和橙蓝绿、深棕手绘描边、黄色卫衣白兔局部插画及首页交互方向，详见 `docs/design/UI_DESIGN_SYSTEM.md` 与 `DECISION_LOG.md`。完整视觉规范仍是初稿、待最终确认；V2图稿不自动批准新功能；D040不设计专属吉祥物的约束不变。本次不重新设计或批准UI。
- 工程工作使用独立功能分支和PR，不直接修改main、不强推、不代替人工审核或合并。有其他任务未提交内容时先保留和备份，必要时使用独立worktree，禁止混入当前任务。
- 仅运行当前变更适用的真实检查；编码任务按D067覆盖相应测试层级，文档任务检查链接、知识一致性、来源/历史证据与敏感信息。报告命令、版本、环境、实际结果、失败/未运行项；结构检查和模拟结果不能冒充业务测试。
- 完成获准工作后同步 `PROJECT_PROGRESS.md`、`HANDOFF.md`、`CHANGELOG.md`；仅有明确新决策时更新决策日志。按 `SYNC_POLICY.md` 用现有脚本生成并检查知识包，生成脚本仅写本地派生文件、不自动提交Git或上传ChatGPT附件；经当前任务授权的快照更新通过独立PR明确提交，保留原Git版本。
- 提交前检查diff、意外删除、真实秘密/私密数据、权限影响及任务范围。人工阶段验收、PR审核和正式发布批准分别记录，不由Codex自批。PR #3已合并；用户随后明确验收M0-00审查材料并单独授权M0-01，依据为 [PR #3批准记录](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。旧审查文件中的待验收是历史状态，不能覆盖后来明确批准。M0-01自身仍须人工验收，M0整体及M0-02以后未获启动或验收批准。
- 原始34份资料与 `docs/reviews/M0-00/` 历史记录保留；活动管理文档相对来源的实际变化登记在 `docs/sync/PR3_MANAGEMENT_INTEGRATION.md` 及其比较清单，不改历史哈希来迎合当前内容。


---

## 来源：docs/requirements/DECISION_MATRIX.md

# 校园信息广场 需求决策矩阵 V1.0

100 项选择由原分享对话恢复。来源：https://chatgpt.com/share/6acf8c58-034c-83e8-a700-dac922ebcdce。S 编号对应完整提取消息序号；每项列出提问、用户回答和随后确认。所选方案来自选项与实际用户回答，不使用助手推荐代替选择。

优先级以 D059、D098 为总规则。下列首版边界是据冻结决定形成的执行映射；评价、评论等未逐项明确到子功能的首版颗粒度在 M0 任务拆分时核对，不能把完整增强能力自动纳入首版，也不能取消 P0 保护。P0实施表示保障交付的工程条件，不额外引入用户功能。

D001 是自然语言语义对应 A；D029 用户误写第28题但明确UI C，助手按29 C并保留28 A，歧义证据保留；D097 未写题号，按前后文对应；D100 多次重发选择C。矩阵不代表实现、测试、审批或上线已完成。

| ID | 设计问题 | 用户选择 | 所选方案摘要 | 来源（问／答／确认） | 优先级 | 首版落实边界 | 归属文档 | M阶段 | 验收证据类型 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D001 | 你希望这个平台最核心的定位是什么？ | A | A. 校园信息广场：任何校园需求都可以发布，其他人联系响应 | S003／S005／S006 | P1 | 校园信息撮合主定位，非专门悬赏平台 | PRD | M0/M2 | 基线与业务闭环验收 |
| D002 | 学生如何回应别人的帖子？ | C | C. 两者都有，可以评论，也可以私信 | S006／S007／S009 | P1 | 评论与基础私信均进入首版 | PRD/架构/数据库 | M3 | 评论私信E2E |
| D003 | 你希望平台面向哪些学校？ | A | A. 只服务我们学校 先专注苏州大学应用技术学院，不考虑其他学校。 | S009／S010／S012 | P1 | 单校服务范围，不自动扩多校 | PRD/架构/数据库 | M0/M1 | 学校范围与认证测试 |
| D004 | 如何限制用户身份？ | B | B. 微信登录 + 本校学生认证 可以浏览信息，但发布帖子、评论和私信需要完成学生身份认证。 | S012／S013／S015 | P0/P1 | 浏览可开放，写入需学生或已授权校友认证 | PRD/架构/数据库 | M1 | 未认证权限拒绝与正向E2E |
| D005 | 信息广场应该如何分类？ | A | A. 固定分类 使用上面的六个分类，每条帖子必须选择一个。 | S015／S016／S018 | P1 | 固定分类；D022追加校园生活后共七类 | PRD/数据库 | M2 | 分类与表单接口测试 |
| D006 | 学生发布信息时，可以填写哪些内容？ | C | C. 根据分类显示不同发布表单（推荐） 闲置交易填写价格、成色；跑腿填写报酬、截止时间；拼车填写目的地、出发时间等。 | S018／S019／S021 | P1 | 分类差异化发布表单 | PRD/数据库 | M2 | 字段校验与分类E2E |
| D007 | 如何管理帖子的状态？ | C | C. 完成状态 + 自动过期（推荐） 可以手动标记完成；有截止时间的帖子到期自动关闭，已结束的帖子默认不出现在活跃信息流。 | S021／S022／S024 | P1 | 完成、过期与活跃流排除 | PRD/数据库 | M2 | 状态及定时任务测试 |
| D008 | 首页应该如何设计？ | C | C. 综合信息流 + 分类切换（推荐） 顶部可以切换全部、跑腿、闲置等分类，下方显示按时间排列的帖子，支持搜索和筛选。 | S024／S025／S027 | P1 | 时间信息流与分类切换 | PRD/架构 | M2 | 浏览搜索E2E |
| D009 | 用户收到回复时，应该如何通知？ | C | C. 站内消息 + 微信订阅提醒（推荐） 所有通知保存在站内消息中心，重要回复在用户授权和平台支持的条件下通过微信提醒。 | S027／S028／S030 | P0/P1 | 站内中心；微信提醒须授权且平台支持 | PRD/架构/数据库 | M3 | 授权、通知和真实平台联调 |
| D010 | 如何认证本校学生身份？ | D | D. 分阶段认证（推荐） 初期通过最少必要的证明材料人工审核；未来如果能对接学校邮箱或官方认证系统，再升级为自动认证。 | S030／S031／S033 | P0/P1 | 首版最小材料人工认证；未来官方对接再评估 | PRD/架构/数据库 | M1 | 材料权限及审核E2E |
| D011 | 是否允许匿名发布信息？ | B | B. 所有分类均可匿名发布 发帖时可以选择匿名，其他用户无法直接看到发布者身份。 | S033／S034／S036 | P0/P1 | 全分类匿名；必要真实账号关联限权 | PRD/架构/数据库/工程 | M1–M3 | 公开输出与匿名越权测试 |
| D012 | 平台应该采用怎样的内容审核机制？ | C | C. 自动检测 + 人工复核（推荐） 文字和图片先经过安全检测。正常内容快速发布，疑似违规内容进入人工审核，同时支持用户举报。 | S036／S037／S039 | P0 | 必要自动检测、人工复核与举报 | PRD/架构/数据库 | M2/M4 | 审核状态、拒绝及复核测试 |
| D013 | 平台是否需要支持在线交易和支付？ | B | B. 信息交流 + 简单交易管理（推荐） 支持“我有意向”“我可以帮忙”等响应操作，发布者可以确认响应者并标记完成。资金由双方自行结算，平台不经手。 | S039／S040／S042 | P0/P1 | 信息交流和响应确认；资金双方结算 | PRD/数据库 | M2/M4 | 响应状态和支付边界核对 |
| D014 | 是否需要用户评价和信用体系？ | C | C. 用户评价 + 信用档案（推荐） 展示历史完成次数、好评率和评价记录，帮助学生判断是否值得信任。 | S042／S043／S045 | P1/P2 | 评价信用决定保留；首版细粒度清单M0核对，增强档案后续 | PRD/数据库 | M0/M4/后续 | 需求排期确认及评价权限测试 |
| D015 | 是否需要收藏、点赞和分享功能？ | D | D. 完整社交互动 点赞、收藏、分享之外，还可以关注其他学生，查看他们公开发布的动态。 | S045／S046／S048 | P1 | 点赞收藏分享关注 | PRD/架构/数据库 | M3 | 幂等、可见性和社交E2E |
| D016 | 个人主页应该如何设计？ | D | D. 高度个性化主页 除了隐私设置，还支持自定义背景、主页装饰、个人标签等功能。 | S048／S049／S051 | P1/P2 | 基础主页隐私首版；高级个性化后续 | PRD/数据库 | M3/后续 | 主页隐私测试及P2追踪 |
| D017 | 站内私信应该如何管理？ | D | D. 完整私信系统 + 隐私控制（推荐） 支持陌生人消息请求、聊天、图片、拉黑、举报，还可以设置谁能给自己发私信。 | S051／S052／S054 | P0/P1/P2 | 首版基础私信与隐私控制；增强交互后续 | PRD/架构/数据库 | M3/后续 | 请求、拉黑举报、匿名会话测试 |
| D018 | 如何处理校园地点信息？ | C | C. 常用地点 + 自定义地点（推荐） 优先选择校内常用区域，也可以手动填写具体位置，并支持按地点筛选帖子。 | S054／S055／S057 | P1 | 常用与自定义校园地点及筛选 | PRD/数据库 | M2 | 地点字段与搜索测试 |
| D019 | 管理员后台应该具备哪些功能？ | C | C. 完整运营后台 + 多管理员权限（推荐） 包含 B 的全部功能，还能设置超级管理员、审核员、运营人员等角色，不同人员拥有不同操作权限。 | S057／S058／S060 | P0/P1/P2 | 必要后台及最小权限首版；高级运营后续 | PRD/架构/数据库 | M1/M4/后续 | 角色、对象和敏感访问测试 |
| D020 | 如何让更多本校学生使用小程序？ | B | B. 分享传播 生成帖子分享卡片、小程序码、分享海报，方便学生通过群聊推广。 | S060／S061／S063 | P1 | 分享卡片小程序码海报传播；不引入奖励 | PRD | M2/M6 | 分享匿名检查与人工验收 |
| D021 | 这个校园信息广场未来要不要赚钱？ | A | A. 完全免费，不考虑盈利 把它当作校园公益项目或个人作品，专注解决学生需求。 | S063／S064／S066 | P1 | 免费公益定位，无盈利功能扩张 | PRD | M0/M6 | 基线与商业边界核对 |
| D022 | 是否允许发布普通校园生活动态？ | B | B. 增加“校园生活”分类（推荐） 在原有六类基础上增加第七类，支持日常分享、校园见闻、活动信息等。 | S066／S067／S069 | P1 | 追加校园生活，形成七大分类 | PRD/数据库 | M2 | 分类清单与发帖测试 |
| D023 | 帖子应该支持哪些媒体内容？ | D | D. 分阶段增加媒体功能 第一版只支持文字和图片，等平台稳定且运营成本可控后再增加视频、音频等功能。 | S069／S070／S072 | P1/P2 | 首版文字图片；视频音频后续 | PRD/架构/数据库 | M2/后续 | 媒体上传测试及P2追踪 |
| D024 | 评论区应该具备哪些功能？ | C | C. 完整互动评论区（推荐） 支持楼中楼回复、点赞、@用户、图片评论、作者标识、评论排序、删除和举报。 | S072／S073／S075 | P1/P2 | 核心评论首版；丰富交互细粒度排期M0确认 | PRD/数据库 | M0/M3/后续 | 评论权限、排序、举报测试 |
| D025 | 搜索与筛选功能应该做到什么程度？ | B | B. 高级搜索与筛选（推荐） 支持关键词、分类、价格范围、发布时间、校园地点、帖子状态等条件组合筛选，并支持最新优先等排序方式。 | S075／S076／S078 | P1 | 关键词及分类价格时间地点状态组合筛选 | PRD/数据库 | M2 | 组合查询和索引验证 |
| D026 | 如何防止学生刷屏和重复发布？ | C | C. 智能防刷屏机制（推荐） 限制短时间连续发布，自动识别重复内容，对异常高频账号加强限制，正常学生不受严格的每日数量约束。 | S078／S079／S081 | P0/P1 | 防短时刷屏、重复和高频异常 | PRD/架构 | M2 | 限流去重及正常使用回归 |
| D027 | 如何处理紧急求助信息？ | A | A. 不区分紧急程度 所有信息按正常时间顺序展示，避免增加系统复杂度。 | S081／S082／S084 | P1 | 不做紧急标识专区，保留截止过期 | PRD | M2 | 排序和排除项核对 |
| D028 | 帖子发布后可以怎样修改和管理？ | A | A. 基础帖子编辑 已发布的帖子可以修改文字、价格、图片等内容，也可以删除。 | S084／S085／S087 | P1 | 仅基础编辑删除；不做草稿和重新发布等 | PRD/数据库 | M2 | 编辑删除及审核回归 |
| D029 | 你希望小程序采用什么 UI 设计风格？ | C | C. 活泼社交风 | S087／S088／S090 | P1 | 活泼可爱UI；题号误写依原对话记录 | PRD | M0–M4 | 视觉验收与编号证据 |
| D030 | 小程序底部导航栏如何设计？ | C | C. 五栏社交导航（推荐） 广场｜关注｜发布｜消息｜我的。把可爱的发布按钮放在最中间。 | S090／S091／S093 | P1 | 广场关注发布消息我的五栏导航 | PRD | M2–M3 | 导航E2E与视觉验收 |
| D031 | 首页帖子采用什么布局？ | C | C. 混合布局（推荐） 首页综合信息流采用单列；校园生活、闲置交易等图片较多的分类可以采用双列布局。 | S093／S094／S096 | P1 | 综合单列，图片分类可双列 | PRD | M2 | 布局设备与性能验收 |
| D032 | 帖子卡片应该展示多少信息？ | C | C. 按分类智能展示（推荐） 跑腿突出报酬和地点；闲置交易突出图片和价格；拼车突出出发时间和目的地；校园生活突出图片和社交互动。 | S096／S097／S099 | P1 | 分类卡片突出关键信息 | PRD | M2 | 卡片字段与匿名检查 |
| D033 | 首页顶部应该如何设计？ | B | B. 搜索 + 分类 + 校园公告（推荐） 在 A 的基础上，增加可折叠的校园公告栏，方便管理员发布重要通知。 | S099／S100／S102 | P1 | 搜索分类与可折叠公告 | PRD | M2/M4 | 公告权限与页面验收 |
| D034 | 消息中心应该如何布局？ | C | C. 社交型消息中心（推荐） 顶部展示评论回复、点赞关注、系统通知、消息请求等快捷入口，下方直接展示私信聊天列表，类似主流社交 App。 | S102／S103／S105 | P1 | 社交型消息入口与私信列表 | PRD/数据库 | M3 | 未读通知与会话E2E |
| D035 | 「我的」页面应该如何布局？ | C | C. 社交资料 + 功能管理分区（推荐） 顶部为可爱的个人资料卡片，中间为我的发布、收藏、互助、评价快捷入口，底部为认证、隐私及设置。 | S105／S106／S108 | P1/P2 | 基础资料及管理区首版；增强装饰后续 | PRD | M3/后续 | 页面入口与隐私验收 |
| D036 | 「关注」页面应该如何设计？ | B | B. 关注动态 + 关注列表 顶部可以切换“最新动态”和“关注的人”，方便查看帖子与管理关注关系。 | S108／S109／S111 | P1 | 关注动态与关注列表 | PRD/数据库 | M3 | 可见性与关注增删测试 |
| D037 | 你希望「发布帖子」页面采用什么交互方式？ | C | C. 底部弹出可爱分类面板（推荐） 点击中间的「+」按钮，弹出带有彩色图标的七大分类面板，选择后进入发布编辑器。 | S111／S112／S114 | P1 | 发布按钮弹七类面板，进入编辑器 | PRD | M2 | 七类发布E2E |
| D038 | 帖子详情页应该如何设计？ | C | C. 分类自适应详情页（推荐） 闲置交易突出价格和联系卖家；跑腿突出报酬和响应按钮；拼车突出时间与地点；校园生活突出图片和评论互动。 | S114／S115／S117 | P1 | 详情按分类自适应 | PRD | M2 | 分类详情和响应E2E |
| D039 | 新用户第一次进入小程序时，应该如何引导？ | C | C. 欢迎页 + 渐进式功能引导（推荐） 首次进入显示可爱的欢迎介绍；浏览时不受打扰，首次使用发布、评论等功能时再进行简短引导和认证提示。 | S117／S118／S120 | P1 | 欢迎及渐进引导，不干扰浏览 | PRD | M1–M3 | 首次与再次进入测试 |
| D040 | 要不要设计专属校园吉祥物？ | A | A. 不需要专属吉祥物 保持可爱 UI 风格，通过图标、配色和插画体现特色。 | S120／S121／S123 | P1约束 | 不做专属吉祥物，保留可爱风 | PRD | M0–M4 | 排除项和视觉核对 |
| D041 | 小程序是否需要支持深色模式？ | C | C. 跟随系统 + 手动切换（推荐） 默认跟随手机深浅色设置，也允许用户选择始终浅色或始终深色。 | S123／S124／S126 | P1 | 跟随系统且允许手动深浅色 | PRD | M2–M4 | 主题切换兼容测试 |
| D042 | 小程序的动画和交互效果应该做到什么程度？ | C | C. 精致可爱动效 + 性能优化（推荐） 增加爱心弹跳、柔和转场、发布成功反馈、加载骨架屏等，同时支持减少动态效果，避免影响性能。 | S126／S127／S129 | P1 | 轻动效性能与减少动态效果 | PRD/工程 | M2–M4 | 性能与减少动效测试 |
| D043 | 个人资料默认对谁可见？ | C | C. 分级隐私保护（推荐） 默认展示昵称、头像、简介及公开动态；关注列表、点赞记录等默认隐藏，用户可以逐项设置公开范围。 | S129／S130／S132 | P0/P1 | 分级可见性及敏感资料始终保护 | PRD/架构/数据库 | M1/M3 | 默认可见性和敏感输出测试 |
| D044 | 用户注销账号后，历史帖子应该如何处理？ | C | C. 注销前让用户自主选择（推荐） 用户可选择删除自己的公开内容，或在明确同意后保留去身份化内容；注销时清除不再需要的个人信息。 | S132／S133／S135 | P0/P1 | 注销选择删除或同意去身份化；清理必要信息 | PRD/数据库 | M1/M5 | 注销、删除、恢复隐私验证 |
| D045 | 聊天记录应该如何保存和管理？ | D | D. 增强型聊天系统 在 C 的基础上支持消息已读状态、引用回复、置顶聊天、免打扰和自动消失消息。 | S135／S136／S138 | P1/P2 | 基础消息保存安全首版；增强聊天后续 | PRD/架构/数据库 | M3/后续 | 消息可靠性及P2追踪 |
| D046 | 如何处理违规用户？ | C | C. 分级处罚 + 违规记录 + 申诉机制（推荐） 包含 B 的全部功能，并向用户说明处罚原因、期限和申诉方式，后台保留必要的处理记录。 | S138／S139／S141 | P0/P1 | 分级处罚、记录及申诉 | PRD/数据库 | M4 | 处罚可见性、期限和申诉E2E |
| D047 | 如何保障校园交易和互助安全？ | C | C. 完整交易安全保护（推荐） 包含 B 的功能，并增加可疑链接和诈骗话术识别、异常交易提醒、风险确认提示，以及管理员风险处理机制。 | S141／S142／S144 | P0/P1 | 必要风险提示与可疑内容处理 | PRD/架构 | M2/M4 | 风险识别与人工处理验收 |
| D048 | 学生毕业后，账号应该如何处理？ | D | D. 在校生与校友共同使用 允许毕业生继续使用大部分功能，个人主页显示校友身份，还可以发布经验分享和校园生活回忆。 | S144／S145／S147 | P1 | 在校生及校友可共同使用 | PRD/数据库 | M1/M4 | 身份转换与场景权限测试 |
| D049 | 是否需要专门的失物招领功能？ | C | C. 独立失物招领专区（推荐） 设置专门入口，分开展示寻物和招领信息，支持物品分类、地点、时间筛选，以及找回状态管理。 | S147／S148／S150 | P1 | 独立寻物招领入口和找回状态 | PRD/数据库 | M4 | 筛选、找回状态E2E |
| D050 | 是否需要校园活动组织功能？ | B | B. 活动发布 + 在线报名（推荐） 发布者填写活动时间、地点、人数上限。其他学生一键报名，发布者可以管理报名名单。 | S150／S151／S153 | P1 | 基础活动发布报名、限额名单 | PRD/数据库 | M4 | 并发名额及名单权限测试 |
| D051 | 活动报名是否需要组织者审核？ | C | C. 组织者自由选择（推荐） 发布活动时可以选择「直接报名」或「审核报名」，适应不同类型活动。 | S153／S154／S156 | P0/P1 | 组织者选直接或审核；待审核不占正式名额 | PRD/数据库 | M4 | 审批、并发和状态事务测试 |
| D052 | 毕业校友可以参与哪些校园功能？ | C | C. 校友保留大部分功能 + 场景限制（推荐） 校友可以发布内容、交易闲置、参与活动和社交。涉及校内即时跑腿等需求时，需要确认能够实际履行，不因校友身份一律禁止。 | S156／S157／S159 | P1 | 校友大部分功能保留，即时场景需实际履行 | PRD | M1/M4 | 校友场景权限及提示验收 |
| D053 | 学生毕业后，如何转换为校友身份？ | C | C. 学生申请 + 管理员审核（推荐） 学生可以主动申请切换为校友，提交最少必要的证明；管理员审核后更新身份，原有帖子、粉丝和评价全部保留。 | S159／S160／S162 | P1 | 学生申请转校友，人工审核且保留既有数据 | PRD/数据库 | M1 | 转换审批及数据回归 |
| D054 | 已经毕业的校友，第一次使用平台时如何认证？ | C | C. 新校友可以申请人工认证（推荐） 微信登录后提交本校毕业证明或其他可靠材料，管理员核实后开通校友权限。 | S162／S163／S165 | P1 | 新校友微信登录后人工材料认证 | PRD/数据库 | M1 | 认证流程及材料权限测试 |
| D055 | 是否允许校园社团、学生组织拥有专属主页？ | C | C. 独立组织主页 + 组织认证（推荐） 允许经审核的本校学生社团、学生组织创建主页，设置头像、简介、负责人，并发布动态、组织活动。 | S165／S166／S168 | P2 | 完整组织主页与组织认证后续 | PRD/架构/数据库 | 后续 | P2追踪及组织认证测试 |
| D056 | 校园组织主页应该由谁管理？ | B | B. 负责人 + 多名管理员（推荐） 组织负责人可以邀请经过认证的学生成为管理员，共同发布信息、回复评论和管理活动。 | S168／S169／S171 | P2 | 组织负责人及多管理员后续，权限仍最小化 | PRD/数据库 | 后续 | 组织成员权限隔离测试 |
| D057 | 社团换届时，如何移交组织主页？ | C | C. 负责人转让 + 安全审核（推荐） 现任负责人发起交接，新负责人确认接收，平台进行必要的身份和组织授权核验后完成转让。 | S171／S172／S174 | P2 | 组织移交与安全审核后续 | PRD/数据库 | 后续 | 双方确认与平台核验测试 |
| D058 | 如何收集学生对小程序的意见和建议？ | C | C. 反馈中心 + 功能建议投票（推荐） 包含 B 的全部功能，并增加公开的功能建议广场，学生可以给喜欢的建议投票，帮助确定开发优先级。 | S174／S175／S177 | P1/P2 | 试运行基础反馈；功能建议广场投票后续 | PRD/数据库 | M6/后续 | 反馈记录和P2追踪 |
| D059 | 第一版小程序准备开发到什么程度？ | B | B. 完整核心版（推荐） 第一版实现主要信息与社交功能，包括点赞、关注、消息中心、帖子管理、失物招领、基础活动报名和管理后台。高级聊天、组织管理等功能后续上线。 | S177／S178／S180 | P0/P1/P2 | 完整核心版分期，覆盖范围见D098 | PRD/方案 | M0–M6 | 首版需求覆盖和P2边界核对 |
| D060 | 第一版小程序采用什么上线策略？ | C | C. 分阶段校园测试（推荐） 先由自己和少量同学进行内部测试，再邀请约 50～100 名学生试用，最后逐步向全校开放。 | S180／S181／S183 | P0/P1 | 内部→约50–100试用→逐步开放，均有门禁 | PRD/方案 | M5/M6 | 批准、真实试用与运行记录 |
| D061 | 你愿意为小程序承担多少运营费用？ | D | D. 根据实际需求决定 先分析技术方案和预计费用，只要成本合理、体验好，可以接受更高预算。 | S183／S184／S186 | P0实施 | 无固定预算上限；按需成本评估 | 架构/工程 | M0/M5/M6 | 预算和资源评估记录 |
| D062 | 小程序采用哪种技术架构？ | B | B. 独立前后端，优先自主可控 | S186／S187／S189 | P0/P1 | 原生小程序FastAPI Vue3 Pg Redis对象存储按阶段接入 | 架构/数据库 | M0–M4 | 构建、接口集成与人工评审 |
| D063 | 站内聊天采用什么实时通信方案？ | D | D. WebSocket + 消息可靠性保障（推荐） 以 WebSocket 实时聊天为主，同时实现消息持久化、断线重连、离线消息同步、失败重试与去重。 | S189／S190／S192 | P0/P1 | 基础聊天WebSocket且持久化重连离线去重 | 架构/数据库 | M3 | 断线、离线、重试一致性测试 |
| D064 | 如何划分开发、测试和正式运行环境？ | C | C. 开发 + 测试 + 正式三环境（推荐） 三个环境分别隔离。新功能先开发，再在测试环境验收，通过后发布到正式环境。 | S192／S193／S195 | P0 | 开发测试正式三环境数据配置凭据隔离 | 架构/工程 | M0/M5 | 环境隔离与配置检查 |
| D065 | 如何备份和保护学生数据？ | C | C. 自动备份 + 异地备份 + 恢复验证（推荐） 定期自动备份数据库和重要图片，备份副本与生产环境隔离，定期测试能否成功恢复，并监控备份失败情况。 | S195／S196／S198 | P0 | 自动异地备份恢复；具体周期目标实施确定 | 架构/数据库/工程 | M5 | 备份、失败告警、恢复演练 |
| D066 | 系统出现故障时，如何及时发现和处理？ | C | C. 完整监控 + 自动故障告警（推荐） 包含 B 的功能，增加接口响应时间、聊天服务状态、错误统计和自动告警，并通过管理后台查看运行情况。 | S198／S199／S201 | P0 | 监控告警；不记录私信正文认证材料 | 架构/工程 | M5/M6 | 故障告警与日志脱敏检查 |
| D067 | Codex 开发时，应该采用怎样的自动化测试体系？ | C | C. 完整自动化测试体系（推荐） 包括单元测试、接口测试、数据库测试、前端组件测试、端到端流程测试，以及自动回归测试。 | S201／S202／S204 | P0 | 六层自动测试且真实验收不可替代 | 工程/方案 | M0–M5 | 单元接口DB组件E2E回归报告 |
| D068 | Codex 应该如何组织整个项目的代码？ | D | D. 模块化 Monorepo + 严格开发规范 在 C 的基础上，制定强制的开发检查清单、代码审核、版本管理、模块依赖规则和发布流程。 | S204／S205／S207 | P0实施 | 严格模块化Monorepo与进度记录 | 架构/工程 | M0–M5 | 结构、依赖、检查与文档核验 |
| D069 | Git 版本管理和代码发布应该采用什么流程？ | C | C. 规范化 Git 工作流（推荐） 功能分支 + Pull Request 代码审核 + 合并前测试 + 正式版本标签 + 更新日志，确保每次修改都能追踪。 | S207／S208／S210 | P0实施 | 分支PR测试审核标签日志；正式发布需确认 | 工程 | M0–M5 | PR与检查、标签和CHANGELOG |
| D070 | Codex 应该如何拆分开发任务和验收成果？ | D | D. 完整自动化项目管理 在 C 的基础上，结合 GitHub Issues、Projects 等工具自动跟踪任务、关联 PR、统计进度并生成开发报告。 | S210／S211／S213 | P0实施 | Issue/Projects任务追踪、PR及本地进度一致 | 工程/方案 | M0–M6 | 任务关联与验收记录 |
| D071 | Codex 应该建立怎样的项目文档体系？ | D | D. 完整文档 + 自动化维护 在 C 的基础上，让 Codex 根据代码和任务变更自动更新相关文档、生成 API 文档及版本报告，并检查文档与实际代码的一致性。 | S213／S214／S216 | P0实施 | 完整文档维护；重大需求变化仍批准 | 工程 | M0–M6 | 文档API契约一致性检查 |
| D072 | Codex 可以自动执行哪些工程操作？ | C | C. 分级权限 + 高风险操作审批（推荐） Codex 可以自动编码、测试、更新文档、管理开发任务，并在授权范围内操作隔离的开发和测试环境；正式部署、真实数据删除、破坏性数据库迁移、敏感权限变更等必须经你批准。 | S216／S217／S219 | P0 | 日常授权内自主；生产真实数据等高风险须用户批准 | 工程/方案 | M0–M6 | 权限边界与批准证据 |
| D073 | 如何管理数据库密码、API 密钥和服务器凭据？ | C | C. 专业密钥管理方案（推荐） 包含 B 的功能；正式环境使用云服务商的密钥管理能力或专用 Secrets Manager，限制访问权限，支持密钥轮换和泄露应急处理。 | S219／S220／S222 | P0 | 专业密钥、隔离、泄露检测、轮换和最小权限 | 架构/工程 | M0/M5 | 秘密扫描及权限轮换演练 |
| D074 | 如何检查代码漏洞和第三方依赖安全？ | D | D. 自动化安全修复系统 在 C 的基础上，由 Codex 自动创建漏洞修复分支、更新依赖、生成 PR、运行回归测试，审核通过后合并。 | S222／S223／S225 | P0/P2 | 首版扫描修复审核；复杂自动修复运营后续 | 工程 | M5/后续 | 漏洞结果、修复PR和人工审核 |
| D075 | 如果平台发生安全事件，应该如何应急处理？ | D | D. 自动化安全应急系统 在 C 的基础上，针对明确的高风险事件自动执行预先批准的临时防护措施，并由 Codex 辅助分析日志、定位漏洞和提出修复建议，重大操作仍需人工确认。 | S225／S226／S228 | P0/P2 | 首版应急和预授权边界；复杂自动化后续 | 架构/工程 | M5/M6/后续 | 应急演练与预批准规则 |
| D076 | 新版本应该如何发布和回滚？ | D | D. 灰度发布 + 功能开关 + 自动化回滚（推荐） 包含 C 的能力，并支持远程关闭异常功能、监控灰度指标，以及在预先授权的范围内自动停止放量或回退兼容的应用版本。 | S228／S229／S231 | P0/P2 | 首版发布兼容回退及批准；高级自动放量后续 | 架构/工程 | M5/M6/后续 | 灰度开关回退和批准记录 |
| D077 | 如何保证校园信息广场在用户增多后仍能流畅运行？ | C | C. 完整性能测试与容量规划（推荐） 在 B 的基础上，制定关键接口性能指标，测试高并发场景，识别瓶颈，并规划数据库、缓存、对象存储和服务器的扩容方式。 | S231／S232／S234 | P0 | 核心性能容量报告，阈值实施确定，无强制弹性扩缩 | 架构/工程 | M5 | 负载数据、瓶颈和容量报告 |
| D078 | 校园信息广场应该如何部署到云服务器？ | C | C. 分阶段云原生部署（推荐） 采用 Docker 容器化、独立的数据库与数据存储、对象存储及 HTTPS；根据规模选择云托管服务，并使用版本化部署配置管理基础设施，逐步扩容。 | S234／S235／S237 | P0 | Docker独立存储HTTPS版本配置按需扩容，不要求K8s | 架构/工程 | M0/M5 | 隔离部署演练与配置核查 |
| D079 | 平台的后台异步任务应该如何处理？ | C | C. 完整异步任务与定时调度体系（推荐） 在 B 的基础上增加定时任务、失败重试、任务去重、超时控制、失败任务追踪和后台监控。 | S237／S238／S240 | P0/P1 | 必要队列定时任务重试去重超时监控 | 架构/数据库 | M2–M5 | 任务幂等超时失败和恢复测试 |
| D080 | 数据库升级应该采用什么安全策略？ | C | C. 完整数据库安全迁移体系（推荐） 在 B 的基础上，增加迁移前备份、测试环境演练、数据兼容性检查、迁移验证、回退或恢复预案及生产高风险操作人工审批。 | S240／S241／S243 | P0 | Alembic备份预演兼容恢复，破坏性生产迁移须批准 | 数据库/工程 | M0/M5 | 迁移及恢复报告、批准记录 |
| D081 | 如何安全地处理学生上传的图片和文件？ | C | C. 完整文件安全管理体系（推荐） 包含 B 的功能，增加文件内容真实性校验、恶意文件扫描、隐私元数据清理、上传隔离区、内容审核、访问权限控制和定期文件清理。 | S243／S244／S246 | P0 | 真实格式恶意检测隔离审核EXIF与分权存储 | 架构/数据库/工程 | M1–M5 | 恶意上传元数据访问测试 |
| D082 | 平台应该如何管理学生个人数据的保存期限与删除？ | C | C. 完整数据生命周期与隐私管理（推荐） 在 B 的基础上，实施数据最小化、分类分级、访问权限控制、用户数据查阅与更正申请、注销处理、删除记录和备份清理规则，并定期检查隐私合规性。 | S246／S247／S249 | P0 | 数据最小化生命周期权利注销及备份删除规则 | 数据库/工程 | M1/M5 | 留存策略和删除恢复验证 |
| D083 | 学生使用小程序时，如何进行隐私告知与信息授权？ | C | C. 完整透明隐私授权体系（推荐） 在 B 基础上，提供隐私管理中心，支持查看授权状态、撤回可撤回的授权、了解第三方数据处理情况，并保留必要的授权记录。 | S249／S250／S252 | P0/P1 | 透明授权与隐私管理、可撤回授权记录 | PRD/数据库/工程 | M1/M5 | 告知撤回权利请求测试 |
| D084 | 如何防止管理员滥用权限查看学生隐私？ | C | C. 精细权限 + 完整安全审计（推荐） 包含 B，并对敏感资料设置按任务授权、访问理由及审计记录；重要操作要求复核，定期检查管理员权限，防止越权访问。 | S252／S253／S255 | P0 | 最小权限、任务授权、审计、复核与匿名身份保护 | 架构/数据库/工程 | M1/M4 | 越权拒绝、敏感访问审计 |
| D085 | 如何保护管理后台账号，防止管理员账号被盗？ | C | C. 完整管理员账号安全体系（推荐） 在 B 基础上，增加异常登录检测、登录限流、会话过期与撤销、设备及会话管理，以及高风险操作再次验证。 | S255／S256／S258 | P0 | 管理MFA、异常登录会话、敏感操作再验证 | 架构/数据库/工程 | M1/M5 | MFA会话撤销和再验证测试 |
| D086 | 如何保护普通学生的微信登录账号？ | C | C. 完整学生账号安全体系（推荐） 包含 B，并增加异常登录识别、可疑请求限流、账号冻结后的会话失效、设备会话管理、注销后的凭证撤销和安全事件记录。 | S258／S259／S261 | P0 | 微信安全会话、异常防护、冻结注销撤销 | 架构/数据库 | M1/M5 | 会话权限和凭证失效测试 |
| D087 | 如何保证小程序与后端 API 的长期兼容？ | C | C. 完整 API 规范与版本兼容（推荐） 在 B 的基础上，增加 API 版本策略、旧版客户端兼容、接口废弃流程、分页和错误规范、数据结构校验及兼容性测试。 | S261／S262／S264 | P0 | OpenAPI版本、错误分页、旧版兼容与废弃流程 | 架构/工程 | M0–M5 | 契约及版本兼容测试 |
| D088 | 如何处理校园网络不稳定、断网和请求失败？ | C | C. 完整弱网优化与断线恢复（推荐） 在 B 的基础上，增加近期内容缓存、网络恢复后的数据刷新、请求去重、操作状态反馈，以及避免重复发布和重复报名的保护机制。 | S264／S265／S267 | P0/P1 | 非敏感缓存重试恢复幂等；不加草稿复杂离线队列 | 架构/工程 | M2–M5 | 弱网与重复发帖报名测试 |
| D089 | 如何保证小程序在不同手机上都能正常使用？ | C | C. 完整兼容性与体验优化（推荐） 包含 B，并增加低性能手机优化、页面加载性能测试、深浅色主题适配、系统字体缩放支持、必要的无障碍设计和异常降级处理。 | S267／S268／S270 | P0/P1 | 设备基础库低性能主题字体无障碍与降级 | PRD/工程 | M2–M5 | 设备矩阵和性能体验验收 |
| D090 | 如何统计平台运营情况，并利用数据持续优化产品？ | D | D. 数据驱动的自动化产品优化 在 C 基础上，支持受控 A/B 测试、功能效果对比，以及 Codex 根据统计结果生成产品优化建议和 GitHub 开发任务，重要变更仍需人工批准。 | S270／S271／S273 | P2 | 增强分析受控AB及自动优化后续，聚合隐私始终适用 | PRD/架构/工程 | 后续 | 聚合隐私、AB批准和效果报告 |
| D091 | 如何管理平台的云服务器成本？ | D | D. AI 自动化成本优化体系 在 C 基础上，让 Codex 定期分析费用变化、识别异常消耗和资源浪费，自动创建优化任务与配置修改 PR；仅在预先授权的非生产范围内自动调整资源，其他变更经审批执行。 | S273／S274／S276 | P0/P2 | 基础费用可控；AI优化后续，生产资源调整须批准 | 架构/工程 | M5/M6/后续 | 费用及资源批准记录 |
| D092 | 如何保证 Codex 不遗漏、不擅自修改已经确定的需求？ | D | D. 自动化需求一致性管理（推荐） 在 C 的基础上，由 Codex 自动检查需求与代码、测试、文档是否一致，发现遗漏或冲突时生成报告和 GitHub 任务，重大变更必须经过你的批准。 | S276／S277／S279 | P0实施 | 需求双向追踪，自动一致性辅助且重大变化批准 | 工程/方案 | M0–M6 | 需求代码测试文档关联检查 |
| D093 | 校园信息广场每个版本上线前，应该怎样进行最终验收？ | D | D. 自动化质量门禁 + 发布验收报告（推荐） 在 C 的基础上，由 Codex 自动汇总质量检查结果、识别阻断问题、生成版本验收报告。只有达到发布标准并经过你的最终批准，才能部署正式环境。 | S279／S280／S282 | P0 | 质量报告阻断问题门禁和最终用户批准 | 工程/方案 | M5 | 发布验收及用户批准证据 |
| D094 | 正式上线前，如何处理微信平台审核、学校关联和合规要求？ | D | D. 持续自动化合规管理（推荐） 在 C 基础上，让 Codex 根据可核验的平台规则和监管要求协助检查产品、维护合规清单、生成整改任务及报告，重大决定仍由你或相关专业人员审核。 | S282／S283／S285 | P0/P2 | 上线资质合规实核；持续复杂自动化后续 | PRD/工程 | M5/M6/后续 | 主体类目备案审核核验清单 |
| D095 | 校园信息广场应该与学校建立怎样的关系？ | C | C. 独立运营 + 未来争取学校合作（推荐） 初期按照 B 独立开发和运营，不冒用学校官方身份；待产品稳定后，可向学校申请合作、推广支持或品牌授权。 | S285／S286／S288 | P0/P1 | 独立非官方运营；合作授权未来申请 | PRD/工程 | M5/M6 | 品牌声明与真实授权核查 |
| D096 | 校园信息广场刚上线时，如何解决没有内容、没有用户的问题？ | C | C. 分阶段校园社区冷启动（推荐） 在 B 基础上，邀请自愿参与的校园种子用户，鼓励真实发帖和互动，结合七大分类策划校园话题、收集反馈并持续优化，不使用虚假账号或邀请奖励。 | S288／S289／S291 | P1运营 | 真实自愿种子用户，不制造假内容假用户或邀请奖励 | PRD/方案 | M6 | 真实试用与反馈记录 |
| D097 | 平台上线后，应该如何安排日常运营和人工审核？ | C | C. 分阶段运营团队体系（推荐） 初期由你主导，配合自动化审核；用户增长后可引入经过授权和培训的学生志愿管理员，建立审核规范、响应优先级、申诉复核与交接制度。 | S291／S292／S294 | P0/P1 | 初期个人主导审核；后期授权培训志愿管理员 | PRD/工程 | M5/M6 | 运营交接、培训授权和复核 |
| D098 | 如何冻结第一版功能范围？ | C | C. 完整核心版 + P0/P1/P2 优先级冻结（推荐） 保留第 59 项核心范围，将安全与上线必要条件列为 P0，首版核心功能列为 P1，高级功能列为 P2；先完成 P0/P1，后续再迭代 P2。 | S294／S295／S297 | P0/P1/P2 | 首版仅P0/P1；高级功能P2，明确冻结 | PRD/工程/方案 | M0–M6 | 优先级矩阵与版本验收 |
| D099 | Codex 应该如何安排开发里程碑与阶段验收？ | C | C. 分阶段里程碑 + 完整业务闭环验收（推荐） 先建立工程基础，再以可运行的前后端业务闭环逐步完成核心功能。每个里程碑都有明确交付物、测试标准和人工验收，最后进入校园试运行。 | S297／S298／S300 | P0/P1 | M0–M6原里程碑，可运行闭环+自动测试+人工验收 | 方案/工程 | M0–M6 | 阶段交付、真实测试和人工验收 |
| D100 | 如何正式冻结首轮设计，并开始 Codex 开发？ | C | C. 正式设计冻结 + 受控变更 + 分阶段交付（推荐） 将 100 项决定整理为 V1.0 设计基线，确认 P0/P1/P2 和 M0–M6 路线图。Codex 可以按规范完善非关键技术细节，但改变核心需求必须进行影响分析并获得你的批准，之后正式进入开发。 | S300／S301／S302 | P0实施 | V1.0冻结受控变更；核心变化影响分析并用户批准 | 五份文档/仓库规范 | M0–M6 | 基线记录、变更单与批准证据 |


本轮补充确认 2026年10月14日：用户明确选择暂写“本校”，校名待配置。原D003及来源证据中的具体校名只作为历史原文，不代表当前目标配置；单校服务范围保持不变。该明确指示适用于全部文档与未来实现。


---

## 来源：docs/requirements/PRIORITY_SCOPE.md

# 首版范围与子能力分层

权威总规则为D059与D098，不把100项全部作为首版待实现功能。详细追踪见DECISION_MATRIX.md，主阅读见PRD。

P0：身份权限、全分类匿名及匿名私信、必要内容安全审核、隐私数据安全、基础部署与上线验收。P0贯穿阶段，不能因高级模块P2而取消其安全底线。

P1：微信登录、在校生及校友认证、七类发帖浏览高级组合搜索、基础编辑管理、评论、基础私信、点赞收藏分享关注、消息中心、基本主页、失物招领、基础活动直接/审核报名、内容审核举报及必要后台。

P2：增强聊天、完整社团组织管理与交接、高级主页个性化、功能建议投票、复杂自动化运营、增强数据分析与AI优化等非首版必要能力。基础通知和消息可靠性不得因此延后；自动安全报告、需求追踪和人工审批底线属于首版工程保障。

完整评论的图片/@/排序等细粒度交互、评价信用子能力等，原对话未逐项赋予P编号。M0应依据完整核心版与后续边界形成明确子需求及验收清单，保留原决定，未经核对不得把所有丰富交互自动放入首版或全部删除。任何改变核心结果、优先级和安全边界的范围调整遵循CHANGE_CONTROL。

首版无平台资金处理、视频音频、帖子草稿或重新发布/重新上架/编辑历史、紧急专区、专属吉祥物；不额外引入自定义帖子标签或邀请奖励。失物与活动场景不变为第八个一级分类。

当前状态仅为design_confirmed；实现not_started，业务验证not_verified，人工验收not_reviewed，正式上线not_approved。资料排版核验与业务验证分开记录。

## 当前有效补充：M0-02六组范围已批准（2026-10-16登记）

本节是当前用户明确批准的子范围层，覆盖上方“图片/@/排序、评价信用等待M0核对”的历史未定状态，原D选择仍保留。依据为当前用户报告完整SC-01～SC-06方案后的“全部同意”，并在本次指令逐项重述重申；不是M0-02人工验收。未知原批准时间/URL不补造。

P1：真实完成次数、双方有效评价资格、最小评价提交/展示及记录、“我的”评价入口；楼中楼文本、点赞/取消、作者标识、至少一种稳定排序、本人及授权管理员删除、举报/必要审核；私信图片发送接收；分享卡片/小程序码/海报；基础反馈提交存储及后台受理回复。评价匿名、会话/文件授权、安全审核、消息可靠性和敏感反馈不公开保持P0。

P2：增强信用档案展示；@用户、图片评论、未另行批准的高级排序；公开建议广场与投票。八项评论及其他原能力保留，不因P2视为删除，不引入信用分/权重/排行榜。

好评口径：1至5星，4/5星好评；有效好评数÷有效评价总数×100%；无有效评价显示“暂无评价”；每参与者每合格完成记录至多1条有效对方评价；正式判无效的争议/撤销评价排除；资格、统计、展示不能暴露匿名作者。适用互助/交易双方分别确认同一完成事实才获互评资格，普通帖子完成规则不变。

阶段：三分享M2实现主要能力、M3所需社交联动、M6实际平台与传播验证；反馈M4开发提交/存储/后台受理回复，M6真实运营。真实微信资格、可见性、匿名、素材和真机条件没有因批准而通过。

35条中原14候选全部approved（11 P1/3 P2，0pending），21条保留基线来源性质；35条不是整个项目首版分母。D045、未读提醒、反馈截图等残余项不自行删除/重分P。完整[批准矩阵](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md)、[批准来源](../reviews/M0-02/evidence/scope_approval_record.json)及[任务映射](../reviews/M0-02/APPROVED_TASK_MAPPING.md)。业务实现not_started、验证not_run、M0-02人工验收not_reviewed。


---

## 来源：docs/PRD.md

# 校园信息广场 正式PRD

设计基线 V1.0　整理日期 2026年10月14日

适用对象 产品负责人、开发人员、测试人员与运营人员

本产品是仅服务本校在校学生与经认证校友的微信小程序，为校园需求发布、交流响应和主要校园服务提供统一入口。首轮100项设计以第100项选择C正式收尾，冻结为V1.0；首版交付P0上线必要条件及P1完整核心功能，P2留待后续迭代。设计冻结不表示代码、测试、平台审核、学校授权或上线资格已经完成。

## 1 文档基线与使用规则

本套资料依据原分享对话中的实际用户选择、相应问题选项及后续确认整理。D001至D100与原100项设计一一对应，完整选择、来源消息及例外说明见仓库 docs/requirements/DECISION_MATRIX.md 与 SOURCE_EVIDENCE.md。Word提供阅读与可编辑设计说明，Markdown作为代码仓库中的持续维护入口。

第28项为A基础帖子编辑，第29项为C活泼社交风。原第29项回答误写“第28项”，后续明确保留第28项A，并按当前题意记录第29项C；不得因此引入草稿箱或历史版本功能。第97项用户以“我选择C”作答，按当时正在询问的第97题记录；第100项多次重复C是流式中断后的确认，不增加新的设计编号。

已确定的是产品结果、首版边界及治理规则。字段命名、组件实现、接口路径等非关键技术细节允许Codex按工程规范完善并记录；改变核心需求、匿名策略、权限、首版范围或生产数据必须做影响分析并取得产品负责人的明确批准。本文中标注“实施细化”的内容属于已定规则的工程落地，不冒充原问答中的逐字决定。

## 2 产品定位与范围

目标是把QQ群中分散的跑腿、闲置、拼车、代购与组队等真实需求转为可搜索、可管理、可安全联系的帖子。产品定位为校园信息广场，保持免费，不考虑盈利；不是平台支付、担保或资金托管服务。报酬或价格只是信息字段，交易由双方线下约定，不承诺付款、履约或纠纷赔付。（D001、D013、D021、D047）

服务学校统一暂写“本校”，校名待配置，依据本轮用户明确确认；原对话中的具体校名只保留为历史来源，不写入目标学校配置。单校服务范围保持不变。独立运营，未来可争取学校合作；未获实际授权时不得使用“学校官方平台”或暗示学校背书，不伪造校徽、官方认证或合作证明。（D003、D095及本轮校名确认）

### 2 1 首版范围

|优先级|交付范围|完成判据|
|---|---|---|
|P0|身份权限、全分类匿名及匿名私信保护、必要内容安全审核、敏感数据保护、基础部署、测试和发布合规门禁|有实际测试、部署与审核证据，责任人完成相应人工验收；缺项不得开放正式运行|
|P1|微信登录、学生及校友人工认证、七大分类发帖、搜索筛选、评论、基础私信、点赞收藏关注、消息中心、用户主页、失物招领、基础活动报名、必要管理后台|各功能达到完整核心业务闭环，前后端及权限异常场景均有可复验结果|
|P2|高级社交与主页装饰、增强聊天体验、复杂自动化运营、增强分析、AI产品与成本优化，以及其他非首版必要功能|独立后续任务和验收；不得为完成100项设计一次性加入首版|

该划分遵循D059、D098，不能把安全要求整体移至P2。一个设计可以包含P0底线、P1核心和P2增强，例如基础可靠聊天首版交付，D045的已读状态、引用回复、置顶及自动消失消息等增强按后续范围管理。详细子能力分层以范围文件为准。

### 2 2 明确不在首版的内容

首版媒体仅文字及图片，视频、音频等后续再考虑。当前不接入支付，不设平台抽佣或商业推广，不设自定义帖子标签、紧急专区、帖子草稿箱、专属吉祥物；基础编辑不附带重发、重新上架和编辑历史，不因弱网优化增添离线草稿。深浅色、可爱视觉及性能优化按首版基础体验实现，复杂主题装饰属于后续增强。（D005、D021、D023、D027、D028、D040、D041、D088）

## 3 用户与权限

微信登录用户可浏览；通过本校学生或校友认证后按身份、场景与隐私策略参与互动。初期使用人工认证，后续有条件时再评估邮箱或统一身份认证。不得直接对接学校系统或假定已有授权。（D004、D010、D048、D052至D054）

|主体|核心权限|边界|
|---|---|---|
|微信登录未认证用户|浏览允许展示的信息，提交认证申请与查看本人申请状态|发帖、评论、私信等互动由后端拒绝，不能仅隐藏按钮|
|认证在校学生|发布与管理本人帖子，评论互动、私信、报名及反馈|仍受拉黑、隐私、风控、内容状态和活动资格限制|
|认证校友|保留多数功能，通过学生申请转换或首次人工认证进入|依真实校园场景限制，需要现场在校身份的活动不得默认开放|
|组织负责人及管理员|后续按授权管理组织主页，负责人转让须新负责人确认与平台审核|组织角色不能获得平台管理员的全局权限|
|平台运营及审核人员|按角色审核认证、内容、举报和申诉，管理必要配置|敏感资料访问、匿名关联查询及高风险操作使用精细授权与审计|
|产品负责人及发布批准人|批准核心需求变更和高风险生产操作|批准必须绑定具体版本、变更范围与证据，不能由Codex自我批准|

角色权限表为实施细化；最终后台角色名称和具体授权配置由M0形成可验证权限矩阵。普通运营权限不等于认证材料访问或私信调阅权限。超级管理员与身份审核员强制MFA，其他管理员按安全策略配置，并实施异常登录防护、安全会话；学生使用微信安全登录及会话风控。（D019、D072、D084至D086）

## 4 核心用户体验与业务规则

### 4 1 分类与发布

固定七大分类为校园跑腿、闲置交易、拼车出行、代购拼单、搭子组队、其他求助及校园生活。每帖必须选择一个主分类；失物招领为独立场景专区，活动报名为场景能力，不未经变更把它们改成额外主分类。（D005、D022、D049、D050）

发布按钮打开分类选择面板，随后进入分类表单。标题、正文、图片及匿名开关构成通用内容；不同分类显示必要字段，如闲置价格与成色、跑腿报酬与截止时间、拼车目的地与出发时间。地点支持常用地点和自定义描述。字段长度、图片数量及限额属于M0配置细化，不沿用演示数值当验收标准。（D006、D018、D037）

发布先进行必要安全检测，正常内容可进入可见状态，疑似违规进入人工复核。检测不可用、上传未审核或无权限时给出明确状态，不静默绕过。内容经编辑后按内容风险重新检查；手动完成和到期自动关闭的帖子退出活跃流，仍可按权限进入历史或详情。（D007、D012、D026、D028、D081）

### 4 2 浏览 搜索与详情

综合首页采用单列流，适合图片展示的分类采用双列；卡片按分类突出价格、时间、地点等信息。顶部为搜索、分类切换和可折叠公告。支持关键词及分类、地点、价格或时间等条件组合筛选；不承诺AI搜索或个性化算法推荐。（D008、D025、D031至D033）

详情按分类展示，提供评论、私信联系、点赞、收藏、分享和必要场景操作。分享链接回到可访问的详情，删除、审核中、到期或权限不足的内容应显示对应状态；不能通过分享页面绕过可见性规则。帖子管理仅作者或相应授权人员可执行。（D015、D020、D038）

### 4 3 社交与通知

完整互动评论区包含回复与互动；匿名帖作者在自己帖子下回复继续显示匿名作者身份，其他参与者不因此获得任意匿名评论能力。点赞、收藏、关注及公开动态首版保留核心；关注页为动态和关注列表。个人页采用社交资料与功能管理分区，默认可公开昵称、头像、简介及公开身份动态，关注列表和点赞记录等默认隐藏，可按隐私规则调整。（D015、D024、D035、D036、D043）

消息中心采用社交布局，分类消息入口加聊天列表。站内消息是核心通知入口，微信订阅提醒须按实际用户授权、有效模板及平台条件接入，失败不影响站内记录。不得把订阅提醒写为可任意发送或已具备审核资格。（D009、D034）

### 4 4 私信与匿名

私信支持陌生人请求、接收者接受、拉黑举报与可联系对象设置；基础聊天采用WebSocket并支持离线同步与重连。消息发送结果应区分本地等待、服务端接收和实际可读状态，不把界面出现气泡当作投递完成。（D017、D045、D063）

所有分类均可匿名发帖，对普通用户隐藏真实昵称、头像与账号关联。认证资料仅用于认证与必要治理。匿名帖的“联系发布者”进入与该帖绑定的匿名会话，不跳转真实用户主页；公开动态、关注列表、搜索结果、分享卡片、推送、消息列表和客户端日志都应遵守同一隐藏原则。（D011、D017、D043、D084）

实施细化：匿名会话向双方返回上下文内的匿名展示身份，不暴露内部作者ID；后台追溯需独立敏感权限、合理事由和完整审计。匿名不意味后台无关联，也不保证用户在正文自行透露身份后仍不可识别。任何身份显露的新交互都必须受控变更。

### 4 5 校园场景与轻交易

轻交易记录服务于帖子响应和完成状态，不形成资金订单或支付账本。用户评价与信用档案是既定长期能力，首版如仅保留必要交易状态，不得自造未经定义的信用分算法或公开匿名用户的信用关联；评价增强进入P2任务。（D013、D014、D047、D098）

失物招领属于其他求助分类下的独立专区，支持寻物、招领、条件筛选及认领状态。为减少冒领，公开展示不应暴露证件号、完整学生证明或关键核验信息。基础活动支持发布、在线报名、报名人员管理，组织者可选择直接报名或审核报名；校友参与遵守实际活动资格。（D049至D052）

学生申请成为校友经管理员审核，原账号数据保留；往届校友首次使用也可人工认证。组织主页、多人管理、负责人转让和功能建议投票是已定后续能力，首版必要管理后台与基础反馈先建立，增强组织及共创功能独立排入P2。（D053至D058、D098）

## 5 安全 隐私与社区治理

内容审核、举报、分级处罚、违规记录、申诉复核及分类交易安全提示形成治理闭环。自动安全检测、修复PR、应急分析与告警可辅助人工，高风险删除、生产修改、隐私规则变更和正式发布不得无审批执行。（D012、D046、D047、D072、D074、D075）

文件按公开内容、私信、认证证明等用途分类存储，检查类型及内容，清理隐私元数据，使用必要访问控制。认证证明不能和帖子图片共用公开访问策略。保留期限、清理周期、备份保留与恢复后的删除重放由数据政策明确，未核定数字不得写成“已合规”。（D065、D081、D082）

提供透明隐私告知、分场景授权、授权记录及隐私管理中心。注销前由用户选择历史公开内容的删除或去身份化保留；认证信息、私信、备份及依法需要保留的信息分别执行明确政策。拒绝非必要授权不应默认阻断无关基础浏览。（D043、D044、D082、D083）

## 6 UI与质量要求

UI采用可爱、清新、活泼的社交风格，保持清晰文字和可辨识状态；五栏为广场、关注、发布、消息、我的，中央突出发布。提供轻量引导、深浅色跟随系统与手动切换、适度微动效及低性能设备降级，不开发专属吉祥物。（D029至D042）

弱网需可理解的重试与恢复提示、幂等写入及消息重连，不能重复发帖、重复报名或重复发送已接收消息。安卓、iOS、不同微信版本、屏幕尺寸、低性能设备、深浅色及无障碍阅读纳入兼容测试。性能与容量以真实压测方案和批准阈值验收，演示响应时间不是测量结果。（D063、D077、D088、D089）

## 7 首版验收与发布门禁

|验收组|必须证明的结果|对应设计|
|---|---|---|
|账号与权限|未认证互动被拒绝，申请与审核闭环，校友资格及会话失效有效|D004 D010 D048 D052 D086|
|广场闭环|发帖审核可见，分类搜索正确，编辑和关闭状态一致|D005至D008 D012 D025 D028|
|匿名隐私|列表详情分享私信推送均不暴露作者，敏感后台查询受限且可审计|D011 D017 D043 D081至D084|
|社交场景|回复、请求与拉黑可靠，收藏关注隔离，活动容量及认领状态无并发破坏|D015 D024 D049至D051 D063|
|工程质量|单元、接口、数据库、组件、端到端及回归测试报告可复验|D067 D087 D092 D093|
|部署与运营|三环境隔离、密钥管理、备份恢复、告警、灰度回滚和合规证据齐备|D064至D066 D073 D076至D080 D094|

每个测试结果必须绑定版本、环境、方法、真实输出与证据；缺失、跳过、失败分别记录。报告模板、待办任务和自动扫描通过不等于人工验收或法定资格。首版质量门禁与人工批准满足后，仍需相应实际平台审核与必要合规检查，才能进入M6种子用户试运行；后续逐步扩大，不直接全校开放。（D060、D093、D094、D099）

## 8 运营与后续演进

以真实种子用户、人工内容运营与持续反馈完成冷启动，不伪造用户、帖子、评价或活跃数据。初期由产品负责人主导，自动化辅助审核；后期按权限和培训要求引入志愿管理员。独立运营身份对外明确，学校合作只在有真实授权时表达。（D095至D097）

自动化产品优化、AI成本优化、自动化需求一致性、安全修复及合规维护均保留既定方向。首版落实必需的基础统计、预算监控、需求追踪和门禁，高级自动分析或成本变更能力进入P2；AI可提出任务与建议，不能自动批准需求、改变隐私政策、缩减关键安全资源或发布生产版本。（D070至D075、D090至D094、D098、D100）

## 9 交付与未完成状态

本次交付完成100项设计的整理、5份Word及仓库Markdown资料；未执行产品代码开发、真实数据库迁移、设备测试、部署或任何外部审批。M0工程准备只完成文档子项，M1至M6均待实施；PROJECT_PROGRESS.md明确记录实际状态。

具体学校配置、微信AppID与主体、现有服务器与云资源、内容安全能力、订阅模板、管理员名单、数据保留期限及性能预算应在M0作为输入核实；这些配置缺失不扩展为第101项功能设计，也不允许以演示值替代。需核心范围变更时提交变更单并更新基线版本、矩阵、测试及里程碑。


## 10 首轮100项决定索引

下表保留每项实际选择和所选方案名称。完整选项、用户原回答、消息ID与首版分层见仓库需求决策矩阵及来源证据；这100项不是首版实现完成率的分母。

|编号|选择|设计决定|
|---|---|---|
|D001|A|校园信息广场：任何校园需求都可以发布，其他人联系响应|
|D002|C|两者都有，可以评论，也可以私信|
|D003|A|只服务我们学校|
|D004|B|微信登录 + 本校学生认证|
|D005|A|固定分类|
|D006|C|根据分类显示不同发布表单|
|D007|C|完成状态 + 自动过期|
|D008|C|综合信息流 + 分类切换|
|D009|C|站内消息 + 微信订阅提醒|
|D010|D|分阶段认证|
|D011|B|所有分类均可匿名发布|
|D012|C|自动检测 + 人工复核|
|D013|B|信息交流 + 简单交易管理|
|D014|C|用户评价 + 信用档案|
|D015|D|完整社交互动|
|D016|D|高度个性化主页|
|D017|D|完整私信系统 + 隐私控制|
|D018|C|常用地点 + 自定义地点|
|D019|C|完整运营后台 + 多管理员权限|
|D020|B|分享传播|
|D021|A|完全免费，不考虑盈利|
|D022|B|增加“校园生活”分类|
|D023|D|分阶段增加媒体功能|
|D024|C|完整互动评论区|
|D025|B|高级搜索与筛选|
|D026|C|智能防刷屏机制|
|D027|A|不区分紧急程度|
|D028|A|基础帖子编辑|
|D029|C|活泼社交风|
|D030|C|五栏社交导航|
|D031|C|混合布局|
|D032|C|按分类智能展示|
|D033|B|搜索 + 分类 + 校园公告|
|D034|C|社交型消息中心|
|D035|C|社交资料 + 功能管理分区|
|D036|B|关注动态 + 关注列表|
|D037|C|底部弹出可爱分类面板|
|D038|C|分类自适应详情页|
|D039|C|欢迎页 + 渐进式功能引导|
|D040|A|不需要专属吉祥物|
|D041|C|跟随系统 + 手动切换|
|D042|C|精致可爱动效 + 性能优化|
|D043|C|分级隐私保护|
|D044|C|注销前让用户自主选择|
|D045|D|增强型聊天系统|
|D046|C|分级处罚 + 违规记录 + 申诉机制|
|D047|C|完整交易安全保护|
|D048|D|在校生与校友共同使用|
|D049|C|独立失物招领专区|
|D050|B|活动发布 + 在线报名|
|D051|C|组织者自由选择|
|D052|C|校友保留大部分功能 + 场景限制|
|D053|C|学生申请 + 管理员审核|
|D054|C|新校友可以申请人工认证|
|D055|C|独立组织主页 + 组织认证|
|D056|B|负责人 + 多名管理员|
|D057|C|负责人转让 + 安全审核|
|D058|C|反馈中心 + 功能建议投票|
|D059|B|完整核心版|
|D060|C|分阶段校园测试|
|D061|D|根据实际需求决定|
|D062|B|独立前后端，优先自主可控|
|D063|D|WebSocket + 消息可靠性保障|
|D064|C|开发 + 测试 + 正式三环境|
|D065|C|自动备份 + 异地备份 + 恢复验证|
|D066|C|完整监控 + 自动故障告警|
|D067|C|完整自动化测试体系|
|D068|D|模块化 Monorepo + 严格开发规范|
|D069|C|规范化 Git 工作流|
|D070|D|完整自动化项目管理|
|D071|D|完整文档 + 自动化维护|
|D072|C|分级权限 + 高风险操作审批|
|D073|C|专业密钥管理方案|
|D074|D|自动化安全修复系统|
|D075|D|自动化安全应急系统|
|D076|D|灰度发布 + 功能开关 + 自动化回滚|
|D077|C|完整性能测试与容量规划|
|D078|C|分阶段云原生部署|
|D079|C|完整异步任务与定时调度体系|
|D080|C|完整数据库安全迁移体系|
|D081|C|完整文件安全管理体系|
|D082|C|完整数据生命周期与隐私管理|
|D083|C|完整透明隐私授权体系|
|D084|C|精细权限 + 完整安全审计|
|D085|C|完整管理员账号安全体系|
|D086|C|完整学生账号安全体系|
|D087|C|完整 API 规范与版本兼容|
|D088|C|完整弱网优化与断线恢复|
|D089|C|完整兼容性与体验优化|
|D090|D|数据驱动的自动化产品优化|
|D091|D|AI 自动化成本优化体系|
|D092|D|自动化需求一致性管理|
|D093|D|自动化质量门禁 + 发布验收报告|
|D094|D|持续自动化合规管理|
|D095|C|独立运营 + 未来争取学校合作|
|D096|C|分阶段校园社区冷启动|
|D097|C|分阶段运营团队体系|
|D098|C|完整核心版 + P0/P1/P2 优先级冻结|
|D099|C|分阶段里程碑 + 完整业务闭环验收|
|D100|C|正式设计冻结 + 受控变更 + 分阶段交付|

## 11 当前有效子范围补充：M0-02六组已批准（2026-10-16登记）

本节依据当前用户明确批准SC-01～SC-06，细化并覆盖旧第2/4节有关评价、评论增强和阶段尚未确定的条件表述；不改第10节100项历史选择。用户当前指令报告前一ChatGPT助手完整方案后回复“全部同意”，并重述六组规则；原消息未被Codex独立获取，原批准时间/独立URL未知，记录日期不冒充批准时间。产品批准不等于本PR合并、M0-02人工验收或任何功能已实现。

### 11 1 评价、信用与我的入口（SC-01/SC-06）

P1交付真实完成次数、双方有效评价资格、最小评价提交/展示、评价记录及“我的”页面评价入口。对适用的互助/交易记录，双方分别确认同一完成事实后才有互评资格；接单、发布者确认响应或单一confirmed_at不自动证明双方完成。普通帖子按D007/D013标记完成的规则不变。完成次数按真实完成记录统计，不能按双方评价条数翻倍。评价资格/记录、统计、入口及展示保持匿名隔离P0。增强信用档案展示P2；不引入信用分、权重、排行榜或平均分。

采用1至5星评价，4星和5星为好评。好评率=有效好评数量÷有效评价总数量×100%；分母是有效评价条数，不是完成数、人数或帖子数。无有效评价显示“暂无评价”，不显示虚假100%。每名参与者对同一符合评价资格的完成记录最多有效评价对方一次；正式判无效的争议或撤销评价不计统计。未决争议不自行判无效；重评/修改/撤销流程、显示精度和数据生命周期留后续合同，在不改变已批准口径和有效唯一性的前提下细化。

### 11 2 评论八项（SC-02）

P1：楼中楼文本评论、点赞与取消、作者标识及匿名作者保护、至少一种稳定排序、本人及授权管理员删除、举报与必要审核。P2：@用户、图片评论、未另行批准的高级排序。八项原能力全部保留，P2不等于删除；普通用户不能删他人评论，管理员仅按对象/任务授权并审计。匿名/权限/审核P0不因分期削弱。

### 11 3 私信图片（SC-03）

图片发送接收P1，依赖授权会话访问、真实图片类型校验和安全检测、隔离审核、EXIF/GPS清理、私有存储、文件生命周期及离线补拉/幂等可靠性。基础文本、匿名会话隔离、拉黑举报、消息可靠性不得延期。ACK不代表对方已读，私信图片不使用无鉴权公开链接。

### 11 4 分享与反馈阶段（SC-04/SC-05）

分享卡片、小程序码、分享海报均P1；M2实现主要分享能力，M3完成所需社交联动，M6实际平台与传播验证。微信接口资格、匿名/资源可见性、素材许可与真机条件仍需真实检查，本批准不证明平台已通过。

M4实现基础反馈提交、存储、后台受理及回复，M6真实运营收集处理跟进。公开功能建议广场/投票P2。个人信息、安全漏洞等敏感反馈不公开，限本人及按任务授权处理人员访问并审计；不得写入公开日志。反馈截图等残余附件边界另保留来源追踪。

### 11 5 追踪与状态

完整依据：[批准登记](reviews/M0-02/SCOPE_DECISION_REGISTER.md)、[批准来源](reviews/M0-02/evidence/scope_approval_record.json)、[35条矩阵](reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md)、[后续任务映射](reviews/M0-02/APPROVED_TASK_MAPPING.md)。原14条候选现逐项approved，其他21条保留来源映射性质；D045、未读提醒、反馈截图等未完全拆解原子项不擅自删除或重新分P。五Word仍是旧归档版本，本次没有改版/渲染，不宣称已同步本补充层。

业务实现not_started、业务验证not_run、M0-02最终人工验收not_reviewed；没有启动M0-03、微信联调、迁移或部署。


---

## 来源：docs/TECHNICAL_ARCHITECTURE.md

# 校园信息广场 技术架构设计

版本：设计基线 V1.0 · 文档整理版  
日期：2026-10-14  
状态：首轮设计已结束；代码实现、技术验收、合规核验与正式部署尚未完成

本稿依据完整分享对话中的用户选择和确认记录整理。D001–D100 为需求决策编号，Sxxx 为原会话消息序号；对应关系见需求决策矩阵与来源证据。已经确定的产品边界与技术方向属于基线；本文补充的模块划分、接口组织、事务实现等均标为“实施设计”，不得据此改变核心需求。D100 选择 C：V1.0 冻结、受控变更、M0–M6 分阶段交付，不继续第 101 个设计问题。

## 1 首版边界与目标技术栈

D059、D098 冻结首版“完整核心版”：P0 为身份权限、匿名保护、必要审核、隐私数据安全、基础部署与验收；P1 为微信登录、在校生与校友认证、七大分类发帖与搜索、评论、基础私信、点赞收藏关注、消息中心、用户主页、失物招领、基础活动报名及必要后台。P2 保留增强型聊天、完整组织管理、高级主页个性化、建议投票、复杂自动化运营和增强分析，按后续版本推进。100 项设计不意味着首版实现全部高级能力。

|组件|已确定职责|来源|
|---|---|---|
|微信原生小程序|学生及校友使用入口|D062；S187、S189|
|Python FastAPI|业务、认证、社交与消息接口|D062|
|PostgreSQL|业务持久化与事务|D062|
|Redis|缓存、消息协作与异步队列|D062、D079|
|对象存储|图片及文件分类存储|D062、D081|
|Vue 3|独立受保护的 Web 管理后台|D062、D078|
|Docker、HTTPS、版本化部署配置|容器化交付与安全访问|D078|

具体版本、云厂商、部署规格、任务队列库、性能阈值和保留期限未锁定，应在 M0 或相应阶段形成记录。Redis 与对象存储按阶段接入，初期不要求 Kubernetes。预算根据实际需求与合理成本确定，不能引用未核实的云报价（D061、D078）。

## 2 系统拓扑与实施模块

目标数据流为：小程序或 Vue 3 后台 → HTTPS 接入层 → FastAPI HTTP / WebSocket 服务 → PostgreSQL、Redis、对象存储。异步工作进程消费任务队列，定时调度产生过期关闭、文件清理等任务；监控和备份作为受控运维通道。外部内容安全与订阅提醒须按实际接入规则核验，不能假设已开通。

**实施设计：**先采用模块化单体，部署中可分离 API、任务执行器与调度器；模块接口隔离内部数据，未来拆分必须有性能或隔离证据。

|模块|业务责任|主要阶段|
|---|---|---|
|账号与认证|微信登录、学生/校友人工认证、身份转换、会话|M1|
|权限与管理安全|角色权限、敏感任务授权、MFA、审计|M1 起贯穿|
|内容与检索|七类表单、编辑、结束状态、搜索筛选、公告|M2|
|审核与文件|自动检测、疑似内容复核、受控上传|M2 起贯穿|
|社交与消息|评论、点赞收藏关注、基础私信、消息中心|M3|
|校园场景与运营|失物招领、两种报名模式、举报与必要后台|M4|
|部署与运行|环境隔离、备份、告警、发布及回滚验证|M0 起逐步完成|

失物招领属于“其他求助”下的专区，活动属于“搭子组队”，均不增加第八个一级分类（D049、D050）。不引入平台支付、资金托管、邀请码奖励、首版视频音频、草稿箱或复杂离线操作队列（D013、D020、D023、D028、D088）。

## 3 身份、匿名与后台权限

微信登录允许浏览，受保护互动由服务端根据认证状态、账号状态及实际权限判断（D004、D010、D052–D054、D086）。登录成功不等于完成校园认证。会话须支持过期、撤销、异常访问防护；封禁和注销后的旧凭证不能继续互动。管理员使用独立账号、MFA、异常登录检测及高风险操作再次验证；超级管理员和负责学生身份认证的审核员强制启用 MFA，其他后台角色的具体配置写入权限矩阵，不在本稿中擅自默认（D085、D086）。

所有分类允许匿名。匿名对普通用户隐藏真实昵称、头像和作者关联；平台保留必要账号关联用于受控调查。匿名帖子必须使用与帖子绑定的匿名会话，不能跳转真实账号私信。匿名作者在自己帖子下回复继续显示“匿名同学 · 作者”，其他评论者沿用其已有展示规则；这不扩展为所有评论者任意匿名。主页、关注流、通知、分享、评价及文件元数据均不能反向关联作者（D011、D014–D017、D024、D043）。

**实施设计：**身份域与公开展示 DTO 分开；公开接口使用字段白名单，匿名场景以会话或帖子内的展示参与者表示身份。资源详情、列表、导出、缓存和错误响应沿用同一隐私规则。匿名标识的稳定范围、算法及内部存储方式由实施评审确定。

后台已有超级管理员、审核员、运营人员等角色规划，但角色不是无条件的数据通行证。敏感资料按任务授权，要求访问理由与审计，重要操作复核，离岗撤权。普通管理员不得直接查看匿名作者身份；确需解封关联必须走独立、严格且可审计的授权流程（D019、D084）。后续组织权限与平台权限独立（D056）。

## 4 接口、状态与可靠性

D087 要求 OpenAPI 文档、统一命名及响应错误、分页、数据校验、API 版本、兼容测试与废弃流程；不能假设后端与客户端同时更新。**实施设计：**接口合同列明权限、可见字段、幂等范围和状态前置条件，不直接序列化完整数据库对象。

发帖先进行必要文字图片检测，正常内容快速展示，疑似内容进入人工复核；举报、处罚与申诉保留可追踪过程（D012、D046）。**实施设计：**审核结果绑定内容版本，文字或图片变化后的新版本重新进入适用检测流程，旧版本结论不得批准新内容。业务结束与审核采用独立状态维度，审核通过不能复活已完成、过期或删除的帖子；已结束内容是否可查看依历史记录及权限规则判断。

私信通过 WebSocket 实时传输，同时持久化、断线重连、离线同步、重试去重；连接关闭不意味着已保存消息消失（D063）。D017 的陌生人消息请求、拉黑举报、接收设置及匿名会话边界须落实，不能以“基础私信”为由移除安全控制。**实施设计：**持久化成功后确认发送结果，用客户端操作标识及会话内顺序实现去重与补拉；补拉仍检查会话权限。基础聊天先形成可靠闭环，高级交互按 P2 推进。

异步任务必须有定时调度、有限重试、去重、超时、失败追踪和后台监控，实时消息仍走既定通道（D079）。**实施设计：**业务状态与待投递事件保持一致，再异步处理；任务重试不重复创建通知。直接报名及审核通过的报名均原子检查名额，待审核申请不占正式名额（D051）。

弱网只缓存允许缓存的近期非敏感内容，显示操作状态，网络恢复后刷新并重连；不额外引入草稿或离线发布（D088）。写操作重试检查幂等，不能把请求超时直接显示为业务失败。

## 5 文件、数据与运行保护

文件须限制上传权限、大小和类型，校验真实格式、检查风险、清理 GPS 等隐私元数据，并经过隔离区与内容审核。公开帖图片、聊天图片、认证材料分开控制；私密文件不能仅凭链接访问（D081）。**实施设计：**授权引用所属帖子、会话或认证任务，存储键不含身份信息，上传失败及临时文件可追踪清理。

开发、测试、正式环境使用独立数据库、配置和凭据，测试使用构造或脱敏数据（D064）。密钥按专业管理、最小权限和泄露检测执行，不入仓库、小程序包或日志（D073）。日志不记录私信正文、认证材料、密码或验证码；监控覆盖服务、数据库、WebSocket、API 延迟错误及后台告警（D066、D085）。

数据库和重要文件自动备份至隔离异地副本，保护访问、告警失败并定期恢复验证。频率、期限、恢复目标待实施确定；备份不能无限保留已删除信息，恢复后不得重新公开已删除内容（D065、D082）。隐私中心记录分场景授权、可撤回授权及个人信息请求，拒绝非必要授权不限制无关基础功能（D083）。

## 6 发布与自动化权限

D076 采用灰度、功能开关与自动化回滚；D080 采用 Alembic 安全迁移。发布关联需求版本、代码标签、迁移、配置、验证与恢复预案。**实施设计：**先在测试环境演练，再形成版本验收报告；回滚分别评估应用与数据兼容性，不把机制描述为任何变更都能无损撤销。

Codex 可在授权的低风险范围开发、测试并准备修复 PR。生产部署、高风险迁移、资源删除或停服、重要权限与隐私变更须人工审批；费用告警不会自动停服，安全自动化也不能扩大权限（D072、D074、D075、D091）。复杂运营分析与自动优化按后续增强推进，不阻塞首版核心交付。

## 7 验证与进入下一阶段的条件

|验证对象|必须提供的证据|
|---|---|
|匿名与权限|公开响应、主页、会话、通知、分享、附件及越权用例|
|可靠性与并发|消息补拉去重、任务失败恢复、并发报名名额一致性|
|数据与迁移|约束/事务测试、Alembic 演练、恢复后隐私核验|
|体验与性能|首页、聊天、上传、报名压力测试；弱网及多设备记录|
|发布|需求覆盖、自动化测试、安全、文档、回滚和人工验收报告|

D067 要求单元、接口、数据库、前端组件、端到端和回归测试；D077、D089 要求真实性能及兼容验证，指标与设备清单待制定。M0–M6 按业务闭环验收，更新任务与进度（D099）。D093、D094 将技术质量、合规门禁和人工最终批准分别保留；本包仅交付设计资料，不宣称主体资格、平台审核、备案、学校品牌授权或上线条件已经满足。


---

## 来源：docs/DATABASE_DESIGN.md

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


---

## 来源：docs/ENGINEERING_STANDARDS.md

# 校园信息广场 工程规范 V1.0

**状态：依据首轮设计基线编制的工程文档；尚未开展项目实现、业务测试、生产部署或上线审批。** 日期：2026-10-14。100 项决策已经从用户提供的分享对话恢复；D029 的题号笔误按原对话明确解释记录，D028 保持 A。文档中的目录、工具组合与任务字段属于实施细化；改变核心需求、隐私规则或优先级必须按 D100 审批。

## 1 基线与首版范围

D100 选择 C：V1.0 设计冻结、受控变更、M0–M6 分阶段交付。D059 与 D098 定义完整核心版：首版完成 P0/P1，高级功能列入 P2。设计决定保留不等于首版一次性实现 100 项全部能力。

| 优先级 | 工程范围 | 交付边界 |
| --- | --- | --- |
| P0 | 身份与权限安全、匿名保护、必要内容审核、隐私及数据安全、基础部署和上线验收 | 贯穿阶段；证据与审批必须真实 |
| P1 | 微信登录、学生与校友认证、七大分类发帖、搜索、评论、基础私信、点赞收藏关注、消息中心、用户主页、失物招领、基础活动报名、必要后台 | 按 M1–M4 交付完整业务闭环 |
| P2 | 增强聊天、完整组织管理、高级主页个性化、功能建议投票、复杂自动化运营、增强分析等 | 保留需求与后续路线，不计入首版必做 |

高级功能延后不能取消基础私信的匿名隔离、拉黑举报等必要隐私保护。首版不经手交易资金、不增加邀请奖励；不开发帖子草稿、重新上架、重新发布、编辑历史，也不加入紧急专区或专属吉祥物（D013、D020–D021、D027–D028、D040、D096）。

## 2 代码与仓库规范

D062 确认微信原生小程序 + FastAPI + Vue 3 后台，PostgreSQL、Redis 与对象存储按阶段接入；D068 确认模块化 Monorepo。建议目录为 `apps/miniprogram/`、`apps/admin/`、`services/api/`、`services/worker/`、`packages/contracts/`、`tests/`、`docs/`、`ops/`。名称为实施建议，职责与依赖边界必须明确。

业务模块划分账号认证、帖子分类、社交消息、校园场景、审核治理、权限审计及文件服务。控制器只做参数、认证和响应协调，业务规则集中在服务层，持久化封装在数据层；跨模块通过明确接口调用。后台操作与学生接口共享核心规则，不能绕过服务端权限。共享契约不得包含可公开泄露的内部身份映射。

统一命名、格式化、静态检查、错误处理与依赖锁定。具体检查工具、版本及覆盖率阈值在 M0 确定并记录；不得从设计原文虚构数值。配置样例只含占位符，运行配置与源码分离。关键路径有明确事务、幂等键和状态校验，失败不误报成功（D079、D087–D088）。

## 3 Git、审核与需求追踪

D069：功能分支 → Pull Request → 代码审核与合并前测试 → 合并 main → 测试环境验收 → 版本标签与更新日志。正式发布另需批准，不要求全自动部署。每个 PR 关联需求 ID 和 GitHub Issue，描述行为变化、测试证据、数据及权限影响、兼容与回退方式。

D070、D071、D092：GitHub Issues/Projects 跟踪具体任务，`PROJECT_PROGRESS.md` 为本地总览；任务编号保持一致。每项需求关联实现、测试、文档、PR 与发布版本，自动检查缺失或冲突并生成问题报告。文件存在或自动一致性检查不能替代真实验收。

## 4 Codex 操作权限与受控变更

| 操作 | 权限边界 | 依据 |
| --- | --- | --- |
| 编码、测试、文档、功能分支、开发任务 | 可在当前授权范围自主执行 | D072 |
| 隔离开发／测试环境操作 | 仅限已授权环境与资源 | D064、D072 |
| 核心需求、隐私规则、P0/P1/P2 调整 | 先影响分析，再获得用户批准 | D092、D100 |
| 正式部署、真实学生数据删除、破坏性迁移、敏感权限变更、生产资源删除 | 必须取得用户明确批准 | D072、D080、D093 |
| 临时限流、阻断、停止放量、兼容应用回退 | 仅依照预先批准且可撤销的规则 | D075–D076 |

变更单记录原行为、新行为、理由、受影响决策、范围、匿名权限和数据影响、测试、兼容恢复、审批及结果。Codex 可细化非关键技术细节，但不能自行批准其建议。审批人、时间、结论和证据没有提供时保持待审批；普通后台账号不等于任意隐私访问权。

## 5 匿名、隐私与管理安全

D011、D017、D043：所有分类可匿名，私信必须与真实身份隔离；学生认证资料、私信正文和匿名真实作者始终保护。公开接口、主页、评论作者标识、会话入口、通知、分享、图片地址、导出和日志均应检查，防止间接关联身份。实现建议使用匿名展示专属标识，公开数据传输对象不含真实作者键。

D084–D086：按职责最小权限；认证材料和举报证据只在授权任务中访问，记录操作者、时间、理由和操作类型。普通管理员不得任意查询匿名身份；重要权限修改、批量封禁等需额外审批。超级管理员和身份审核员启用 MFA，高风险操作再次验证；学生冻结、注销后撤销会话。

D073、D081–D083：生产凭据使用 Secrets Manager 或云密钥管理；三环境独立凭据，检测泄露并支持轮换。不得在代码、日志、文档或聊天输出真实秘密。上传校验格式真实性与权限，隔离审核、恶意扫描、清理 GPS/EXIF；公开图片、私信图片、认证材料分权存储。落实授权告知、撤回、查阅、更正、注销与备份删除规则；具体期限待实施确认。

## 6 测试与质量门禁

D067 明确单元、接口、数据库、前端组件、端到端和回归测试。测试聚焦身份认证权限、匿名隔离、聊天可靠性、组织权限隔离；组织完整功能在 P2 开展时继续适用。D077、D089 另要求性能容量、弱网、常见 iOS/安卓与低性能设备、主题字体及无障碍检查。

必测示例：未认证写入拒绝；跨用户对象访问拒绝；匿名作者不经主页、私信及通知泄露；消息持久化与重连去重；过期状态不被重新激活；重试不重复发帖或报名；审核报名待审批不占正式名额；并发报名不超额；审核与敏感访问留审计；冻结与注销令牌失效；上传恶意类型与元数据清理。

记录基线、构建、环境、测试数据、步骤、预期、实际、时间和证据。区分未执行、失败、通过、待人工验收；模拟微信链路不能代替真实平台联调。D093 发布报告汇总需求覆盖、功能、安全、性能、迁移、遗留问题和回退准备；未解决阻断问题不得正式发布。

## 7 环境、迁移与发布

D064 三环境隔离数据库、配置和凭据；D078 Docker、独立存储、HTTPS、版本化部署配置、按需扩容，不要求 Kubernetes。D080 使用 Alembic，迁移前备份、隔离测试预演、兼容性检查及验证，准备恢复方式；破坏性生产迁移先审批。D065 自动与异地隔离备份、恢复演练和失败告警，频率、期限和恢复目标在实施期确定。

D066 日志不记录私信正文或认证材料；监控接口、数据库、WebSocket、资源与错误，并配置告警。D076 灰度和功能开关依照批准的规则止损；小程序发布回退服从平台机制，数据库恢复独立设计。D094–D095 主体、类目、备案、平台审核、隐私治理和学校关系上线前核验；平台独立运营，不暗示学校授权。本资料没有证明这些条件已经满足。

## 8 完成定义与状态

任务完成需实现与相关测试通过、文档和进度同步、规定的人工验收完成；发布相关任务另有最终批准与真实部署证据。每个 M 阶段交付可运行闭环、自动化结果、人工验收和 Issue/进度更新（D099）。阻塞项、失败和待审批不删除，P2 不混入首版统计。当前仅完成设计资料编制，所有业务实现、业务测试、人工验收和部署仍未开展。


---

## 来源：docs/CODEX_DEVELOPMENT_PLAN.md

# 校园信息广场 Codex 分阶段开发方案 V1.0

**状态：首轮设计已按 D100 收尾并形成文档基线；项目尚未实现、测试、部署或批准上线。** 日期：2026-10-14。阶段名称和业务范围来自 D099 原始决定；以下任务细分、验收场景和停止条件为实施细化，须在相应任务启动时确认参数，不改变基线。

## 1 交付原则与依赖

D098：P0 身份权限、匿名、必要审核、隐私数据安全、基础部署及上线验收贯穿所有阶段；P1 首版核心功能按 M1–M4 交付；P2 高级社交、完整组织管理、增强聊天、复杂运营自动化和增强分析后续实施。D059 已保留所有设计决定，但不要求首版实现全部。

D099 确定顺序：M0 工程准备 → M1 账号认证 → M2 信息广场 → M3 社交消息 → M4 校园场景管理 → M5 集成测试上线准备 → M6 校园试运行。每阶段必须有可运行交付、自动化测试、人工验收及 GitHub 任务和进度更新。D072、D100 允许授权内自主编码和细化非关键技术；高风险或核心变化须用户批准。

阶段内部可并行开展独立模块，依赖权限、数据契约或验收的任务应等待其完成。阶段退出由证据和人工验收决定，不能因代码存在、检查脚本通过或时间已到自动推进。

## 2 M0 工程准备

**输入：** V1.0 PRD、架构、数据库、工程规范、100 项决策矩阵及 D029 编号说明。**任务：** 建立模块化 Monorepo；恢复并关联需求 ID、P0/P1/P2、GitHub Issues/Projects；设置 AGENTS、进度、变更单、配置样例和依赖锁定；细化接口契约、匿名及权限矩阵、测试计划和环境方案。

**交付：** 文档与目录骨架、可复现基础构建、任务清单、三环境配置方案、初始迁移及检查入口。**验收：** 五份设计与矩阵口径一致；P2 无首版混入；敏感配置不入库；基础构建和检查能复现；人工确认 M0 成果。**停止：** 需求冲突、角色或匿名边界不明、核心变更未审批、构建失败。

当前文档包属于 M0 输入与准备材料，不代表 Monorepo、CI、GitHub 看板或数据库已经创建。

## 3 M1 账号与认证

**输入：** M0 契约、环境及认证规则。**任务：** 微信登录与服务端会话；本校学生最小材料人工认证；校友首次认证与在校生转校友申请；后台身份审核及必要 MFA；未认证浏览／写入边界、冻结注销会话撤销、授权告知和身份审计。

**交付：** 小程序账号认证流程、FastAPI 接口、受限认证材料存储、Vue 3 审核闭环、权限及数据测试。**验收：** 正向登录和认证，未认证发帖评论私信拒绝，材料非公开可取，越权与重复审核受控，校友转换保留既有数据，冻结注销撤销凭据；真实微信链路另留证据。**停止：** 权限绕过、材料泄露、真实平台配置不可验证、敏感权限变更未批准。（D004、D010、D048、D052–D054、D083–D086）

## 4 M2 校园信息广场

**输入：** 合格的账号权限底座、七大分类与表单契约。**任务：** 分类发帖、文字图片、时间信息流、校园地点、组合搜索筛选、详情、基础编辑删除、完成与自动过期、响应者确认；自动检测与人工复核、举报、防刷屏与风险提示；匿名贯穿公开输出及文件。

**交付：** 可浏览、发布、回应、审核和管理的前后端闭环；异步过期与审核任务、对应测试和隐私检查。**验收：** 分类字段有效；审核拒绝与复核结果一致；完成过期不进入活跃流；编辑不绕过审核；重复重试不产生多条；匿名作者不泄露；图片权限、类型及元数据安全。**停止：** 审核绕过、匿名关联泄露、自动任务破坏状态、P2 或平台资金托管混入。（D005–D008、D011–D013、D018、D023、D025–D028、D079、D081、D088）

## 5 M3 社交与消息

**输入：** 帖子及匿名契约、消息授权和会话权限。**任务：** 评论与回复、点赞收藏分享、关注动态、基础主页及分级可见性、消息中心；基础私信及陌生请求、拉黑举报、匿名帖专属会话；WebSocket、持久化、重连、离线同步、重试去重；授权且平台支持时的订阅提醒。

**交付：** 社交操作至通知／会话的完整闭环、消息可靠性测试、非敏感弱网缓存方案。**验收：** 权限和可见性一致；匿名在会话、作者标识、通知和分享中不泄露；断网恢复不丢失已确认消息或重复保存；屏蔽和举报生效；未授权订阅不发送；关闭聊天与后台恢复可同步。**停止：** 匿名泄露、聊天记录越权、误报成功、未持久化就报告发送完成。增强已读、引用、置顶、免打扰、自动消失等后续 P2 能力保持独立。（D002、D009、D015–D017、D024、D034–D036、D043、D045、D063）

## 6 M4 校园场景与管理

**输入：** 核心信息与社交闭环、必要后台和管理权限。**任务：** 失物招领专区、物品地点时间筛选及找回状态；基础活动发布、限额、直接／审核报名、名单管理；必要公告、内容举报、处罚申诉、配置和基础运营管理。

**交付：** 失物与活动前后端闭环、必要运营后台、事务及并发测试、管理员权限审计。**验收：** 审核待处理申请不占正式名额，最终通过与并发报名不超额；组织者只管理获授权活动；找回状态与公开显示一致；处罚原因期限申诉可见；普通管理员不能查询匿名真实身份。**停止：** 名额事务失败、名单越权、审批绕过、完整组织主页／换届／高级分析被误纳入首版。（D019、D033、D046–D047、D049–D051、D055–D058、D084）

## 7 M5 集成测试与上线准备

**输入：** P0/P1 候选版本、完整需求追踪、测试及运行设计。**任务：** 六层测试与回归；身份匿名权限安全、文件与数据生命周期；性能容量、弱网、设备主题字体和无障碍；依赖／镜像／秘密检查；三环境、HTTPS、备份恢复、Alembic 迁移预演、灰度回退；汇总发布和合规报告。

**交付：** 候选构建、真实质量报告、未完成及阻断问题、部署与恢复手册、人工验收和合规清单。**验收：** P0/P1 条目有证据，阻断问题关闭；迁移恢复及兼容经验证；主体、服务类目、备案、微信审核、隐私治理和学校关系等逐项有可核验结论；取得用户最终批准。**停止：** 无测试证据、模拟替代真实测试、阻断问题未解决、资质或平台审核未满足、批准缺失。M5 完成不由 Codex 自批。（D064–D067、D073–D089、D092–D095）

## 8 M6 校园试运行

**输入：** 通过合规审核与最终批准的版本、运行与回退方案、准备好的人工审核责任人。**任务：** 经明确授权交付部署；先内部测试，再约 50–100 名自愿学生试用，稳定且审核安全正常后逐步开放；收集真实反馈、修复缺陷、复核权限与隐私、交接运行。

**交付：** 实际部署与版本记录、真实用户反馈和运行证据、缺陷任务、交接与复盘。**验收：** 核心流程在实际环境正常、监控告警和审核人员可用、异常保护规则已批准、真实状态可追溯；不制造假内容和假用户，不暗示学校官方授权。**停止：** 正式部署未授权、合规缺口、安全事件、恢复失败或无法完成必要人工审核。仅预先批准的临时保护可自动执行，重大生产操作仍需批准。（D060、D075–D076、D094–D097）

## 9 Codex 单任务启动模板

“依据 V1.0 与 D___，执行 Issue ___／M__／P__。先读 AGENTS、进度与相关设计。目标与允许范围为___，交付物为___，验收为___。不改变核心需求和匿名权限，不加入 P2。完成后运行相关检查，报告实际结果和缺口，更新文档与进度。遇到核心变更或 D072 高风险操作，先准备可审方案与影响分析，再等待批准。”

该提示词不预先授予任意安装、外部通信或生产操作权限。采用 GitHub 任务集成时，应使用已授权仓库和账户，不虚构已创建 Issue 或 PR。

## 10 退出记录与当前状态

任务与阶段记录实现、测试、人工验收、审批、部署五种状态，关联需求／Issue／PR／证据；性能数值、保留期限、告警阈值和恢复目标须在实施期确定。当前仅生成设计和工程资料；M0 工程初始化及 M1–M6 均未开展，测试结果、审批者和部署记录均为空。没有证据证明上线资格已满足。


## 11 各阶段可复制启动提示词

每条只授权该条的准备或实施范围；涉及D072高风险动作时仍适用明确批准。任务编号和执行环境必须在实际启动时填写。

### M0 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M0中已授权任务。在授权的新代码仓库建立原生小程序、Vue3后台和FastAPI模块化Monorepo，建立锁文件、配置样例、检查入口、首批契约和GitHub任务映射。只完成工程准备，不开始M1业务或部署；保留实际输入缺口。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

### M1 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M1中已授权任务。完成微信登录、自有会话、在校生与校友人工认证、后台审核、最小权限及指定角色MFA闭环。验证未认证写入拒绝、证明附件私密与撤销会话；模拟和真实平台联调分开。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

### M2 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M2中已授权任务。交付七大分类发帖、文字图片、匿名公开投影、搜索地点筛选、详情基础管理、内容审核及简单响应。验证匿名、审核、编辑到期与重试，不增加支付、草稿、重发、视频或紧急专区。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

### M3 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M3中已授权任务。交付评论点赞收藏分享关注、基本主页、消息中心、基础私信及匿名帖会话。实现WebSocket可靠持久化和重连去重，验证请求、拉黑、越权及匿名作者回复；不实现P2增强聊天。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

### M4 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M4中已授权任务。交付其他求助下的失物招领、搭子组队下的基础活动、直接和审核报名、公告举报处罚申诉及必要后台。验证并发名额和名单权限；完整组织和建议投票保持后续。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

### M5 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M5中已授权任务。对首版P0/P1候选版本完成六层测试、安全匿名、性能设备弱网、迁移与备份恢复、环境告警和灰度回退检查。提交真实验收与合规报告；缺条件保留阻断，不自行批准或执行正式发布。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

### M6 启动提示词

阅读AGENTS.md、PROJECT_PROGRESS.md、本阶段设计、需求矩阵及TASK_BACKLOG。仅执行M6中已授权任务。只在真实合规审核与具体版本最终批准具备后执行已授权的试运行。先合法内部测试，再自愿种子用户试用及反馈修复，按批准范围放量；重大生产操作仍须审批，预授权保护规则才可自动执行。完成后报告真实结果、未完成项和证据，更新任务、需求追踪与进度；需要人工验收的事项保持待验收。

具体可复制任务见 docs/tasks/TASK_BACKLOG.md，首版风险用例见 docs/testing/TEST_PLAN.md，发布门禁见 docs/deployment/RELEASE_CHECKLIST.md。


---

## 来源：docs/design/UI_DESIGN_SYSTEM.md

# 2026-10-17｜首页横幅委托设计审查通过

负责人“好，帮我把这两项做了吧。”明确授权补充设计确认及PR18审查/合并。首页横幅现为 **accepted_by_delegated_assistant**，由Codex按委托完成设计审查，未伪造负责人逐项亲审或独立人工review；PNG与提示词字节不变。[横幅当前清单](banners/home-welcome-v1/manifest.json)、[本轮审查](../reviews/M0-03-ACCEPTANCE/CLOSEOUT_REVIEW.md)。App图标保留user_provisionally_selected，未最终冻结。

以下历史规范与原检查记录保留，旧待确认/未合并描述其原时点。

---

# 2026-10-17｜首页欢迎横幅独立素材

[横幅、文字排版预览及来源](banners/home-welcome-v1/README.md)已交付：2172×724透明PNG，左侧留给真实文字，右侧为黄色卫衣白兔与校园场景。状态为 **generated_pending_user_visual_review**，尚待用户对成品确认；原首页参考图、47素材、App图标暂选与历史验收不变。使用范围仅UIB-P01首页普通局部装饰，非全页背景、专属吉祥物或新增互动。[本轮补充记录](../reviews/M0-03-ACCEPTANCE/HOME_WELCOME_BANNER_ADDENDUM.md)。

以下原规范与历史状态按原始字节保留。

---

# 2026-10-17｜App 启动图标暂选

负责人已暂选奶白/浅杏「右下探头兔」圆角效果，状态 **user_provisionally_selected**，未最终冻结。[源图、效果、来源与提示词](app-icon/v0-provisional/README.md)，[M0-03 补充记录](../reviews/M0-03-ACCEPTANCE/APP_ICON_ADDENDUM.md)。本选择只增加 App 启动图标设计参考，不替换页面内既有手绘图标、主题或白兔插画规范，不增加角色互动或专属吉祥物功能。AI 编辑的圆角效果仅供预览，正式资源导出和平台遮罩/安全区另行验证。

以下原规范与历史状态按原始字节保留。

---

# 2026-10-17｜PR #12 合并后当前状态

- **PR #11、PR #12 均已 closed / merged 到 main。** PR #11 合并提交 `06ac761c3df32dac52b62e9958427d4878e2cbdf`，北京时间13:44:25；PR #12 合并提交 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`，北京时间13:58:35。此次 GitHub 实时拉取的 **main HEAD 为 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`**，这是本轮基准，不能冒充本次新修正 PR 的最终 HEAD。
- 本次仅在独立分支 `docs/post-pr12-status-sync` 修正合并后状态并刷新知识包。本次新修正 PR 保持 **Open / Draft / 未合并**，人工验收 `not_reviewed`，不自批、不改 Ready、不修改 main、不合并本次新 PR；最终提交以该新 PR 实际 HEAD 为准。[本轮状态、审计和验证](../sync/POST_PR12_STATUS_SYNC_20261017.md)。
- **三个对象分别记录：** PR #11/#12 已合并；36张批量图片全部 `user_confirmed_final`；两次归档交付的人工验收仍 `not_reviewed`，评审人/时刻/证据保持空，不推断独立人工审查。另两张首页/三联规范原图同时保留，共38张，原图、索引、来源清单和已有产品决策不改写。
- APP-DEC-01～06 仍 `pending_user_approval`，十四项风险门禁仍 open。不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发，不新增 UI、不改图片，不构建、迁移、部署或替换外部 ChatGPT 附件。完成本次修正后停止，等待负责人审查。

<!-- POST_PR12_CURRENT_END -->

**以下为 PR #12 合并前及更早时点的历史记录，原始正文完整保留。旧“PR #12 未合并/保持 Draft/不得合并 PR #12”及“等待负责人审查 PR #12”仅约束当时任务，不再是当前执行指令；当前已合并事实与本次新 PR 的待审边界以上节为准。图片最终确认与归档人验继续独立，不用历史待确认文字回退36图。**

---

# 2026-10-17｜两次 UI 归档已在 PR #12 协调保留

PR #11 已合并到 main `06ac761c3df32dac52b62e9958427d4878e2cbdf`，本分支已整合该基准。36张批量原图全部保持 **user_confirmed_final**，见 [逐图索引](references/UI_REFERENCE_INDEX.md) 与 [清单](references/UI_REFERENCE_MANIFEST.json)；先前首页与三联规范图也同时保留，见 [来源登记](references/README.md) 和 [sources.json](references/sources.json)。合计38张原图，两个归档集合无字节相同重复，不删除相似页面。

下方两次归档的新增说明及原文字规范均完整保留。旧未合并和待确认措辞按各自原时点阅读，不回退36图的最终确认；文字规范技术细化、素材许可、业务实现和归档交付人工验收分别处理。本次只同步文档与原图，PR #12 仍 Draft / 未合并，人工验收 not_reviewed；不启动 M0-03A、完整 M0-03 或 Flutter 开发。详见 [同步报告](../sync/PR12_UI_ARCHIVE_RECONCILIATION_20261017.md)。

---

# 2026-10-17｜本批36张 UI 参考图已由用户最终确认

本次 `picture.zip` 的全部36张图片均登记为 **`user_confirmed_final`**，完整编号、页面/交互状态、尺寸、SHA-256及原图链接见 [UI_REFERENCE_INDEX.md](references/UI_REFERENCE_INDEX.md) 与 [机器清单](references/UI_REFERENCE_MANIFEST.json)。来源为用户本次明确指令，正式登记见 [UI-REF-FINAL-20261017](../../DECISION_LOG.md)。不同截图与状态全部保留，不标记为历史稿、废弃稿或待确认设计。

下方原有“初稿/待最终确认”等文字保留其原时点语境，不覆盖本批36张参考图的最终确认。文字规范中的技术细化、具体实现与素材许可不等于图片确认状态；本包没有提供独立插画/图标/字体素材，许可仍未核实。图中元素和示例参数不作为额外实施授权，不启动 M0-03A/完整 M0-03，不生成新图片或 Flutter 代码；归档交付 Draft PR 的人工审查另行等待负责人。

---

# 2026-10-17｜用户 UI 原图归档（独立 Draft PR 待审）

用户本次提供并授权原样归档 [首页原图](references/homepage-v2.png) 与 [三联 UI 原图](references/ui-three-panel-v1.png)；原文件名、来源、SHA-256、版本标签和未知信息见 [参考图来源登记](references/README.md) 与 [机器清单](references/sources.json)。本次归档交付人工验收 `not_reviewed`，未合并；不启动完整 M0-03。

版本标签不证明历史确认文件的字节同一性；具体视觉基准、普通装饰素材边界及素材/字体权利证据仍待核。下方初稿状态和历史“用户确认”文字按其原时点保留，本次不重新批准详细 UI、发布表单或图中任何业务参数，不关闭风险。当前 Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发；原小程序实施文字按历史基线阅读。

---

# 校园信息广场 V1.0 UI 设计规范

**状态：视觉规范初稿，待最终确认**

**视觉基准：用户确认的第二版手绘校园信息广场首页**

## 1. 整体设计原则

- 风格：奶油手绘、温暖治愈、年轻可爱、校园社区。
- 背景：奶油白与浅杏色为主，适当加入柔和橙、浅蓝、嫩绿。
- 描边：深棕色、圆润、略带手绘感。
- 卡片：大圆角、轻描边、柔和阴影。
- 插画：简笔画兔子、教学楼、树木、小花、快递、汽车等。
- 目标：兼顾视觉辨识度、信息可读性、触摸操作和真实开发成本。

插画不能妨碍重要信息的阅读，也不能代替真实交互组件。

## 2. 设计令牌

| 属性      | 推荐规范           |
| ------- | -------------- |
| 页面背景    | #FFF9EF        |
| 卡片背景    | #FFFEFA        |
| 主色      | #FF986B        |
| 主色浅背景   | #FFE4D0        |
| 深色文字与描边 | #4B3027        |
| 次级文字    | #756C68        |
| 浅蓝辅助色   | #DDF1FC        |
| 嫩绿辅助色   | #E0F1C9        |
| 卡片边框    | 浅棕色，约 1–1.5px  |
| 卡片圆角    | 16–20px        |
| 主按钮圆角   | 16–24px        |
| 页面两侧留白  | 约 12–16px      |
| 组件间距    | 以 4px 为基础的间距体系 |

颜色需要通过对比度检查；价格等强调内容可以使用更深的橙红色，不能只依靠浅橙色表达重要信息。

## 3. 字体与文字

- 主体使用系统中文字体，确保微信小程序跨设备兼容。
- 欢迎区标题可使用授权的可爱手写字或独立图片素材。
- 页面重要标题：18–22px，半粗或粗体。
- 卡片标题：16–18px，半粗。
- 正文：14–16px。
- 辅助信息：12–14px，保证可读性。
- 价格可以单独放大，但避免影响布局。
- 适配系统字体缩放，不把业务文字烘焙进大面积背景图片。

## 4. 插画与图标系统

保留黄色卫衣白色小兔子的整体形象和配色。

兔子主要用于顶部欢迎横幅、空状态和少量成功反馈插画，不开发独立吉祥物交互系统。

其他图标采用统一的深棕色圆润手绘描边，配合少量柔和色彩填充。

开发时应优先准备独立 PNG、SVG 或可授权使用的图形资源，而不是将整张 UI 截图切成页面背景。

## 5. 底部导航

固定五个入口：

**广场｜关注｜发布｜消息｜我的**

- 广场：当前首页。
- 关注：关注用户及其公开信息流。
- 发布：中间突出的橙色圆角按钮，打开七大分类选择面板。
- 消息：私信及通知，可显示未读标记。
- 我的：个人资料、帖子、收藏、认证及设置。

支持手机底部安全区域。若采用自定义 TabBar，必须检查不同机型上的触摸区域和页面跳转。

## 6. 广场首页布局

从上到下依次为：

1. 校园欢迎插画横幅
2. 搜索框
3. 可折叠的平台公告
4. 失物招领、活动报名两个快捷入口
5. 综合及七大分类的横向滚动标签
6. 单列综合帖子信息流
7. 固定底部导航

顶部欢迎横幅适度控制高度，让用户尽快进入信息流。

删除顶部重复的消息快捷入口，消息统一通过底部导航进入。

校园公告区应区别“平台公告”和有可靠来源的校园信息，不能暗示平台代表学校官方。

## 7. 七个固定一级分类

1. 校园跑腿
2. 闲置交易
3. 拼车出行
4. 代购拼单
5. 搭子组队
6. 其他求助
7. 校园生活

「综合」是信息流筛选项，不是第八个分类。

失物招领属于「其他求助」，活动报名属于「搭子组队」，二者可以有独立快捷入口。

分类标签应横向滚动，不强制挤在同一行。

## 8. 帖子卡片组件

所有帖子卡片共享统一外层规范：

- 奶油白背景
- 浅棕色描边
- 大圆角
- 分类标签
- 标题与发布时间
- 主要信息
- 分类对应的操作按钮

内部根据帖子分类动态调整。

**校园跑腿**

- 显示起点、终点、截止时间、报酬。
- 使用快递等轻量插画。
- 操作按钮：“我能帮忙”。
- 点击后表示提交意向，不代表订单自动成立；最终由发布者确认。

**闲置交易**

- 商品照片、标题、价格、成色标签、位置。
- 图片是视觉重点，价格突出。
- 不显示虚假的交易担保或平台支付功能。

**拼车出行**

- 起点、终点、出发时间、可载人数和剩余名额。
- 使用可爱汽车插画。
- 操作按钮：“联系TA”。

其他分类也应具有对应信息结构，不能机械复用跑腿卡片。

## 9. 交互规范

- 点击：轻微缩放或颜色反馈。
- 点赞：简洁的爱心动效。
- 页面切换：柔和、短时的过渡效果。
- 加载：使用与卡片形状匹配的骨架屏。
- 空状态：使用温暖简笔画插画和明确操作建议。
- 网络错误：显示失败原因与重试入口。
- 动画应尊重用户减少动态效果的设置。

## 10. 深色主题及适配

- 支持跟随系统、始终浅色、始终深色。
- 深色模式保持柔和、温暖的产品气质，而不是简单地整体反色。
- 适配 iOS、Android、不同微信基础库与屏幕尺寸。
- 所有重要交互、数据内容与安全提示必须使用真实组件实现。
- 支持键盘、辅助阅读以及合理的触摸目标尺寸。

## 11. Codex 实现要求

1. 提取统一的颜色、字体、间距、边框和圆角变量。
2. 将分类标签、按钮、帖子卡片、公告栏、底部导航等实现为可复用组件。
3. 插画与动态业务内容分离。
4. 优先实现真实微信小程序布局，不使用整页截图充当界面。
5. 业务接口和页面逻辑分离。
6. 组件可处理加载、空状态、失败和无权限情况。
7. UI 改动应通过真实运行或可复现预览进行验收。
8. 不擅自调整冻结的 V1.0 功能范围。

## 12. 后续设计页顺序

1. 广场首页定稿
2. 发布分类选择及动态发布表单
3. 各分类帖子详情
4. 登录与学生认证
5. 消息中心与聊天
6. 我的与个人主页
7. 关注页
8. 失物招领、活动报名及其相关界面

管理后台另采用更强调效率与清晰度的 Web UI，不必照搬小程序中的全部可爱插画风格。


---

## 来源：docs/design/UI_AND_INTERACTION.md

# 校园信息广场 UI与交互规范

落实 D029至D042，安全和范围以PRD及D059/D098为准。可爱、清新、活泼的社交风格，五栏广场/关注/发布/消息/我的；不设计专属吉祥物。主题跟随系统并允许手动切换。

## 页面结构

广场顶部为搜索、分类切换和可折叠公告；综合首页单列信息流，适合图片展示的分类双列；卡片按分类显示关键时间、地点、价格和状态。关注页展示关注动态及列表，匿名帖子不得通过关注动态泄露作者。

中央发布入口打开分类面板，随后进入分类表单；固定七主类，不加自定义帖子标签。失物招领是其他求助分类下的专区。详情按分类展示内容和必要操作。消息中心提供分类入口和聊天列表；我的页面采用社交资料及功能管理分区。

## 隐私与异常状态

匿名作者使用匿名展示信息，无真实头像昵称或主页入口；本人在匿名帖下回复保持匿名作者标识，其他用户正常评论。点击联系发布者进入帖子绑定匿名会话。组件只能使用服务端已过滤DTO，不能在客户端保留真实字段后只做视觉隐藏。

页面必须定义加载、空结果、审核中、完成、到期、删除、权限不足、会话失效、网络异常和重试结果。错误提示不暴露内部账号、认证状态细节或技术堆栈。重试写入复用幂等标识，不能增加离线草稿或复杂离线发布队列。

## 体验检查

颜色、字体、留白、圆角、图标和主题token在M0形成统一规范；未从原对话冻结具体色号或尺寸，不把原UI卡片视觉示例当最终图稿。文字可读、触控目标易操作、状态不只靠颜色区分；微动效保持轻量并在低性能设备降级。

新用户欢迎与渐进引导不能遮挡基础浏览或反复要求非必要授权。图片上传、认证资料、位置和订阅提醒等在对应场景说明用途；不能把拒绝可选授权显示为账号故障。高级主页背景装饰和复杂聊天互动进入P2，首版保留必要资料、基础社交及隐私设置。


---

## 来源：docs/design/PUBLISH_FORM_COMMON_SPEC.md

# 校园信息广场 V1.0 · 发布表单公共规范

**状态：设计初稿，待确认**

## 公共字段

- 分类：必选，固定七个一级分类。
- 标题：除校园生活外原则上必填。
- 正文：必须提供足够的有效内容。
- 图片：按分类决定必填或选填，建议最多 9 张；首版不支持视频、语音。
- 匿名发布：七个分类全部支持，默认关闭。
- 校园地点：按业务需要选择预设地点或输入自定义地点。
- 截止时间：仅适用于存在时效要求的帖子。
- 联系方式：优先使用站内私信，不强制公开手机号或微信号。

## 发布流程

1. 点击底部发布按钮。
2. 从弹窗中选择七大分类之一。
3. 进入该分类专属表单。
4. 填写内容并选择是否匿名。
5. 前端校验必要字段。
6. 提交至 FastAPI 后端，再进行身份、权限、数据及安全校验。
7. 根据内容审核结果进入已发布、待审核或未通过等状态。
8. 发布成功后进入帖子详情页面；待审核时明确告知用户当前状态。

## 重要业务规则

- 微信登录但未完成校园认证的用户不能发布帖子。
- 平台不提供在线收付款；报酬、商品价格及费用分摊只是信息字段。
- 点击“我能帮忙”只表示提交帮助意向，是否选定由发布者确认。
- 匿名帖子不得向普通用户暴露真实身份，私信也要保持匿名身份隔离。
- 提交请求需有幂等保护，防止网络重试造成重复发帖。
- 支持编辑和删除已发布帖子，但第一版不增加草稿箱及重新上架功能。
- 有截止时间的帖子按约定自动过期；支持发布者主动标记完成。
- 不增加紧急标签、付费置顶或发布优先级。
- 失物招领属于“其他求助”；活动报名属于“搭子组队”。
- 失物认领不应公开全部可用于冒领的核实细节。
- 活动人数和报名审批状态由服务端校验，不依赖前端计算。

## UI 要求

继续使用已确认的奶油手绘风格：深棕色描边、柔和橙色按钮、浅色圆角表单、适量手绘插画和统一字段图标。

表单内容必须可以纵向滚动，底部发布按钮需适配安全区域。禁用状态、必填错误、提交中、审核中以及网络失败均需要相应界面反馈。


---

## 来源：docs/testing/TEST_PLAN.md

# 校园信息广场 测试与验收计划

状态：测试设计已整理，产品测试尚未执行。本文件落实 D067、D077、D089、D093；以下用例没有通过记录，不能填充虚构指标。

## 分层与证据

单元测试覆盖状态转换、鉴权、字段验证、匿名DTO、幂等与错误分支；接口测试覆盖REST及WebSocket契约；数据库测试在独立临时库验证迁移、约束、事务和并发；前端组件测试覆盖页面状态及隐私渲染；端到端测试贯通用户与后台；回归测试绑定缺陷和版本。微信登录、订阅、安全审核适配器可在本地模拟，但模拟成功不能替代真实平台联调。

测试记录必须包含用例ID、关联D编号与TASK编号、版本或提交、环境、配置、前置数据、步骤、预期、实际、日志或截图、执行时间、负责人和结论。状态使用not_run、passed、failed、blocked、skipped；skipped必须说明原因。人工审核人及批准记录在实际发生前保持空，不由Codex代填。

## 首版关键用例

|用例|前置与动作|期望|设计与阶段|
|---|---|---|---|
|T-AUTH-01|未认证用户直接请求发帖、评论、私信接口|后端拒绝，无副作用；浏览按可见性正常|D004 D010 M1|
|T-AUTH-02|不同用户读取同一认证申请，撤销或封禁后复用旧令牌|仅本人或授权审核员可读；旧会话失效|D084 D086 M1|
|T-ANON-01|匿名帖出现在首页、搜索、详情、分享、公开主页、通知和关注流|没有真实作者ID、头像、昵称、主页跳转或可关联的外部字段|D011 D043 M2 M3|
|T-ANON-02|点击匿名帖联系发布者，作者回复并离线同步|进入帖子绑定匿名会话；列表与消息保持匿名；无越权查询|D017 D063 M3|
|T-ANON-03|匿名作者在自己的帖子下回复，其他用户发表评论|作者继续匿名；未选的全员匿名评论功能不出现|D024 M3|
|T-ADMIN-01|普通运营管理员查询匿名关联、认证材料、任意私信|拒绝；授权敏感查询须有任务、理由和审计|D084 D085 M1 M5|
|T-POST-01|合法发布、审核中、编辑后待复核、到期和手动完成|状态一致；未审核内容不进入活跃流；关闭帖子退出活跃流|D007 D012 D028 M2|
|T-FILE-01|伪造扩展名、未审核文件、他人认证附件、带GPS元数据图片|校验真实格式；隔离审核；私有附件拒绝越权；去除隐私元数据|D081 M2 M5|
|T-MSG-01|服务器已收消息后ACK丢失，客户端重发同一发送标识|只存一条；重连可补齐；不会重复通知|D063 D088 M3|
|T-MSG-02|拉黑、陌生人请求未接受、会话成员越权、到期会话|按联系策略拒绝；不泄露对方隐私设置|D017 D047 M3|
|T-SOCIAL-01|不同账号读取收藏、关注与点赞记录，公开隐私切换|按本人权限与可见性返回；匿名作者不被社交关联暴露|D015 D043 M3|
|T-EVENT-01|两个用户争抢最后报名名额，重复报名与审核重放|不超容量；每人一条有效报名；审批幂等|D050 D051 M4|
|T-LOST-01|寻物认领完成和重复操作，公开展示核验信息|认领状态一致；不暴露完整证件或关键私有核验资料|D049 M4|
|T-GOV-01|举报、处罚、申诉复核及后台权限变更|有状态与审计；违规处理不绕过审批|D046 D084 M4|
|T-DELETE-01|注销选择删除或去身份化保留，恢复旧备份|尊重选择；清理身份关联；恢复后执行删除重放与访问限制|D044 D065 D082 M5|
|T-OPS-01|密钥扫描、隔离三环境、备份恢复、告警与回滚演练|各项有实际结果；数据库兼容性单独验证；无真实密钥输出|D064至D066 D073 D076 D080 M5|
|T-DEVICE-01|不同设备、微信版本、主题及弱网执行核心路径|可读可操作；错误和重试明确；无离线草稿扩范围|D041 D088 D089 M5|
|T-RELEASE-01|缺少平台审核证据或存在阻断级问题时申请发布|门禁阻断；自动报告不能替代人工批准|D093 D094 M5 M6|

## 性能与容量

M0制定性能预算和最低支持设备基线，M5按真实数据完成API延迟分布、错误率、首页加载、聊天延迟、连接数、数据库连接池、队列积压、活动并发与存储容量报告。记录数据规模、场景、并发、硬件、网络、运行时间和重复次数。源对话未冻结覆盖率百分比、P95毫秒、RPO/RTO或保留天数；这些参数保持待确定，不能从UI示例抽取。

## 验收约束

本表是首版风险用例清单，不替代每项业务的详细用例，也不证明100项设计已实现。P2功能未实现时记录planned，不能用“未测试但符合设计”标成passed。实际发布须由D093的版本报告及D094的合规证据共同支持。


---

## 来源：docs/decisions/CHANGE_CONTROL.md

# CHANGE_CONTROL.md

版本：V1.0；依据 D092、D100 的冻结与受控变更，以及 D072 高风险权限、D074–D076 安全发布、D080 迁移和 D093 上线批准。当前无变更申请、审批或实施记录。

## 变更原则

Codex 可按规范细化非关键技术细节；改变核心需求、首版 P0/P1/P2、匿名隐私、审批权限、数据处理或里程碑须分析影响并取得用户批准。保留旧基线、来源、决策理由及批准记录。不能以“优化”“修复”“自动化”规避审批。

安全修复可自动建立独立分支和 PR、运行回归测试；人工审核通过后合并，生产发布另行审批（D074）。临时保护与自动回退只有预先批准规则有效（D075–D076）。生产数据库删除、破坏性迁移和敏感权限变更按 D072、D080 单独明确批准。

## 变更单

- 变更 ID／申请日期／申请人：待填写。
- 当前基线／来源证据：待填写。
- 关联 D/REQ／Issue／PR：待填写。
- 触发问题及证据：待填写。
- 原行为／新行为：分别描述可观察结果。
- P0/P1/P2 影响：首版增加、延期、后续调整分别说明。
- 影响文档与模块：PRD、架构、数据库、API、UI、安全、测试、部署、任务和阶段。
- 匿名隐私：身份关联、公开输出、会话、材料、日志、留存和注销影响。
- 权限审批：访问能力、对象、授权任务、操作复核和审计变化。
- 数据迁移：兼容、备份、隔离预演、验证、恢复和破坏性操作。
- 测试验收：环境、场景、预期、证据与人工验收。
- 发布回退：功能开关、小程序机制、兼容应用回退、数据库恢复及授权边界。
- 风险、成本、依赖及替代方案：待填写。
- 审批状态：待审批／批准／驳回／撤回。
- 用户批准内容、时间与证据：未提供保持空白。
- 实施结果、测试、人工验收和版本：实施后如实填写。
- 更新记录：基线索引、矩阵、进度、CHANGELOG及关联任务。

## 流程与停止条件

登记 → 来源及优先级核对 → 影响分析与候选方案 → 用户审批 → 按批准范围实施 → 测试及必要人工验收 → 基线和追踪同步。

批准之前可形成可审材料，不把候选方案当作批准基线。存在匿名泄露、越权、破坏性操作未批准、阻断测试失败或上线条件缺失时，暂停受影响执行并保留问题。未审批、未实施、未测试和未部署分别记录，不能用一个“完成”字段覆盖。

## 审批边界对照

| 事项 | 必要批准 |
| --- | --- |
| 核心需求／隐私／优先级变化 | 用户批准（D092、D100） |
| 正式部署／真实学生数据删除／破坏性迁移／敏感权限／生产资源删除 | 用户明确批准（D072、D080） |
| 安全修复 PR 合并 | 人工代码审核及测试（D074） |
| 自动临时防护或兼容应用回退 | 预先批准具体规则，重大操作仍人工批准（D075–D076） |
| 最终正式上线 | 质量与合规门禁满足后用户最终批准（D093–D094） |

审批记录缺失时不补造姓名、时间或结论。既定制度不代表任何具体操作已经被批准。

## 当前批准登记补充：SC-01～SC-06（2026-10-16记录）

本节更新开头“当前无审批记录”的历史时点描述。用户已明确批准M0-02六组产品子范围，本次授权登记与文档验证；原D选择/来源保留，不修改上方流程或审批边界。原批准时间/独立URL未知保持null，记录时间不冒充批准时间；依据为当前用户指令对ChatGPT“全部同意”的明确转述及六组规则完整重述。

本地受控记录：[CR-M0-02-SCOPE-20261016](../reviews/M0-02/SCOPE_APPROVAL_CHANGE.md)、[批准来源](../reviews/M0-02/evidence/scope_approval_record.json)、[六组规则及映射](../reviews/M0-02/SCOPE_DECISION_REGISTER.md)。产品scope approved不等于M0-02最终人工验收、PR合并、M0-03启动或部署；这些授权仍未给出。当前业务实现not_started/验证not_run，M0-02人工验收not_reviewed。


## 未内嵌的原始证据

逐条原始对话证据见 docs/requirements/SOURCE_EVIDENCE.md；不要凭本快照编造缺失内容。
