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

# 校园信息广场（campus-square）

本项目是服务“本校”在校学生与经认证校友的独立运营微信小程序。首轮D001–D100冻结为V1.0，首版仅交付P0/P1，P2后续；不暗示学校授权，不经手交易资金。

**私有GitHub仓库已经存在。** [PR #1](https://github.com/wz901943-cmyk/campus-square/pull/1)和 [PR #3](https://github.com/wz901943-cmyk/campus-square/pull/3)已合并。用户于2026-10-15明确验收M0-00审查材料，并[单独授权M0-01](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。本轮仅交付[基线、来源与追踪登记](docs/reviews/M0-01/BASELINE_SOURCE_REGISTER.md)，其人工验收仍待进行；M0整体未通过，M0-02以后及M1–M6未启动，无业务实现、业务测试或上线通过结论。

## 新会话读取顺序

以当前克隆或worktree的Git根目录为工作目录，依次阅读 [AGENTS](AGENTS.md)、[项目背景](PROJECT_CONTEXT.md)、[决策日志](DECISION_LOG.md)、[实际进度](PROJECT_PROGRESS.md)、[交接](HANDOFF.md)，再读当前任务需求、设计、Issue/PR、测试和验收条件。核对分支、HEAD与未提交修改；待合并资料不能当作main已生效内容。

ChatGPT使用 [项目指令](CHATGPT_PROJECT_INSTRUCTIONS.md)和 [静态知识快照](CHATGPT_KNOWLEDGE_PACK.md)，必须结合当前GitHub版本；Codex使用 [新会话入口](prompts/CODEX_NEW_SESSION.md)。模板和文件存在不授予后续开发权限。

## 当前仓库结构

| 路径 | 用途 |
| --- | --- |
| 根目录AGENTS、PROJECT_CONTEXT、DECISION_LOG、PROJECT_PROGRESS、HANDOFF、SYNC_POLICY | 工程约束、共享背景、决策、实际进度、交接和同步规则 |
| [docs/PRD.md](docs/PRD.md)、架构、数据库、工程规范及阶段计划 | V1.0持续维护的需求和工程文档 |
| [docs/requirements/](docs/requirements/) | 100项决策、原始来源、范围和待核实项 |
| [docs/design/](docs/design/) | 已确认UI方向；详细视觉规范和发布表单公共规范仍有待确认细节 |
| [docs/reviews/M0-00/](docs/reviews/M0-00/) | 三份历史审查文件和五个证据文件，保留原文 |
| [docs/reviews/M0-01/](docs/reviews/M0-01/) | 来源版本、需求追踪、冲突、状态规则及本轮真实验证 |
| [docs/original_word/](docs/original_word/) | 五份未改写的V1.0 Word原件 |
| [docs/archive/](docs/archive/) | 原资料包清单和导入路径说明；原清单不代表当前工作树 |
| [docs/sync/PR3_MANAGEMENT_INTEGRATION.md](docs/sync/PR3_MANAGEMENT_INTEGRATION.md) | 本次整合理由、来源差异、哈希语义和检查证据 |
| [docs/tasks/](docs/tasks/)、[docs/testing/](docs/testing/)、[docs/deployment/](docs/deployment/) | 任务、测试设计及上线门禁，不代表已执行 |
| [.github/](.github/)、[prompts/](prompts/)、[scripts/](scripts/) | Issue/PR模板、会话提示和现有知识快照脚本 |

资料已经导入：原 `repository/*` 对应仓库根目录，原 `word/*` 对应 `docs/original_word/*`，没有重复嵌套的资料包目录。当前PR树不包含其他本地开发分支的未提交工程骨架。

固定七类依次为：校园跑腿、闲置交易、拼车出行、代购拼单、搭子组队、其他求助、校园生活。综合是筛选项，失物归其他求助，活动归搭子组队，不新增一级分类。

## 来源、同步与验证

[决策矩阵](docs/requirements/DECISION_MATRIX.md)与 [来源证据](docs/requirements/SOURCE_EVIDENCE.md)保留D001–D100实际选择；D028基础编辑和D029题号说明不变。学校暂写“本校”，原具体校名仅保留溯源。不在本次重新设计或批准UI。Word原件保持不变；若未来核心设计实质改变须受控审批并同步各格式，本次只修正活动管理文档。

原始34份本地资料未改动，原样导入提交为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`。PR #3的4份活动管理文档差异见[历史比较清单](docs/sync/evidence/pr3_source_comparison.json)；M0-01对当前基准重新计算的结果见[本轮来源登记](docs/reviews/M0-01/evidence/source_comparison.json)。本轮活动更新由新验证证据登记，不改旧清单或要求活动进度继续匹配旧哈希。

在仓库根目录运行现有知识维护命令：

```bash
python scripts/build_chatgpt_pack.py
python scripts/check_knowledge.py
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --check
```

脚本不自动提交、推送、刷新ChatGPT附件或部署。知识检查仅验证文档结构，业务测试、人工验收和上线批准分别记录。本次实际检查见 [M0-01验证报告](docs/reviews/M0-01/VALIDATION_REPORT.md)；PR #3历史结果继续保留。快照生成基准与最终提交的关系见 [SYNC_POLICY](SYNC_POLICY.md)。
