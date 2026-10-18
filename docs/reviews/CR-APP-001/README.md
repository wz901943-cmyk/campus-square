# 2026-10-18｜APP-DEC-05 仅构建资源方向确认

只登记已确认资源方向；CR-APP-001既有迁移接受不重评，APP-DEC-05总体和其他待决保持，本轮Draft PR待人工验收，不合并。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。** [当前登记](IOS_CLOUD_BUILD/README.md)。本轮仅Draft文档PR待人工验收，不合并、不启动开发/云构建/签名或采购。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-17｜PR #9 合并后状态入口

PR #9 已于北京时间 2026-10-17 09:53:49 合并；本轮核验 main 为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`。最新事实与本轮 Draft 文档交付边界见 [独立同步记录](../../sync/POST_PR9_STATUS_SYNC_20261017.md)。

**下方 PR #8/更早的“当前”、旧 main、Open / Draft / 未合并和待审说明仅描述原时点；原正文、历史检查和评估结论保留。本轮未批准 APP-DEC-01～06、未关闭 14 项风险门禁、未启动 M0-03 或客户端开发。文档验证不代表业务/真机/性能/部署/上架通过。**

# 2026-10-17｜PR #8 后当前状态

本轮核验 main **`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6/#7/#8 均已合并，对应提交与来源见[全局审查记录](POST_PR8_STATE_AUDIT.md)。**CR-APP-001 迁移影响评估项目方接受状态为 accepted**，负责人明确授权的 PR #6 合并已完成；GitHub 原生 APPROVE review 因作者不能自批而未创建，不声称独立 reviewer approval。

Flutter + Dart 首期 Android 与 iOS；HarmonyOS 后续第三客户端适配、当前不开发。M0-02 accepted / PR #5 merged；APP-DEC-01～06 全部 pending_user_approval，SC-04 小程序码替代未批，14 项 B01–B07/R08–R14 门禁仍 open；产品/优先级/架构合同不变。本轮仅独立 Draft 文档 PR 待审，人工验收 not_reviewed，不合并/不改 Ready/不启动 M0-03；文档合并不证明业务、Flutter 构建、真机/性能或部署通过。

**以下为本文件原登记及设计/评估正文：旧“当前”、Open/Draft/未合并、评估 not_reviewed、旧 main/当前任务或“本 PR 待审”按各原时点保留。既定 APP-DEC-07 平台约束仍有效；历史机器台账只证明原事件，当前状态另见上述全局记录，不改写旧证据。**

# APP-DEC-07｜本次平台规划补充（2026-10-17 登记）

项目负责人于 2026-10-16 正式确认 **Flutter 为 V1.0 Android + iOS 首期主客户端技术；HarmonyOS 为后续第三客户端适配目标，当前不开发且不属于首期实施范围**。后续启动须另建实施任务、技术评估、测试及人工验收。本次不改变 Android/iOS 既有迁移结论、D001–D100、P/M 或 APP-DEC-01～06 的 pending_user_approval；不启动 M0-03、不合并 PR #6、不进行人工验收。

正式记录见 [APP-DEC-07](HARMONYOS_DECISION.md)、[批准来源](evidence/harmonyos/decision_record.json)与[本次验证](HARMONYOS_VALIDATION.md)。本次仅追加登记；下方 reconcile 和初始 Android/iOS 评估按原时点保留，不重新执行或改写。

# 当前整合说明：CR-APP-001-RECONCILE

**当前M0-02 accepted / PR #5 merged，SC-01～SC-06 approved，35条稳定子REQ，原14候选11 P1、3 P2、0 pending。** 已确认Flutter + Dart / Android + iOS方向；FastAPI、Vue 3及既定业务/UI保留。APP-DEC-01～06仍pending_user_approval，尤其小程序码替代未批准。CR评估自身人工验收仍not_reviewed，PR #6仍Open/Draft/未合并。

本轮main为`428dd210df0db06ce7f272b3194b8dfb66925d88`，旧PR #6起点`09f32148f396d763fb0762848127c94164709c23`；当前来源、合并/冲突、验证及未做项见[整合报告](RECONCILE_REPORT.md)，待决见[当前台账](PENDING_DECISIONS.md)，新增Apple ICP与条件性Google Play目标API资料见[官方补充](OFFICIAL_SOURCE_UPDATE.md)。旧证据JSON保持原字节，仅作为原时点事件；本轮当前任务记录为[evidence/reconcile/task_record.json](evidence/reconcile/task_record.json)。

---

以下为09f32148初始评估原文的历史快照。其“PR #5 open/未合并、M0-02未最终验收、main未含PR #5、未导入”等现在已过时；旧16/16和旧来源满足状态不冒充本轮结果，具体建议仍需相应APP-DEC批准。

# CR-APP-001｜微信小程序转 Flutter 独立 App 平台迁移影响评估

登记日期：2026-10-16（Asia/Shanghai）。性质：独立文档任务；平台方向已由用户确认，实施方案与人工验收待审。

## 结论与边界

目标客户端确定为 **Flutter + Dart，支持 Android 与 iOS**。FastAPI、Vue 3 管理后台、PostgreSQL、Redis、对象存储和模块化 Monorepo 可延续其职责；七大分类、五栏导航、奶油手绘 UI、黄色卫衣白兔局部插画和 M0–M6 治理保留。这里的复用是需求、架构职责和规范复用；main 仍为文档基线，没有可证明已实现、可直接移植的业务代码。

迁移不能只替换技术名称。账号身份提供方、通知通道、图片选择、系统权限、链接唤起、分享物料、客户端会话安全、商店签名与发布机制均需重审。D062 的客户端选型改变；D068 的 Monorepo 原则保留，目录、Dart 工具链、双平台构建与 CI 需要修改。正式上线仍被资质、隐私、内容治理、真实设备验证及用户批准门禁阻断。

本次不编写业务代码、不创建 Flutter 工程、不安装 SDK、不创建云资源或开发者账号、不合并 PR #5、不直接修改 main，不改变原始 D001–D100、五 Word 或历史审查字节。新文件和活动入口追加层提出可审查的变更；后续需单独授权。

## 仓库事实与审批证据

- 实时 GitHub main：`9d58836f5fc08e9040b6cb9fa86cccec72de55bc`，PR #4 合并提交；不是根据本地旧 origin/HEAD 推断。远端还列出 M0-01、M0-02、知识整理、来源同步分支，见[启动快照](evidence/repository_snapshot.json)。
- [PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5) 为 open / draft / merged=false；HEAD `a6f191f6d7f752a6fdca531bd63e4c36f305d6fd`。API 审核列表与 issue 评论列表均为空。open PR 的 merge_commit_sha 是测试合并结果，不能认定已合并。
- 用户当前明确说明此前 M0-02 候选范围全部同意；在 PR #5 精确 HEAD 读取的[批准原记录](https://github.com/wz901943-cmyk/campus-square/blob/a6f191f6d7f752a6fdca531bd63e4c36f305d6fd/docs/reviews/M0-02/evidence/scope_approval_record.json)登记 SC-01～SC-06 approved，14候选为11 P1 / 3 P2、0 pending。原外部聊天未独立获取，原批准日期、时间、独立 URL 仍 null。当前再确认不需要重复索取这六组批准。
- M0-02 **产品范围批准**与**任务最终人工验收**分开；现有证据仍为 human_acceptance_status=not_reviewed。main 尚不含 PR #5 的批准文档；本分支只引用固定提交及批准证据副本，不导入其56个文件或提交。
- M0-01 验收通过在 PR #5 后续进度中有用户转述记录；本轮不制造独立验收评论。PR #4 已合并不作为其人工验收的替代证据。M0整体未验收。
- 独立目录 `D:/suyin/cr-app-001`，分支 `docs/cr-app-001-flutter-impact`，以 main 为单一父基线。原 M0-01、M0-02 与同步工作区只读；`D:/Projects/campus-square` status 被拒绝，不能声称其内容前后一致，且未写入。

## 按 CR_TEMPLATE 登记

| 项目 | 记录 |
|---|---|
| 提出人 / 日期 | current_user；2026-10-16为本轮登记日期，原平台决定精确时刻未知 |
| 原冻结行为 | 微信原生小程序 + FastAPI + Vue 3；微信登录、订阅提醒、卡片/小程序码/海报 |
| 新方向与原因 | 用户指定 Flutter + Dart 独立 Android/iOS App；保留既定产品与治理，原因不扩写为已核实商业收益 |
| 受影响 D/REQ、M/P | 见[100项逐条矩阵](DECISION_IMPACT_MATRIX.md)；重点 D004/009/020/054/062/068/076/081/083/086/087/089/094；P0不下调，P2不进入首版 |
| 备选方案 | Flutter方向已定；原小程序仅作影响比较基线，不重新表决平台。App登录、推送、分享的具体备选见架构与待决项 |
| 匿名/隐私/安全/API/数据/UI影响 | 见[架构及依赖](ARCHITECTURE_AND_DEPENDENCIES.md)、[风险合规](RISK_AND_COMPLIANCE.md)及[性能验收建议](UI_PERFORMANCE_ACCEPTANCE.md) |
| 数据迁移与回滚 | main无业务数据；不假设需迁移现有用户。未来身份绑定/设备令牌等变更先设计兼容、备份、隔离预演及恢复，禁止按相同昵称/手机号自动合并账号 |
| 测试与验收计划 | 六层业务测试仍按后续阶段；本次只运行真实文档/来源/知识检查，见[验证报告](VALIDATION_REPORT.md) |
| 关联PR | 独立[Draft PR #6](https://github.com/wz901943-cmyk/campus-square/pull/6)，内容提交f491cce114914e7f348ff9295f91baccabd19f5d；随后补交接证据，最终HEAD由PR回读。PR #5为只读依赖，非本CR交付PR |
| 用户明确决定 | Flutter + Dart / Android + iOS方向 approved；不代表本评估验收、具体登录/分享方案批准或上线资格 |
| 实际执行 | 影响评估、官方来源核验、文档与证据；业务实现not_started，部署not_run，人工验收not_reviewed |

## 阅读与文件清单

1. [100项逐条矩阵](DECISION_IMPACT_MATRIX.md)：每个 D 的原选择、来源、P/M、分类、迁移影响与后续验收。
2. [新旧架构与迁移依赖图](ARCHITECTURE_AND_DEPENDENCIES.md)：登录、认证、通知、文件、私信、匿名、分享与链接。
3. [风险、官方要求及未核实项](RISK_AND_COMPLIANCE.md)：官方规则不等于本产品已满足。
4. [UI性能验收建议](UI_PERFORMANCE_ACCEPTANCE.md)：60 FPS、真机Profile、低端机、图片列表、减少动态效果。
5. [M0–M6与文档变更建议](MILESTONE_AND_DOCUMENT_PLAN.md)：每项M0依赖及未获启动的下一步。
6. [真实验证记录](VALIDATION_REPORT.md)与 evidence 下的输入哈希、批准、官方来源、逐D追踪、命令和状态；[任务记录](evidence/task_record.json)。

## 需要用户人工确认的决定

| ID | 待确认内容 | 建议及影响 |
|---|---|---|
| APP-DEC-01 | 主账号登录：自有手机号验证码、微信移动应用登录或并列登录；iOS等价登录方案 | 倾向可独立使用的账号体系，将登录身份与学生/校友认证分开；仍须核对实名要求、短信主体成本、Apple 4.8适用性。未批准具体渠道 |
| APP-DEC-02 | SC-04的“小程序码”如何替换；是否保留微信特定卡片 | 建议保留P1卡片/二维码/海报三类传播目的，二维码改为受控HTTPS落地链接；这不是已批准替代，不能把普通二维码验收为小程序码 |
| APP-DEC-03 | 首发地域、运营主体及Android渠道、iOS分发方式 | 中国大陆运营作为本次条件分析场景；实际地域、个人/组织主体、华为/小米/OPPO/vivo/应用宝/Google Play等渠道未选，逐渠道核验后定 |
| APP-DEC-04 | 推送供应商与覆盖/隐私/费用；无Google服务设备的兜底 | APNs + 合适Android厂商/聚合通道候选；站内中心与恢复补拉必保留，不承诺FCM或后台常驻在所有校园手机可用 |
| APP-DEC-05 | 最低OS/真机清单、macOS构建来源、性能预算与减少动态效果规则 | 建议采纳本文60 FPS基础目标与测试口径；具体P95、内存、启动/上传时延等门槛需预算后确认，不伪造实测 |
| APP-DEC-06 | Apple匿名聊天风险的处理与SC-04受影响文档签署顺序 | 先准备现有校园认证、按帖联系、非随机匹配和治理边界的真实审查材料；不可自行删除匿名能力或保证过审。需要改变匿名核心需求则另行CR |

停止点：用户审查独立PR与本评估；M0-02最终验收、CR评估验收、PR合并、后续任务授权、正式发布批准分别记录。没有进入M0-03或其他后续阶段。
