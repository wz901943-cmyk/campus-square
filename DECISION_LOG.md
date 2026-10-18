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
