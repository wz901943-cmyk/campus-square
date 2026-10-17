# M0-03A｜差异、澄清点与证据缺口

基准 main：`32b39f9b0837d94fa3ffa52e919c920276cadc5e`。本轮13项均登记为 `open`，未变更产品决定、未推断业务缺陷、未修图；负责人审查仍 `not_reviewed`。源位置按本基准固定，[机器清单](evidence/findings.json)与[来源哈希](evidence/source_register.json)可复核。

## 待负责人澄清

1. **UIA-F01：4.9是什么意思？** 已批准的是5星评价、有效评价好评率与零样本“暂无评价”，没有批准平均分；请确认与现有口径的关系。
2. **UIA-F02：话题与兴趣标签如何受控？** 图中是预设选项，没有观察到自由标签输入；请明确字典、可编辑范围和分期，不能自动推断新增自定义帖子标签。
3. **UIA-F03：跑腿标题是否必填？** 三联图无红星，公共表单仍是待确认初稿且原则上非校园生活标题必填；需后续字段规范明确。
4. **UIA-F06：多人申请如何占额？** 拼车代申请、活动审核和其他搭子/拼单是否复用规则需明确；不能把D051活动容量合同直接套用所有场景。

这些问题供负责人审查本交付时回答；本轮完成记录和Draft PR后停止，不以默认答案继续实施。涉及既定规则改变时仍走受控变更，提出问题不等于授予批准。

## 逐项登记

### UIA-F01｜主页4.9互助评价的展示语义与既有批准口径需核对

