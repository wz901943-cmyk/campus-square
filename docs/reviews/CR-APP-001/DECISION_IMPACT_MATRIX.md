# 2026-10-17｜PR #9 合并后状态入口

PR #9 已于北京时间 2026-10-17 09:53:49 合并；本轮核验 main 为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`。最新事实与本轮 Draft 文档交付边界见 [独立同步记录](../../sync/POST_PR9_STATUS_SYNC_20261017.md)。

**下方 PR #8/更早的“当前”、旧 main、Open / Draft / 未合并和待审说明仅描述原时点；原正文、历史检查和评估结论保留。本轮未批准 APP-DEC-01～06、未关闭 14 项风险门禁、未启动 M0-03 或客户端开发。文档验证不代表业务/真机/性能/部署/上架通过。**

# 2026-10-17｜PR #8 后当前状态

本轮核验 main **`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6/#7/#8 均已合并，对应提交与来源见[全局审查记录](POST_PR8_STATE_AUDIT.md)。**CR-APP-001 迁移影响评估项目方接受状态为 accepted**，负责人明确授权的 PR #6 合并已完成；GitHub 原生 APPROVE review 因作者不能自批而未创建，不声称独立 reviewer approval。

Flutter + Dart 首期 Android 与 iOS；HarmonyOS 后续第三客户端适配、当前不开发。M0-02 accepted / PR #5 merged；APP-DEC-01～06 全部 pending_user_approval，SC-04 小程序码替代未批，14 项 B01–B07/R08–R14 门禁仍 open；产品/优先级/架构合同不变。本轮仅独立 Draft 文档 PR 待审，人工验收 not_reviewed，不合并/不改 Ready/不启动 M0-03；文档合并不证明业务、Flutter 构建、真机/性能或部署通过。

**以下为本文件原登记及设计/评估正文：旧“当前”、Open/Draft/未合并、评估 not_reviewed、旧 main/当前任务或“本 PR 待审”按各原时点保留。既定 APP-DEC-07 平台约束仍有效；历史机器台账只证明原事件，当前状态另见上述全局记录，不改写旧证据。**

# 当前整合说明：CR-APP-001-RECONCILE

**当前M0-02 accepted / PR #5 merged，SC-01～SC-06 approved，35条稳定子REQ，原14候选11 P1、3 P2、0 pending。** 已确认Flutter + Dart / Android + iOS方向；FastAPI、Vue 3及既定业务/UI保留。APP-DEC-01～06仍pending_user_approval，尤其小程序码替代未批准。CR评估自身人工验收仍not_reviewed，PR #6仍Open/Draft/未合并。

本轮main为`428dd210df0db06ce7f272b3194b8dfb66925d88`，旧PR #6起点`09f32148f396d763fb0762848127c94164709c23`；当前来源、合并/冲突、验证及未做项见[整合报告](RECONCILE_REPORT.md)，待决见[当前台账](PENDING_DECISIONS.md)，新增Apple ICP与条件性Google Play目标API资料见[官方补充](OFFICIAL_SOURCE_UPDATE.md)。旧证据JSON保持原字节，仅作为原时点事件；本轮当前任务记录为[evidence/reconcile/task_record.json](evidence/reconcile/task_record.json)。

---

以下为09f32148初始评估原文的历史快照。其“PR #5 open/未合并、M0-02未最终验收、main未含PR #5、未导入”等现在已过时；旧16/16和旧来源满足状态不冒充本轮结果，具体建议仍需相应APP-DEC批准。

# CR-APP-001｜D001–D100逐项迁移影响矩阵

每一行来自冻结矩阵与原S消息；原选择、P级和M阶段保留为历史基线，不把旧技术原文改成新投票。新方向由当前用户明确确认，详情见[授权证据](evidence/authorization_record.json)。实际后续排期及SC覆盖层见[M0–M6映射](MILESTONE_AND_DOCUMENT_PLAN.md)。

分类是非互斥标签：可复用=产品规则/架构职责可沿用，不能声称已有实现；不适用=明确的小程序机制失效，原需求目的不自动删除；必须修改=App实现/契约/验证需改变；待用户决定=方向之外的核心方案或预算/渠道仍未批准。

标签计数（可重叠，合计不等于100）：可复用 90；必须修改 80；不适用 10；待用户决定 10。100项均已逐条分析，不作为首版完成率分母。

| D / 原问题（选择） | 原P / M | 原S与行证据 | 分类 | 影响与处理建议 | 后续验收（本次均未运行） |
|---|---|---|---|---|---|
| D001 你希望这个平台最核心的定位是什么？（A） | P1 / M0/M2 | S003／S005／S006；[矩阵](../../requirements/DECISION_MATRIX.md#L11) / [原文](../../requirements/SOURCE_EVIDENCE.md#L12-L39) | 可复用 | 校园需求发布撮合定位与免费边界保留，不因独立App变成悬赏或支付平台 | 原业务闭环在Android/iOS分别验收 |
| D002 学生如何回应别人的帖子？（C） | P1 / M3 | S006／S007／S009；[矩阵](../../requirements/DECISION_MATRIX.md#L12) / [原文](../../requirements/SOURCE_EVIDENCE.md#L40-L68) | 可复用、必须修改 | 评论与基础私信同时保留，交互改为Flutter页面和生命周期 | 双端评论至按帖联系链路及越权拒绝 |
| D003 你希望平台面向哪些学校？（A） | P1 / M0/M1 | S009／S010／S012；[矩阵](../../requirements/DECISION_MATRIX.md#L13) / [原文](../../requirements/SOURCE_EVIDENCE.md#L69-L107) | 可复用 | 单校服务不扩多校；历史具体校名不进入目标配置，继续本校 | 学校配置和跨校权限检查 |
| D004 如何限制用户身份？（B） | P0/P1 / M1 | S012／S013／S015；[矩阵](../../requirements/DECISION_MATRIX.md#L14) / [原文](../../requirements/SOURCE_EVIDENCE.md#L108-L144) | 必须修改、不适用、待用户决定 | 微信小程序登录链路不适用；App主账号方案待APP-DEC-01，未认证浏览/写入门槛保留 | 实名与校园认证分层、登录绑定撤销和未认证写入拒绝 |
| D005 信息广场应该如何分类？（A） | P1 / M2 | S015／S016／S018；[矩阵](../../requirements/DECISION_MATRIX.md#L15) / [原文](../../requirements/SOURCE_EVIDENCE.md#L145-L186) | 可复用 | 固定类别规则复用并与D022合成七类；无第八类 | 七类顺序及服务端枚举一致 |
| D006 学生发布信息时，可以填写哪些内容？（C） | P1 / M2 | S018／S019／S021；[矩阵](../../requirements/DECISION_MATRIX.md#L16) / [原文](../../requirements/SOURCE_EVIDENCE.md#L187-L231) | 可复用、必须修改 | 分类差异表单规则保留，Flutter重建输入/校验/图片及键盘交互 | 七分类字段正反例及真机表单 |
| D007 如何管理帖子的状态？（C） | P1 / M2 | S021／S022／S024；[矩阵](../../requirements/DECISION_MATRIX.md#L17) / [原文](../../requirements/SOURCE_EVIDENCE.md#L232-L273) | 可复用 | 手动完成与自动过期由服务端事实驱动，不依赖App前后台计时 | 完成/过期/删除流与补拉一致 |
| D008 首页应该如何设计？（C） | P1 / M2 | S024／S025／S027；[矩阵](../../requirements/DECISION_MATRIX.md#L18) / [原文](../../requirements/SOURCE_EVIDENCE.md#L274-L314) | 可复用、必须修改 | 综合信息流/分类/搜索规则保留，改原生列表分页与返回位置恢复 | 列表性能及筛选组合真实验收 |
| D009 用户收到回复时，应该如何通知？（C） | P0/P1 / M3 | S027／S028／S030；[矩阵](../../requirements/DECISION_MATRIX.md#L19) / [原文](../../requirements/SOURCE_EVIDENCE.md#L315-L351) | 必须修改、不适用、待用户决定 | 站内中心保留；微信订阅提醒机制不适用，APNs及Android通道待APP-DEC-04 | 拒绝权限/杀进程/补拉去重/锁屏匿名和真实通道分开验收 |
| D010 如何认证本校学生身份？（D） | P0/P1 / M1 | S030／S031／S033；[矩阵](../../requirements/DECISION_MATRIX.md#L20) / [原文](../../requirements/SOURCE_EVIDENCE.md#L352-L388) | 可复用、必须修改 | 最少必要材料人工认证保留，App选择与私有上传/授权告知替换wx接口 | 本人/审核员材料ACL、拒绝权限及审核撤销 |
| D011 是否允许匿名发布信息？（B） | P0/P1 / M1–M3 | S033／S034／S036；[矩阵](../../requirements/DECISION_MATRIX.md#L21) / [原文](../../requirements/SOURCE_EVIDENCE.md#L389-L434) | 可复用、必须修改 | 全分类匿名不删；新增设备推送/链接/缓存/崩溃采样泄露面，Apple审查风险另列 | 列表详情主页私信分享锁屏日志无真实关联 |
| D012 平台应该采用怎样的内容审核机制？（C） | P0 / M2/M4 | S036／S037／S039；[矩阵](../../requirements/DECISION_MATRIX.md#L22) / [原文](../../requirements/SOURCE_EVIDENCE.md#L435-L498) | 可复用、必须修改 | 自动检测与人工复核/举报保留；不能假设小程序内容安全资格可用于App | 服务商资格与实际安全链/隔离审核验证 |
| D013 平台是否需要支持在线交易和支付？（B） | P0/P1 / M2/M4 | S039／S040／S042；[矩阵](../../requirements/DECISION_MATRIX.md#L23) / [原文](../../requirements/SOURCE_EVIDENCE.md#L499-L540) | 可复用 | 响应者确认与简单交易管理保留，资金双方结算，不新增App支付 | 响应/完成事务及无资金托管边界 |
| D014 是否需要用户评价和信用体系？（C） | P1/P2 / M0/M4/后续 | S042／S043／S045；[矩阵](../../requirements/DECISION_MATRIX.md#L24) / [原文](../../requirements/SOURCE_EVIDENCE.md#L541-L602) | 可复用、必须修改 | SC-01/06最小评价P1及匿名P0保留；Flutter展示真实完成/星级/好评率，增强档案P2 | 双方同一完成事实、唯一有效评价、零样本和无效排除口径 |
| D015 是否需要收藏、点赞和分享功能？（D） | P1 / M3 | S045／S046／S048；[矩阵](../../requirements/DECISION_MATRIX.md#L25) / [原文](../../requirements/SOURCE_EVIDENCE.md#L603-L651) | 可复用、必须修改 | 点赞收藏关注可复用业务；分享交给系统/获批SDK与安全链接，具体物料见D020 | 幂等可见性、匿名分享与跨App返回 |
| D016 个人主页应该如何设计？（D） | P1/P2 / M3/后续 | S048／S049／S051；[矩阵](../../requirements/DECISION_MATRIX.md#L26) / [原文](../../requirements/SOURCE_EVIDENCE.md#L652-L701) | 可复用、必须修改 | 基础主页隐私保留，Flutter页面重建；高级背景装饰继续P2 | 分级可见性、匿名活动不反向进入主页 |
| D017 站内私信应该如何管理？（D） | P0/P1/P2 / M3/后续 | S051／S052／S054；[矩阵](../../requirements/DECISION_MATRIX.md#L27) / [原文](../../requirements/SOURCE_EVIDENCE.md#L702-L748) | 可复用、必须修改 | 陌生请求/接收设置/拉黑举报及SC-03图片P1保留；后台socket不能作保证 | 会话鉴权、图片安全、挂起/换号/离线补拉及匿名隔离 |
| D018 如何处理校园地点信息？（C） | P1 / M2 | S054／S055／S057；[矩阵](../../requirements/DECISION_MATRIX.md#L28) / [原文](../../requirements/SOURCE_EVIDENCE.md#L749-L793) | 可复用 | 常用/自填地点及筛选保留，不因App新增GPS或持续定位 | 手工地点可用、无非必要定位权限 |
| D019 管理员后台应该具备哪些功能？（C） | P0/P1/P2 / M1/M4/后续 | S057／S058／S060；[矩阵](../../requirements/DECISION_MATRIX.md#L29) / [原文](../../requirements/SOURCE_EVIDENCE.md#L794-L841) | 可复用、必须修改 | Vue3必要后台及多角色保留，审核页面适配账号提供方/设备授权，复杂运营P2 | MFA、任务授权、敏感审计与越权拒绝 |
| D020 如何让更多本校学生使用小程序？（B） | P1 / M2/M6 | S060／S061／S063；[矩阵](../../requirements/DECISION_MATRIX.md#L30) / [原文](../../requirements/SOURCE_EVIDENCE.md#L842-L889) | 必须修改、不适用、待用户决定 | SC-04三物料P1仍已批准；纯App小程序码不适用，HTTPS二维码/系统卡片替代须APP-DEC-02 | 不将普通QR当小程序码通过；M2主要能力/M3联动/M6真实传播 |
| D021 这个校园信息广场未来要不要赚钱？（A） | P1 / M0/M6 | S063／S064／S066；[矩阵](../../requirements/DECISION_MATRIX.md#L31) / [原文](../../requirements/SOURCE_EVIDENCE.md#L890-L934) | 可复用 | 免费公益、不商业化的决定保留；商店分发不自动批准广告/IAP | 定价与SDK无未批商业化 |
| D022 是否允许发布普通校园生活动态？（B） | P1 / M2 | S066／S067／S069；[矩阵](../../requirements/DECISION_MATRIX.md#L32) / [原文](../../requirements/SOURCE_EVIDENCE.md#L935-L984) | 可复用 | 校园生活仍第七类，与前六类顺序不变 | 单列/图片类布局与七类枚举 |
| D023 帖子应该支持哪些媒体内容？（D） | P1/P2 / M2/后续 | S069／S070／S072；[矩阵](../../requirements/DECISION_MATRIX.md#L33) / [原文](../../requirements/SOURCE_EVIDENCE.md#L985-L1026) | 可复用、必须修改 | 首版文字图片、视频音频后续；系统图片选择上传替换小程序媒体接口 | 图片允许格式/拒绝视频音频/元数据清理 |
| D024 评论区应该具备哪些功能？（C） | P1/P2 / M0/M3/后续 | S072／S073／S075；[矩阵](../../requirements/DECISION_MATRIX.md#L34) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1027-L1073) | 可复用、必须修改 | SC-02文本楼中楼等P1与匿名保护保留；@/图片评论/高级排序P2 | 六项核心及稳定排序、授权删除举报、作者匿名 |
| D025 搜索与筛选功能应该做到什么程度？（B） | P1 / M2 | S075／S076／S078；[矩阵](../../requirements/DECISION_MATRIX.md#L35) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1074-L1120) | 可复用、必须修改 | 关键词分类价格时间地点状态组合规则保留；Flutter筛选UI重写 | 查询契约/中文检索/分页及返回状态 |
| D026 如何防止学生刷屏和重复发布？（C） | P0/P1 / M2 | S078／S079／S081；[矩阵](../../requirements/DECISION_MATRIX.md#L36) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1121-L1164) | 可复用 | 防刷频率/重复由后端账户/行为约束，不以设备标识替代认证或无限采集 | 重试幂等、绕过客户端的直接接口限流 |
| D027 如何处理紧急求助信息？（A） | P1 / M2 | S081／S082／S084；[矩阵](../../requirements/DECISION_MATRIX.md#L37) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1165-L1205) | 可复用 | 正常时间序，不加紧急等级或专区 | 排序和排除项回归 |
| D028 帖子发布后可以怎样修改和管理？（A） | P1 / M2 | S084／S085／S087；[矩阵](../../requirements/DECISION_MATRIX.md#L38) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1206-L1253) | 可复用、必须修改 | 基础编辑/删除含文字价格图片保留；切后台不自动产生草稿/重发历史 | 图片替换重审、幂等与无草稿扩张 |
| D029 你希望小程序采用什么 UI 设计风格？（C） | P1 / M0–M4 | S087／S088／S090；[矩阵](../../requirements/DECISION_MATRIX.md#L39) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1254-L1329) | 可复用、必须修改 | 奶油手绘风及黄卫衣白兔局部图保留；Flutter组件/令牌重建，详细UI仍待确认 | 素材来源/许可、可读性/视觉对照而非整图背景 |
| D030 小程序底部导航栏如何设计？（C） | P1 / M2–M3 | S090／S091／S093；[矩阵](../../requirements/DECISION_MATRIX.md#L40) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1330-L1373) | 可复用、必须修改 | 五栏广场/关注/发布/消息/我的保持；替换微信TabBar、返回与安全区 | 双端手势/系统返回、中央七类面板及字体缩放 |
| D031 首页帖子采用什么布局？（C） | P1 / M2 | S093／S094／S096；[矩阵](../../requirements/DECISION_MATRIX.md#L41) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1374-L1420) | 可复用、必须修改 | 综合单列、图片类别可双列规则保留；懒构建/解码预算需Flutter真机测 | 长列表/冷热缓存/内存/掉帧与设备分组 |
| D032 帖子卡片应该展示多少信息？（C） | P1 / M2 | S096／S097／S099；[矩阵](../../requirements/DECISION_MATRIX.md#L42) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1421-L1459) | 可复用、必须修改 | 分类卡片信息重点保留，原生布局/图片占位及匿名字段白名单 | 类别字段、长文本/大字体、公开DTO无关联 |
| D033 首页顶部应该如何设计？（B） | P1 / M2/M4 | S099／S100／S102；[矩阵](../../requirements/DECISION_MATRIX.md#L43) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1460-L1522) | 可复用、必须修改 | 搜索分类与可折叠公告保留，App重建展开/阅读状态 | 公告权限、可来源校园信息与无学校背书 |
| D034 消息中心应该如何布局？（C） | P1 / M3 | S102／S103／S105；[矩阵](../../requirements/DECISION_MATRIX.md#L44) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1523-L1559) | 可复用、必须修改 | 快捷入口/私信会话列表/未读保留，站内事实与系统通知权限分开 | 后台恢复/角标/重复提示、匿名预览及点击鉴权 |
| D035 「我的」页面应该如何布局？（C） | P1/P2 / M3/后续 | S105／S106／S108；[矩阵](../../requirements/DECISION_MATRIX.md#L45) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1560-L1623) | 可复用、必须修改 | 资料/管理分区及SC-01评价入口保留，增加App权限/隐私入口需合同 | 真实评价能力一致、无样本不假100%、注销可达 |
| D036 「关注」页面应该如何设计？（B） | P1 / M3 | S108／S109／S111；[矩阵](../../requirements/DECISION_MATRIX.md#L46) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1624-L1679) | 可复用、必须修改 | 关注动态与人员列表保留，Widget重建与列表缓存需隐私限定 | 取关/隐私变更立即生效、不暴露匿名作者 |
| D037 你希望「发布帖子」页面采用什么交互方式？（C） | P1 / M2 | S111／S112／S114；[矩阵](../../requirements/DECISION_MATRIX.md#L47) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1680-L1722) | 可复用、必须修改 | 中间发布唤起七分类面板的交互保留，改Flutter模态及无障碍焦点 | 七类入口、返回键/手势/屏幕阅读及防重复提交 |
| D038 帖子详情页应该如何设计？（C） | P1 / M2 | S114／S115／S117；[矩阵](../../requirements/DECISION_MATRIX.md#L48) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1723-L1773) | 可复用、必须修改 | 分类自适应详情保留，外链/推送可入详情但必须重验可见性 | 未审核/删除/过期/无权限链接拒绝和合法详情 |
| D039 新用户第一次进入小程序时，应该如何引导？（C） | P1 / M1–M3 | S117／S118／S120；[矩阵](../../requirements/DECISION_MATRIX.md#L49) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1774-L1811) | 可复用、必须修改 | 欢迎+渐进引导保留，App首次启动区分隐私告知/登录/按需OS权限 | 拒绝非必要权限仍浏览，不首启强要全权限 |
| D040 要不要设计专属校园吉祥物？（A） | P1约束 / M0–M4 | S120／S121／S123；[矩阵](../../requirements/DECISION_MATRIX.md#L50) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1812-L1848) | 可复用 | 不设计专属吉祥物；黄卫衣白兔仍局部装饰 | 素材与交互无新增养成/角色系统 |
| D041 小程序是否需要支持深色模式？（C） | P1 / M2–M4 | S123／S124／S126；[矩阵](../../requirements/DECISION_MATRIX.md#L51) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1849-L1893) | 可复用、必须修改 | 跟随系统加手动深浅色保留，Flutter Theme和系统状态栏需适配 | 冷启动/主题切换/文字对比与系统栏 |
| D042 小程序的动画和交互效果应该做到什么程度？（C） | P1 / M2–M4 | S126／S127／S129；[矩阵](../../requirements/DECISION_MATRIX.md#L52) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1894-L1930) | 可复用、必须修改 | 轻动效和减少动态效果保留；提出60 FPS基础及真机Profile口径，不当实测 | 系统偏好/应用设置/低端机动效关闭仍有反馈 |
| D043 个人资料默认对谁可见？（C） | P0/P1 / M1/M3 | S129／S130／S132；[矩阵](../../requirements/DECISION_MATRIX.md#L53) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1931-L1981) | 可复用、必须修改 | 公开昵称头像简介与分级隐私保留；App分享/通知/缓存/SDK纳入检查 | 默认隐藏、设置切换、匿名DTO与本地清理 |
| D044 用户注销账号后，历史帖子应该如何处理？（C） | P0/P1 / M1/M5 | S132／S133／S135；[矩阵](../../requirements/DECISION_MATRIX.md#L54) / [原文](../../requirements/SOURCE_EVIDENCE.md#L1982-L2030) | 可复用、必须修改、待用户决定 | 注销清理/选择处理内容原权利保留；去身份化留UGC与Apple删除指引需受控核对 | 真正删除入口、跨端会话撤销/设备解绑、备份删除重放 |
| D045 聊天记录应该如何保存和管理？（D） | P1/P2 / M3/后续 | S135／S136／S138；[矩阵](../../requirements/DECISION_MATRIX.md#L55) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2031-L2081) | 可复用、必须修改 | 基础记录安全及可靠性保留，增强聊天继续P2；未拆残余不删除或重分P | 授权补拉/图片预览及搜索删除边界后续追踪，不加对方已读 |
| D046 如何处理违规用户？（C） | P0/P1 / M4 | S138／S139／S141；[矩阵](../../requirements/DECISION_MATRIX.md#L56) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2082-L2127) | 可复用 | 分级处罚/原因期限/申诉记录保留，跨端冻结统一服务端 | 冻结旧token、申诉复核和通知敏感内容 |
| D047 如何保障校园交易和互助安全？（C） | P0/P1 / M2/M4 | S141／S142／S144；[矩阵](../../requirements/DECISION_MATRIX.md#L57) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2128-L2174) | 可复用、必须修改 | 诈骗/可疑链接识别与风险确认保留；加入App外部URL/跳转目标白名单 | 恶意scheme/open redirect/钓鱼/短链接与用户确认 |
| D048 学生毕业后，账号应该如何处理？（D） | P1 / M1/M4 | S144／S145／S147；[矩阵](../../requirements/DECISION_MATRIX.md#L58) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2175-L2217) | 可复用 | 在校生与校友继续共同使用，App入口不改变毕业权限 | 校友标签、历史帖子评价关系和场景授权 |
| D049 是否需要专门的失物招领功能？（C） | P1 / M4 | S147／S148／S150；[矩阵](../../requirements/DECISION_MATRIX.md#L59) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2218-L2266) | 可复用、必须修改 | 寻物/招领专区及状态保留，仍归其他求助；App图片/链接涉及隐私 | 公开证件遮挡、认领私有核验、找回幂等 |
| D050 是否需要校园活动组织功能？（B） | P1 / M4 | S150／S151／S153；[矩阵](../../requirements/DECISION_MATRIX.md#L60) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2267-L2310) | 可复用 | 基础活动/一键报名/名单管理保留，归搭子组队 | 双端报名闭环、名额事务与名单权限 |
| D051 活动报名是否需要组织者审核？（C） | P0/P1 / M4 | S153／S154／S156；[矩阵](../../requirements/DECISION_MATRIX.md#L61) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2311-L2355) | 可复用 | 直接或审核报名不变，待审核不占正式名额；超时重试幂等 | 并发最后名额和审批重放一致 |
| D052 毕业校友可以参与哪些校园功能？（C） | P1 / M1/M4 | S156／S157／S159；[矩阵](../../requirements/DECISION_MATRIX.md#L62) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2356-L2389) | 可复用 | 校友大部分权限与即时场景实际履行确认保留 | 不按客户端平台一律禁止校友，服务端情境权限 |
| D053 学生毕业后，如何转换为校友身份？（C） | P1 / M1 | S159／S160／S162；[矩阵](../../requirements/DECISION_MATRIX.md#L63) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2390-L2423) | 可复用、必须修改 | 申请人工审核转校友保留且历史数据不丢；App材料入口替换 | 最小材料ACL、审核审计和转换回归 |
| D054 已经毕业的校友，第一次使用平台时如何认证？（C） | P1 / M1 | S162／S163／S165；[矩阵](../../requirements/DECISION_MATRIX.md#L64) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2424-L2463) | 必须修改、不适用、待用户决定 | 新校友先登录再人工认证保留；微信小程序入口不适用，账号渠道随APP-DEC-01 | 毕业材料最小化与初次校友审核，不用手机号证明毕业 |
| D055 是否允许校园社团、学生组织拥有专属主页？（C） | P2 / 后续 | S165／S166／S168；[矩阵](../../requirements/DECISION_MATRIX.md#L65) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2464-L2513) | 可复用 | 独立组织主页及认证仍P2，不因App移植提前开发 | 后续组织认证与平台角色分离，首版排除 |
| D056 校园组织主页应该由谁管理？（B） | P2 / 后续 | S168／S169／S171；[矩阵](../../requirements/DECISION_MATRIX.md#L66) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2514-L2560) | 可复用 | 组织负责人/多管理员P2与最小权限保留 | 后续组织成员对象隔离，未经授权不启动 |
| D057 社团换届时，如何移交组织主页？（C） | P2 / 后续 | S171／S172／S174；[矩阵](../../requirements/DECISION_MATRIX.md#L67) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2561-L2614) | 可复用 | 负责人转让双方确认及平台核验P2保留 | 后续交接审核记录，不自动继承平台权限 |
| D058 如何收集学生对小程序的意见和建议？（C） | P1/P2 / M6/后续 | S174／S175／S177；[矩阵](../../requirements/DECISION_MATRIX.md#L68) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2615-L2666) | 可复用、必须修改 | SC-05 M4基础反馈开发/M6真实运营，投票P2；Flutter反馈与附件权限需合同 | 敏感反馈不公开、授权处理回复审计与真实跟进 |
| D059 第一版小程序准备开发到什么程度？（B） | P0/P1/P2 / M0–M6 | S177／S178／S180；[矩阵](../../requirements/DECISION_MATRIX.md#L69) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2667-L2713) | 可复用、必须修改 | 完整核心版P0/P1不变；小程序术语换App但不隐减能力或首版分母 | 采用批准子REQ+CR映射，不按100D算完成率 |
| D060 第一版小程序采用什么上线策略？（C） | P0/P1 / M5/M6 | S180／S181／S183；[矩阵](../../requirements/DECISION_MATRIX.md#L70) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2714-L2758) | 可复用、必须修改、待用户决定 | 内部→约50–100自愿用户→逐步开放保持；双平台合法分发方式待APP-DEC-03 | TestFlight/Android测试渠道资格及用户授权，不作内测豁免 |
| D061 你愿意为小程序承担多少运营费用？（D） | P0实施 / M0/M5/M6 | S183／S184／S186；[矩阵](../../requirements/DECISION_MATRIX.md#L71) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2759-L2792) | 可复用、必须修改、待用户决定 | 按实际合理成本原则保留，增加Mac/真机/商店账号/短信推送和维护成本 | 预算与采购授权待确认，不引未核报价 |
| D062 小程序采用哪种技术架构？（B） | P0/P1 / M0–M4 | S186／S187／S189；[矩阵](../../requirements/DECISION_MATRIX.md#L72) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2793-L2862) | 必须修改、不适用 | 用户已确认Flutter+Dart Android/iOS替换微信原生客户端；FastAPI/Vue3及存储职责保留 | 双平台构建/API集成与人工评审，旧wx技术不作新标准 |
| D063 站内聊天采用什么实时通信方案？（D） | P0/P1 / M3 | S189／S190／S192；[矩阵](../../requirements/DECISION_MATRIX.md#L73) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2863-L2906) | 可复用、必须修改 | WebSocket+持久化/ACK/重连/离线/重试去重复用，移动挂起恢复重新定义 | 杀进程/ACK丢失/乱序/权限撤销补拉与推送分离 |
| D064 如何划分开发、测试和正式运行环境？（C） | P0 / M0/M5 | S192／S193／S195；[矩阵](../../requirements/DECISION_MATRIX.md#L74) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2907-L2950) | 可复用、必须修改 | 三环境数据凭据隔离保留，增加App flavor、包标识/推送sandbox和release配置 | 不可连错环境/串token，签名材料隔离 |
| D065 如何备份和保护学生数据？（C） | P0 / M5 | S195／S196／S198；[矩阵](../../requirements/DECISION_MATRIX.md#L75) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2951-L2994) | 可复用、必须修改 | 服务端异地备份恢复保留，App本地缓存与OS备份也需排除敏感数据 | 恢复不重曝已删数据，备份访问和客户端清理 |
| D066 系统出现故障时，如何及时发现和处理？（C） | P0 / M5/M6 | S198／S199／S201；[矩阵](../../requirements/DECISION_MATRIX.md#L76) / [原文](../../requirements/SOURCE_EVIDENCE.md#L2995-L3043) | 可复用、必须修改 | API/WSS/数据库告警保留，增加双端崩溃/帧与通道失败观测候选 | 采样最小化、私信/材料/匿名关联不上报，告警真实演练 |
| D067 Codex 开发时，应该采用怎样的自动化测试体系？（C） | P0 / M0–M5 | S201／S202／S204；[矩阵](../../requirements/DECISION_MATRIX.md#L77) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3044-L3093) | 可复用、必须修改 | 六层测试保留；小程序组件/E2E替换Flutter单元Widget/真机集成与后台/API数据库测试 | 真实报告区分模拟/设备/平台与未运行项 |
| D068 Codex 应该如何组织整个项目的代码？（D） | P0实施 / M0–M5 | S204／S205／S207；[矩阵](../../requirements/DECISION_MATRIX.md#L78) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3094-L3139) | 可复用、必须修改 | 严格模块化Monorepo原则保留；候选mobile/admin/api模块和Dart原生锁定/CI/依赖边界需修改 | 结构/跨语言契约/格式分析/双平台构建，不生成工程 |
| D069 Git 版本管理和代码发布应该采用什么流程？（C） | P0实施 / M0–M5 | S207／S208／S210；[矩阵](../../requirements/DECISION_MATRIX.md#L79) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3140-L3177) | 可复用、必须修改 | 功能分支PR审核版本标签更新日志保留；增加Android/iOS产物签名/版本与商店审核 | 分平台可追踪构建，人工审核和发布批准独立 |
| D070 Codex 应该如何拆分开发任务和验收成果？（D） | P0实施 / M0–M6 | S210／S211／S213；[矩阵](../../requirements/DECISION_MATRIX.md#L80) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3178-L3227) | 可复用、必须修改 | Issue/PR/进度追踪保留，增加平台渠道与CR/设备结果关联 | 不把PR创建当验收或默认配置Projects |
| D071 Codex 应该建立怎样的项目文档体系？（D） | P0实施 / M0–M6 | S213／S214／S216；[矩阵](../../requirements/DECISION_MATRIX.md#L81) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3228-L3275) | 可复用、必须修改 | 完整文档维护保留，当前App覆盖层与小程序冻结历史明确分层 | 知识正文哈希/来源追踪、原Word和原消息不覆写 |
| D072 Codex 可以自动执行哪些工程操作？（C） | P0 / M0–M6 | S216／S217／S219；[矩阵](../../requirements/DECISION_MATRIX.md#L82) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3276-L3322) | 可复用 | 分级授权保留；本次仅评估和独立PR，不启动工程/部署/高风险权限变更 | 授权证据、待人工验收与未做项分开 |
| D073 如何管理数据库密码、API 密钥和服务器凭据？（C） | P0 / M0/M5 | S219／S220／S222；[矩阵](../../requirements/DECISION_MATRIX.md#L83) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3323-L3366) | 可复用、必须修改 | Secrets最小权限轮换保留，新增移动签名/APNs/厂商密钥仅受控环境 | App包不含服务端秘密，签名泄露与轮换恢复记录 |
| D074 如何检查代码漏洞和第三方依赖安全？（D） | P0/P2 / M5/后续 | S222／S223／S225；[矩阵](../../requirements/DECISION_MATRIX.md#L84) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3367-L3414) | 可复用、必须修改 | 首版依赖漏洞扫描修复审核保留；Dart/原生插件/传递依赖/许可均纳入 | 依赖清单/锁文件/扫描和修复PR，不扩复杂自动化P2 |
| D075 如果平台发生安全事件，应该如何应急处理？（D） | P0/P2 / M5/M6/后续 | S225／S226／S228；[矩阵](../../requirements/DECISION_MATRIX.md#L85) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3415-L3462) | 可复用、必须修改 | 预授权临时应急/重大动作人审保留；商店下架/禁用需真实权限和既定预案 | 不假设可远程抹除或即时回退所有已装App |
| D076 新版本应该如何发布和回滚？（D） | P0/P2 / M5/M6/后续 | S228／S229／S231；[矩阵](../../requirements/DECISION_MATRIX.md#L86) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3463-L3508) | 必须修改、不适用 | 功能开关/兼容发布保留；微信版本回退不适用，已装移动二进制不能承诺强制降级 | 旧版API支持/停放量/服务端兼容与恢复分案，禁代码热更新绕审 |
| D077 如何保证校园信息广场在用户增多后仍能流畅运行？（C） | P0 / M5 | S231／S232／S234；[矩阵](../../requirements/DECISION_MATRIX.md#L87) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3509-L3555) | 可复用、必须修改 | 后端容量压测保留，新增Flutter帧预算/图片内存/低端机热与耗电观测 | 真实设备Profile与后端压测分别报告，60 FPS为建议基础 |
| D078 校园信息广场应该如何部署到云服务器？（C） | P0 / M0/M5 | S234／S235／S237；[矩阵](../../requirements/DECISION_MATRIX.md#L88) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3556-L3601) | 可复用、必须修改 | Docker独立存储HTTPS版本配置保留；App由签名和分发渠道交付不部署成网页 | 服务端部署与双端商店包独立审批，不增K8s要求 |
| D079 平台的后台异步任务应该如何处理？（C） | P0/P1 / M2–M5 | S237／S238／S240；[矩阵](../../requirements/DECISION_MATRIX.md#L89) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3602-L3646) | 可复用、必须修改 | 队列定时/重试去重监控保留，通知投递增加设备token失效和有限重试 | 不重复消息/推送、不延用注销绑定，任务可追踪 |
| D080 数据库升级应该采用什么安全策略？（C） | P0 / M0/M5 | S240／S241／S243；[矩阵](../../requirements/DECISION_MATRIX.md#L90) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3647-L3691) | 可复用、必须修改 | 备份预演兼容恢复审批保留；未来账号/设备/授权模型变化要版本迁移 | 无业务数据不执行迁移；旧客户端与恢复隐私专项 |
| D081 如何安全地处理学生上传的图片和文件？（C） | P0 / M1–M5 | S243／S244／S246；[矩阵](../../requirements/DECISION_MATRIX.md#L91) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3692-L3736) | 可复用、必须修改 | 服务端格式真实性/扫描/隔离审核/EXIF/GPS/分权生命周期保留，适配系统选择URI和临时文件 | 公开/私信/认证访问矩阵、伪造格式/取消中断/清理 |
| D082 平台应该如何管理学生个人数据的保存期限与删除？（C） | P0 / M1/M5 | S246／S247／S249；[矩阵](../../requirements/DECISION_MATRIX.md#L92) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3737-L3784) | 可复用、必须修改 | 最小化/查阅更正/注销删除保留，增加本地缓存/设备推送/SDK数据与OS备份 | 留存表/撤回删除/恢复抑制，Apple删除差异待裁定 |
| D083 学生使用小程序时，如何进行隐私告知与信息授权？（C） | P0/P1 / M1/M5 | S249／S250／S252；[矩阵](../../requirements/DECISION_MATRIX.md#L93) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3785-L3829) | 必须修改、不适用 | 微信隐私授权界面不适用；改App隐私中心、OS权限和SDK逐项告知撤回 | 同意≠系统权限；拒绝非必要仍可用、三处申报一致 |
| D084 如何防止管理员滥用权限查看学生隐私？（C） | P0 / M1/M4 | S252／S253／S255；[矩阵](../../requirements/DECISION_MATRIX.md#L94) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3830-L3874) | 可复用、必须修改 | 管理员最小权限/按任务理由审计复核保留，增加移动身份绑定/设备运维敏感面 | 普通管理员不得任查匿名关联、私信或认证材料 |
| D085 如何保护管理后台账号，防止管理员账号被盗？（C） | P0 / M1/M5 | S255／S256／S258；[矩阵](../../requirements/DECISION_MATRIX.md#L95) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3875-L3919) | 可复用、必须修改 | Vue后台MFA/异常限流会话/敏感再验证保留，变更登录提供方不得弱化后台 | 后台独立会话权限与失效真实测试 |
| D086 如何保护普通学生的微信登录账号？（C） | P0 / M1/M5 | S258／S259／S261；[矩阵](../../requirements/DECISION_MATRIX.md#L96) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3920-L3964) | 必须修改、不适用、待用户决定 | 小程序微信账号安全细则不适用；泛化App账号多设备/安全存储/刷新撤销及找回 | 绑定防劫持、冻结注销全部失效、换号推送不串号 |
| D087 如何保证小程序与后端 API 的长期兼容？（C） | P0 / M0–M5 | S261／S262／S264；[矩阵](../../requirements/DECISION_MATRIX.md#L97) / [原文](../../requirements/SOURCE_EVIDENCE.md#L3965-L4011) | 可复用、必须修改 | OpenAPI版本分页错误兼容保留，商店旧App长期存在需明确支持窗口 | 服务端不要求全体同时升级，旧/新客户端契约回归 |
| D088 如何处理校园网络不稳定、断网和请求失败？（C） | P0/P1 / M2–M5 | S264／S265／S267；[矩阵](../../requirements/DECISION_MATRIX.md#L98) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4012-L4057) | 可复用、必须修改 | 非敏感近期缓存/重试恢复去重保留，移动进程与网络切换需独立验证 | 不误报成功、不加草稿/复杂离线队列，权限变更清缓存 |
| D089 如何保证小程序在不同手机上都能正常使用？（C） | P0/P1 / M2–M5 | S267／S268／S270；[矩阵](../../requirements/DECISION_MATRIX.md#L99) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4058-L4102) | 必须修改、不适用、待用户决定 | 微信基础库/微信版本矩阵不适用，改Android/iOS OS/厂商/字体主题/无障碍与低端机 | 最低OS/机型待APP-DEC-05，真机Profile和Release验证 |
| D090 如何统计平台运营情况，并利用数据持续优化产品？（D） | P2 / 后续 | S270／S271／S273；[矩阵](../../requirements/DECISION_MATRIX.md#L100) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4103-L4149) | 可复用、必须修改 | 增强分析/受控AB仍P2；App第三方分析数据最小化不因P2而免除 | 不默认集成追踪SDK，匿名数据/同意与重大变化审批 |
| D091 如何管理平台的云服务器成本？（D） | P0/P2 / M5/M6/后续 | S273／S274／S276；[矩阵](../../requirements/DECISION_MATRIX.md#L101) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4150-L4195) | 可复用、必须修改 | 基础成本可控/生产调整审批保留，移动构建/推送短信等预算另列 | 不自动停服/删资源，AI成本优化P2 |
| D092 如何保证 Codex 不遗漏、不擅自修改已经确定的需求？（D） | P0实施 / M0–M6 | S276／S277／S279；[矩阵](../../requirements/DECISION_MATRIX.md#L102) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4196-L4242) | 可复用、必须修改 | 双向追踪与重大变更批准保留，新增CR平台覆盖层/SC-04待决及检查适配 | 来源不丢、知识同步、实现/测试/人验分开 |
| D093 校园信息广场每个版本上线前，应该怎样进行最终验收？（D） | P0 / M5 | S279／S280／S282；[矩阵](../../requirements/DECISION_MATRIX.md#L103) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4243-L4286) | 可复用、必须修改 | 阻断质量门禁和用户最终批准不变，增加双平台包/签名/商店审核与真机证据 | 合规/业务/性能任一阻断不发布，Codex不自批 |
| D094 正式上线前，如何处理微信平台审核、学校关联和合规要求？（D） | P0/P2 / M5/M6/后续 | S282／S283／S285；[矩阵](../../requirements/DECISION_MATRIX.md#L104) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4287-L4331) | 必须修改、不适用、待用户决定 | 微信小程序平台审核门禁不适用；改实际商店/主体/类目/APP备案/实名隐私核验 | 已核官方要求与项目满足状态分离，不承诺个人上架 |
| D095 校园信息广场应该与学校建立怎样的关系？（C） | P0/P1 / M5/M6 | S285／S286／S288；[矩阵](../../requirements/DECISION_MATRIX.md#L105) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4332-L4375) | 可复用、必须修改 | 独立非官方运营保留，App名称图标商店文案/校园公告不暗示学校背书 | 学校标识/系统接口需真实授权，主体与品牌一致 |
| D096 校园信息广场刚上线时，如何解决没有内容、没有用户的问题？（C） | P1运营 / M6 | S288／S289／S291；[矩阵](../../requirements/DECISION_MATRIX.md#L106) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4376-L4420) | 可复用、必须修改 | 真实自愿种子用户、七类内容、无奖励假用户保留；安装成本与双端试用路径增加 | 真实渠道/自愿知情/反馈证据，不能用模拟用户充数 |
| D097 平台上线后，应该如何安排日常运营和人工审核？（C） | P0/P1 / M5/M6 | S291／S292／S294；[矩阵](../../requirements/DECISION_MATRIX.md#L107) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4421-L4505) | 可复用、必须修改 | 初期用户主导与授权志愿管理员机制保留，App举报/商店联系/响应需落地 | 人员职责与值守待明确，不把自动检测代替人工复核 |
| D098 如何冻结第一版功能范围？（C） | P0/P1/P2 / M0–M6 | S294／S295／S297；[矩阵](../../requirements/DECISION_MATRIX.md#L108) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4506-L4564) | 可复用、必须修改 | P0/P1/P2冻结原则保留，引用SC批准和CR影响覆盖层；不改变评价/图片/反馈范围 | P2不计首版，平台替代另批，不将100D作为分母 |
| D099 Codex 应该如何安排开发里程碑与阶段验收？（C） | P0/P1 / M0–M6 | S297／S298／S300；[矩阵](../../requirements/DECISION_MATRIX.md#L109) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4565-L4618) | 可复用、必须修改 | M0–M6闭环/自动化证据/人工验收不变，新增双平台依赖和真实渠道验证 | 每阶段独立人验，CR通过不授予后续启动 |
| D100 如何正式冻结首轮设计，并开始 Codex 开发？（C） | P0实施 / M0–M6 | S300／S301／S302；[矩阵](../../requirements/DECISION_MATRIX.md#L110) / [原文](../../requirements/SOURCE_EVIDENCE.md#L4619-L4643) | 可复用、必须修改 | 冻结原历史、受控变更与阶段交付继续；当前用户只确认平台方向和评估授权 | 新CR评估待人工审查，不改原选择/来源，不自批合并或上线 |

D062原B及D068原D不被覆盖：前者的客户端部分由用户新平台决定替代，后者的模块化Monorepo及严格治理保留、实施与工具链修改。APP-DEC-01～06尚未批准，SC-01～06此前产品范围已批准；尤其SC-04的小程序码替代为局部阻断，不把已批准范围整体重置为pending。

机器可复核的逐条来源、原选择、影响标签、验收与not_started/not_run状态见[JSON](evidence/decision_impacts.json)。原S/来源与100项连续性检查不证明迁移语义、业务实现或合规已通过。