- 类型：`potential_scope_conflict`；状态：`open`。图示：UI-REF-003、UI-REF-035。
- 观察：003显示4.9互助评价，035存在我的评价入口，但没有评价详情和零样本态。
- 现有依据：已批准1至5星、4/5星好评及有效评价条数分母；原PRD明确不引入平均分，零有效评价显示暂无评价。 [REQ-D014-05](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L13)、[REQ-D014-06](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L14)、[REQ-D035-01](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L33)、[PRD:rating](../../PRD.md#L243)、[SC:rules](../M0-02/SCOPE_DECISION_REGISTER.md#L9)
- 判定限制：不能从4.9字样确定其真实公式，也不能把它擅自解释为已批准平均分。
- 后续处理：负责人确认4.9的意图以及与已批准好评率的关系；本轮只登记，统计或范围变化需单独受控决定，后续合同补零样本和匿名聚合展示。
- 影响节点：完整M0-03相关规范定稿及M0-06/M0-08评价合同前

### UIA-F02｜预设话题和个人兴趣标签需要明确与自定义标签边界

- 类型：`needs_clarification`；状态：`open`。图示：UI-REF-012、UI-REF-033、UI-REF-003、UI-REF-020。
- 观察：033提供五个预设话题选项，012显示话题标签；003/020有个人兴趣标签。
- 现有依据：D005来源及PRD/UI交互规范不设自定义帖子标签；高级主页个性化属P2。 [D005](../../requirements/DECISION_MATRIX.md#L15)、[D016](../../requirements/DECISION_MATRIX.md#L26)、[D022](../../requirements/DECISION_MATRIX.md#L32)、[PRD:excluded](../../PRD.md#L33)、[UI:structure](../../design/UI_AND_INTERACTION.md#L3)
- 判定限制：033只看到预设选项，未看到自由输入；不能认定已经存在自定义标签，也不能自动批准新标签系统或自定义主页。
- 后续处理：负责人说明帖子预设选项和个人兴趣的固定字典、可编辑边界及P级；涉及新增自由标签或高级个性化时另走受控决定，不改本批图。
- 影响节点：相关表单/主页文字规范和M0-06字段合同前

### UIA-F03｜跑腿标题必填标识与公共初稿存在核对点

- 类型：`visual_annotation_ambiguity`；状态：`open`。图示：ARCHIVE-THREE-PANEL-V1。
- 观察：三联图中跑腿标题未画红星，而描述、起送地点、期望完成时间有红星；闲置标题画红星。
- 现有依据：公共初稿写除校园生活外标题原则上必填；它本身仍是待确认初稿，图示星号不是服务端校验结果。 [D006](../../requirements/DECISION_MATRIX.md#L16)、[FORM:fields](../../design/PUBLISH_FORM_COMMON_SPEC.md#L3)、[PRD:fields](../../PRD.md#L56)
- 判定限制：无红星不等于允许空标题，不能直接判定功能冲突或修改冻结规则。
- 后续处理：后续表单字段表明确每类必填/可选及前后端统一校验，负责人确认涉及需求含义的差异。
- 影响节点：相关表单规范定稿及M0-06前

### UIA-F04｜跑腿详情添加图片控件的角色与状态未标明

- 类型：`role_state_ambiguity`；状态：`open`。图示：UI-REF-015、UI-REF-031。
- 观察：015在详情已有图片旁显示添加图片，031为相关图片三张；二者都是用户最终确认图。
- 现有依据：已发布帖仅作者或授权人员可管理，基础编辑/删除保留，不增加重发/草稿。 [D028](../../requirements/DECISION_MATRIX.md#L38)、[D038](../../requirements/DECISION_MATRIX.md#L48)、[D084](../../requirements/DECISION_MATRIX.md#L94)、[PRD:detail](../../PRD.md#L62)
- 判定限制：无法从截图判断015是作者编辑状态、占位演示还是访客状态；不据此断言访客能上传。
- 后续处理：在后续角色/状态表区分本人、普通访客和管理员的可见/可用控件；两图均保留，不择一标废弃。
- 影响节点：M0-03组件状态及M0-05/06前

### UIA-F05｜拼车联系TA与我想一起应分别说明行为

- 类型：`text_visual_difference`；状态：`open`。图示：UI-REF-022、UI-REF-034、UI-REF-006。
- 观察：旧UI文字的拼车卡片动作写联系TA；当前详情主按钮我想一起进入参与意向弹层，再等待确认。
- 现有依据：D013区分意向、发布者确认、完成；私信联系也是既定能力。 [D013](../../requirements/DECISION_MATRIX.md#L23)、[D038](../../requirements/DECISION_MATRIX.md#L48)、[UI:cards](../../design/UI_DESIGN_SYSTEM.md#L144)
- 判定限制：卡片和详情本就可以有不同动作，不能仅凭文案不同判定新需求或自动把两者合并。
- 后续处理：后续导航/交互表明确卡片、详情、意向提交、私信各入口目的与角色，不将提交意向视为已参加或已完成。
- 影响节点：完整M0-03交互说明及M0-06前

### UIA-F06｜多人参与及跨场景人数口径需要独立合同

- 类型：`contract_gap`；状态：`open`。图示：UI-REF-001、UI-REF-004、UI-REF-005、UI-REF-009、UI-REF-022、UI-REF-024、UI-REF-026、UI-REF-029、UI-REF-030、UI-REF-034。
- 观察：拼车004存在一申请两人，034选择本次人数；多处总人数含发起人，普通搭子希望人数可不设，活动与拼单也有人数。
- 现有依据：D050/051明确活动容量和直接/审核报名，待审核不占名额；D013为一般意向/确认。 [D006](../../requirements/DECISION_MATRIX.md#L16)、[D013](../../requirements/DECISION_MATRIX.md#L23)、[D050](../../requirements/DECISION_MATRIX.md#L60)、[D051](../../requirements/DECISION_MATRIX.md#L61)、[PRD:fields](../../PRD.md#L56)
- 判定限制：不能把活动报名规则自动等同于拼车代申请、普通搭子或拼单；陪同人身份、重复、取消、确认并发与人数下限未明确。
- 后续处理：负责人裁决多人代申请的产品边界；M0-05/06/08分别描述各场景身份、状态、名额事务和取消，图示4/8/2不是全局预算。
- 影响节点：相关范围签署及M0-05/06/08前

### UIA-F07｜图示字段上限和时间金额不等于冻结参数

- 类型：`parameter_gap`；状态：`open`。图示：UI-REF-001、UI-REF-024、UI-REF-025、UI-REF-029、UI-REF-032、UI-REF-033、UI-REF-034、ARCHIVE-THREE-PANEL-V1。
- 观察：表单出现0/30、0/500、0/200、0/9和示例金额/时间；活动表单开始时刻、详情开始至结束时段的表达不同。
- 现有依据：PRD明确长度、图片数量及限额属于M0配置细化，不沿用演示值作验收标准；公共初稿图片最多9张只是建议。 [D006](../../requirements/DECISION_MATRIX.md#L16)、[D023](../../requirements/DECISION_MATRIX.md#L33)、[D087](../../requirements/DECISION_MATRIX.md#L97)、[PRD:fields](../../PRD.md#L56)、[FORM:fields](../../design/PUBLISH_FORM_COMMON_SPEC.md#L3)
- 判定限制：数值与单位、默认值、时间关系、字段必填和服务端边界未核定；不从图推定实测或配置。
- 后续处理：M0-04/06另行给每项参数的单位、来源、范围、默认和批准状态，本轮不选值。
- 影响节点：M0-04/06及后续表单实现前

### UIA-F08｜匿名跨页面与敏感附件的证据仍不完整

- 类型：`privacy_evidence_gap`；状态：`open`。图示：UI-REF-007、UI-REF-008、UI-REF-013、UI-REF-016、UI-REF-021、UI-REF-027、UI-REF-028、UI-REF-031、UI-REF-036。
- 观察：匿名消息请求和会话有身份保护示例；表单均是匿名关闭；快递面单和校园卡示例可见不同模糊程度。
- 现有依据：匿名真实身份不能经主页/关注/评论/评价/分享/通知/文件输出泄漏；认证和私信附件须分权。 [D011](../../requirements/DECISION_MATRIX.md#L21)、[D043](../../requirements/DECISION_MATRIX.md#L53)、[D081](../../requirements/DECISION_MATRIX.md#L91)、[D084](../../requirements/DECISION_MATRIX.md#L94)、[REQ-D017-03](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L18)、[REQ-D011-01](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L40)、[UI:privacy](../../design/UI_AND_INTERACTION.md#L11)
- 判定限制：截图看不到服务端DTO、权限或元数据；未展示七类匿名开启、匿名详情/评论/分享等完整路径；不能宣称发现真实个人信息泄漏，也不能宣称P0通过。
- 后续处理：后续M0-03/05/06/07补角色和输出边界，M1–M5以真实测试验证；本轮不处理或重编码原图。
- 影响节点：相关匿名/文件合同和任何真实数据使用前

### UIA-F09｜正常态之外的生命周期与异常状态未覆盖

- 类型：`state_coverage_gap`；状态：`open`。图示：跨图集/归档。
- 观察：38图以正常表单、活跃详情、意向提交前后为主；缺少独立加载/空态/网络失败/审核拒绝/过期删除/未认证拒绝等参考。
- 现有依据：UI交互规范要求加载、空结果、审核中、完成、到期、删除、权限不足、会话失效、网络异常和重试结果；表单要求禁用、错误、提交中及审核反馈。 [D007](../../requirements/DECISION_MATRIX.md#L17)、[D012](../../requirements/DECISION_MATRIX.md#L22)、[D026](../../requirements/DECISION_MATRIX.md#L36)、[D028](../../requirements/DECISION_MATRIX.md#L38)、[D088](../../requirements/DECISION_MATRIX.md#L98)、[UI:privacy](../../design/UI_AND_INTERACTION.md#L11)、[FORM:ui](../../design/PUBLISH_FORM_COMMON_SPEC.md#L41)
- 判定限制：未见参考不等于业务未满足，也不降级任何已确认图；仍不能宣告完整M0-03已闭合。
- 后续处理：用本任务状态覆盖表逐项登记，后续获授权后细化文字/组件状态并审查，不在本轮新画UI。
- 影响节点：完整M0-03定稿与M0-10测试设计前

### UIA-F10｜深色、字体缩放、可访问性与动效缺少可验证样例

- 类型：`adaptation_evidence_gap`；状态：`open`。图示：跨图集/归档。
- 观察：本次38图均为浅色静态图；有成功插画，不能观察真实动画和减少动态效果；无多字体/键盘/屏幕阅读或触控测量。
- 现有依据：主题跟随系统且可手动深浅切换，减少动态效果、字体缩放、触控安全区/对比度与低性能适配是原需求。 [D041](../../requirements/DECISION_MATRIX.md#L51)、[D042](../../requirements/DECISION_MATRIX.md#L52)、[D089](../../requirements/DECISION_MATRIX.md#L99)、[UI:theme](../../design/UI_DESIGN_SYSTEM.md#L189)、[UI:motion](../../design/UI_DESIGN_SYSTEM.md#L179)、[UI:tokens](../../design/UI_DESIGN_SYSTEM.md#L55)
- 判定限制：未计算截图配色的生产对比度，旧token/px是草案不是Flutter逻辑像素批准值；未测FPS或设备。
- 后续处理：完整M0-03后续分别细化token、主题与状态文字，后续授权的真实界面/设备验证；本轮不选新视觉或工具链。
- 影响节点：完整M0-03及M0-04/10和后续设备验收前

### UIA-F11｜入口存在不代表目标页面与完整流程已有参考

- 类型：`page_coverage_gap`；状态：`open`。图示：UI-REF-003、UI-REF-007、UI-REF-016、UI-REF-035、ARCHIVE-HOME-V2。
- 观察：看到搜索、认证、我的评价、反馈、设置、申请认领等入口；未见其完整目标页、分享产物、首次欢迎流程或管理后台参考。
- 现有依据：既定P0/P1及SC-01/04/05保留；导航按钮和图内数字不是功能实现或人工验收。 [D004](../../requirements/DECISION_MATRIX.md#L14)、[D010](../../requirements/DECISION_MATRIX.md#L20)、[D014](../../requirements/DECISION_MATRIX.md#L24)、[D020](../../requirements/DECISION_MATRIX.md#L30)、[D025](../../requirements/DECISION_MATRIX.md#L35)、[D039](../../requirements/DECISION_MATRIX.md#L49)、[D044](../../requirements/DECISION_MATRIX.md#L54)、[D046](../../requirements/DECISION_MATRIX.md#L56)、[D049](../../requirements/DECISION_MATRIX.md#L59)、[D058](../../requirements/DECISION_MATRIX.md#L68)、[REQ-D035-01](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L33)、[REQ-D058-01](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L34)
- 判定限制：不得用入口图充当目标页证据；本批没有的页不能推定被取消，也不新增首版功能。
- 后续处理：在覆盖表列缺口及现有D/REQ出处，后续按已批准范围单独细化，不要求重新确认36张图本身。
- 影响节点：完整M0-03及相关M阶段实现前

### UIA-F12｜历史小程序外观与App登录分享推送方案分别处理

- 类型：`platform_dependency`；状态：`open`。图示：UI-REF-001、UI-REF-016、UI-REF-035、ARCHIVE-THREE-PANEL-V1。
- 观察：多数图有小程序胶囊，公共初稿仍写微信登录，旧文字UI实现要求仍含小程序；当前主客户端已确认为Flutter Android/iOS。
- 现有依据：APP-DEC-01～06全部待批准；HarmonyOS仅后续规划；小程序码替代未批，原分享三产物P1及阶段不撤销。 [D009](../../requirements/DECISION_MATRIX.md#L19)、[D020](../../requirements/DECISION_MATRIX.md#L30)、[REQ-D020-02](../M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L23)、[APP:pending](../CR-APP-001/PENDING_DECISIONS.md#L27)、[APP:direction](../CR-APP-001/HARMONYOS_DECISION.md#L15)
- 判定限制：视觉参考不构成平台专属控件、登录提供方、分享替代、通知服务或商店资格的实施决定。
- 后续处理：只把依赖标到对应页和状态，受影响的合同保持待决；本轮不选SDK/渠道、不查资质结论、不创建Flutter/HarmonyOS工程。
- 影响节点：相关M0-04/05/06/09和客户端实现前

### UIA-F13｜整页参考图尚不等于可复用独立素材和许可证据

- 类型：`asset_provenance_gap`；状态：`open`。图示：跨图集/归档。
- 观察：现有归档为38张整页/三联参考图，独立插画/图标/字体清单为空；各图原作者和许可仍未知。
- 现有依据：普通黄色卫衣白兔是局部装饰，不开发专属吉祥物；历史来源清单unknown/not_verified不得自批。 [D040](../../requirements/DECISION_MATRIX.md#L50)、[UI:assets](../../design/UI_DESIGN_SYSTEM.md#L86)、[ARCHIVE:provenance](../../design/references/sources.json#L1)
- 判定限制：图片最终确认不自动成为字体/图片/品牌商用分发授权；本轮不能声明素材可用于发布。
- 后续处理：保留已确认视觉方向，后续另获授权后补来源/许可或独立素材方案；本轮不裁图提取、不生成替代图、不采购或关闭风险。
- 影响节点：相关素材复用、完整M0-03验收及分发前

## 页面与状态覆盖

“当前未见”仅指这38张静态图，没有把入口当作完整流程，也没有将未见状态判成实际功能失败。后续规范补充需另行授权；匿名、权限、可靠性等P0/P1合同不能因缺图被删减。

| 状态组 | 已见图 / 静态证据 | 当前未见的页面、操作结果或状态 |
|---|---|---|
| UIA-S01 · 首页与分类信息流 | ARCHIVE-HOME-V2、UI-REF-021；浅色单列综合/关注信息流、若干差异卡片 | 图片分类双列示例；无结果；加载骨架；请求失败/重试；公告收起 |
| UIA-S02 · 发布分类选择 | UI-REF-014、ARCHIVE-THREE-PANEL-V1；七类底部面板打开、关闭入口 | 未认证点击发布；关闭后焦点恢复；读屏/键盘顺序 |
| UIA-S03 · 跑腿与闲置发布 | ARCHIVE-THREE-PANEL-V1；三联图中两种默认表单，非独立两张新图 | 必填错误；提交中；审核中/失败；图片上传失败；作者编辑 |
| UIA-S04 · 拼车发布 | UI-REF-001；默认表单、计划总人数含发起人 | 人数/时间无效；匿名开启；无位置权限；提交失败 |
| UIA-S05 · 代购与拼单发布 | UI-REF-029、UI-REF-032；拼单和求同学代买表单；我可以帮带选项 | 我可以帮带完整表单；类型切换后字段重置/保留；金额/时间校验 |
| UIA-S06 · 搭子与活动发布 | UI-REF-009、UI-REF-024；找搭子表单与活动自动通过选中；审核选项可见 | 审核模式选中后的完整变化；容量和时间冲突；匿名开启 |
| UIA-S07 · 求助与失物发布 | UI-REF-023、UI-REF-013、UI-REF-036；普通求助、拾物、寻物三种表单 | 敏感材料拦截；地点/时间错误；匿名开启；上传重试 |
| UIA-S08 · 校园生活发布 | UI-REF-033；标题选填、内容必填、预设话题选项 | 标签规则解释；空内容校验；发布审核状态 |
| UIA-S09 · 七类帖子详情 | UI-REF-005、UI-REF-007、UI-REF-010、UI-REF-011、UI-REF-012、UI-REF-015、UI-REF-017、UI-REF-018、UI-REF-019、UI-REF-022、UI-REF-026、UI-REF-030、UI-REF-031；七类及部分子场景活跃详情、文本评论和按钮 | 已完成；已过期；已删除；内容审核中/拒绝；访问无权限；作者编辑/删除确认 |
| UIA-S10 · 意向提交 | UI-REF-025、UI-REF-002、UI-REF-034、UI-REF-006；跑腿和拼车提交前、成功后等待确认 | 发送中；重复提交/超时幂等；拒绝；撤销；满员或关闭冲突 |
| UIA-S11 · 申请和名额管理 | UI-REF-004、UI-REF-005、UI-REF-024；拼车待处理/已确认列表，活动自动通过示例及审核方式选项 | 活动审核报名完整管理；并发抢额结果；重复/代申请资格；申请撤销/拒绝后状态；成员列表越权拒绝 |
| UIA-S12 · 公开主页与我的 | UI-REF-003、UI-REF-035；本人已认证页、他人公开主页、评价/隐私/反馈入口 | 未认证/审核中/认证失败；校友身份变化；评价详情/零样本/好评率；编辑资料/注销；他人私密列表拒绝 |
| UIA-S13 · 关注页 | UI-REF-020、UI-REF-021；关注动态与本人关注的人两标签 | 空列表；取消关注失败；隐私不可见；匿名内容过滤 |
| UIA-S14 · 消息中心与请求 | UI-REF-016、UI-REF-008；分类入口/列表未读、匿名请求的忽略与接受 | 无消息/无请求；系统/评论/赞详情；接受或忽略失败；通知拒绝和前后台变化；拉黑/举报结果 |
| UIA-S15 · 普通和匿名私信 | UI-REF-027、UI-REF-028；文本、图片、已发送、帖子卡与响应确认提示；匿名作者上下文 | 发送等待/失败重试；断线重连补拉；图片审核/失败；拉黑后拒发；令牌失效；双方完成与互评 |
| UIA-S16 · 搜索、筛选与场景专区 | ARCHIVE-HOME-V2、UI-REF-014；首页搜索及失物/活动快捷入口 | 搜索结果与组合筛选；失物/活动专区列表；无结果；认领申请/核验结果 |
| UIA-S17 · 首次引导、认证、设置与治理 | UI-REF-035；我的页中认证/隐私/反馈/设置入口 | 首次欢迎和渐进引导；登录/校园认证全流程；权限告知和拒绝；注销选择；处罚申诉；后台审核/反馈处理 |
| UIA-S18 · 分享与评价完整流程 | UI-REF-003、UI-REF-035；评价相关数字和入口；未观察到分享产物 | 分享卡片/码替代/海报；已关闭内容分享访问拒绝；双方确认后评价提交；有效好评率与暂无评价；匿名聚合安全 |
| UIA-S19 · 全局主题、可访问性与动效 | UI-REF-002、UI-REF-006；全批浅色静态视觉、意向成功反馈插画 | 深色/手动切换/跟随系统；字体放大和辅助阅读；键盘与安全区实际行为；对比度/触控测量；真实动效/减少动态效果/帧率 |

## 后续范围与顺序

本子任务交付图片对应关系和差异、缺口登记，不完成整个M0-03。负责人先审查本Draft PR、澄清必要语义，再明确授权下一件任务。后续完整M0-03可据清单细化页面/字段/状态及必要平台适配；安全、匿名、API、数据和验收合同仍分别由后续受控阶段处理。

保留Flutter + Dart首期Android/iOS、HarmonyOS后续第三客户端规划；图中的小程序胶囊与旧文案只作迁移对照，不实施客户端、不选择SDK/渠道，不批准APP-DEC-01～06，不关闭14项风险。图片最终确认、归档人工验收、任务人工验收及PR合并各自独立。
