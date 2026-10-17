# M0-03B｜页面、组件与动作规范

**状态：M0-03B文字规范草案；非产品规则新批准、非实现/真机验收。** 本次只补文字行为与结构，不新增视觉稿、不改38张原图。已批准规则优先；本轮交互细化为待合并文档设计；未批准字段/参数/平台选择明确保持待决。下列UIB编号仅用于文档关联，不是已存在路由、接口或实现。

所有写入同时判断身份、对象权限、业务状态和内容/文件安全；服务端过滤与拒绝是底线，不能只禁用客户端按钮。成功、内容审核、响应确认、双方完成、评价资格是不同事实。图示数字、固定话题及小程序外观不自动扩展产品决定。

## 入口与返回规则

五栏顺序和七分类顺序保持原样。中间发布打开面板，不增加第六栏；场景专区不是第八分类。按钮关闭只关闭当前面板，返回恢复有权页面的查询/滚动上下文；切账号、会话撤销或对象撤权时先清理不再有权的内容。表单尚未保存时可提示“继续编辑/放弃并返回”，只在当前编辑会话保留输入，不创建帖子草稿、离线发布队列或重启恢复功能。

登录只选已批准提供方；当前APP-DEC-01未决，文字图不固化SDK/按钮品牌。未登录可浏览范围不在本轮新作决定；已登录未认证的发布/评论/私信按D004拒绝并说明校园认证。

## 页面索引

| 文档页ID / 名称 | 既有审计状态组 | 参考图 / 文字补充性质 |
|---|---|---|
| UIB-P01 · 广场首页 | UIA-S01 | ARCHIVE-HOME-V2 |
| UIB-P02 · 分类与失物/活动专区列表 | UIA-S01、UIA-S16 | ARCHIVE-HOME-V2、UI-REF-014 |
| UIB-P03 · 搜索与筛选结果 | UIA-S16 | ARCHIVE-HOME-V2 |
| UIB-P04 · 关注动态 | UIA-S13 | UI-REF-021 |
| UIB-P05 · 关注的人 | UIA-S13 | UI-REF-020 |
| UIB-P06 · 七类发布面板 | UIA-S02 | UI-REF-014、ARCHIVE-THREE-PANEL-V1 |
| UIB-P07 · 跑腿发布 | UIA-S03 | ARCHIVE-THREE-PANEL-V1 |
| UIB-P08 · 闲置发布 | UIA-S03 | ARCHIVE-THREE-PANEL-V1 |
| UIB-P09 · 拼车发布 | UIA-S04 | UI-REF-001 |
| UIB-P10 · 求代买/帮带发布 | UIA-S05 | UI-REF-032 |
| UIB-P11 · 拼单发布 | UIA-S05 | UI-REF-029 |
| UIB-P12 · 找搭子发布 | UIA-S06 | UI-REF-009 |
| UIB-P13 · 活动发布 | UIA-S06 | UI-REF-024 |
| UIB-P14 · 普通求助发布 | UIA-S07 | UI-REF-023 |
| UIB-P15 · 寻找失物发布 | UIA-S07 | UI-REF-036 |
| UIB-P16 · 拾物招领发布 | UIA-S07 | UI-REF-013 |
| UIB-P17 · 校园生活发布 | UIA-S08 | UI-REF-033 |
| UIB-P18 · 七类详情及子场景变体 | UIA-S09 | UI-REF-005、UI-REF-007、UI-REF-010、UI-REF-011、UI-REF-012、UI-REF-015、UI-REF-017、UI-REF-018、UI-REF-019、UI-REF-022、UI-REF-026、UI-REF-030、UI-REF-031 |
| UIB-P19 · 意向提交面板 | UIA-S10 | UI-REF-025、UI-REF-034 |
| UIB-P20 · 意向结果与本人申请状态 | UIA-S10 | UI-REF-002、UI-REF-006 |
| UIB-P21 · 申请/报名管理 | UIA-S11 | UI-REF-004、UI-REF-005、UI-REF-024 |
| UIB-P22 · 消息中心与通知列表 | UIA-S14 | UI-REF-016 |
| UIB-P23 · 陌生人/匿名消息请求 | UIA-S14 | UI-REF-008 |
| UIB-P24 · 普通与匿名帖子会话 | UIA-S15 | UI-REF-027、UI-REF-028 |
| UIB-P25 · 我的与本人内容管理 | UIA-S12 | UI-REF-035 |
| UIB-P26 · 他人公开主页 | UIA-S12 | UI-REF-003 |
| UIB-P27 · 登录与首次引导 | UIA-S17 | 本批无目标页原图，仅补文字规范 |
| UIB-P28 · 学生/校友认证 | UIA-S12、UIA-S17 | UI-REF-035 |
| UIB-P29 · 设置/隐私/主题 | UIA-S17、UIA-S19 | UI-REF-035 |
| UIB-P30 · 注销说明与公开内容选择 | UIA-S17 | 本批无目标页原图，仅补文字规范 |
| UIB-P31 · 评价资格、提交与记录 | UIA-S18 | UI-REF-003、UI-REF-035 |
| UIB-P32 · 私密反馈与处理回复 | UIA-S17 | UI-REF-035 |
| UIB-P33 · 分享选择、结果与访问 | UIA-S18 | 本批无目标页原图，仅补文字规范 |
| UIB-P34 · 失物联系认领/找回状态 | UIA-S16 | UI-REF-007、UI-REF-011 |
| UIB-P35 · 举报、申诉及必要后台 | UIA-S17 | 本批无目标页原图，仅补文字规范 |

## 逐页行为

### UIB-P01｜广场首页

- 入口/角色：广场栏/安全返回；当前获准浏览者。
- 内容：欢迎横幅、搜索、可折叠公告、失物/活动快捷、综合与七分类、单列流；学校名读取配置暂写本校。
- 动作：UIB-A01, UIB-A02, UIB-A09；组件：UIB-C01, UIB-C02, UIB-C03, UIB-C04, UIB-C09。
- 状态和恢复：首次加载不闪假数据；折叠公告有展开/收起说明；校园信息标来源，不暗示学校官方。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D004](../requirements/DECISION_MATRIX.md#L14)、[D008](../requirements/DECISION_MATRIX.md#L18)、[D025](../requirements/DECISION_MATRIX.md#L35)、[D029](../requirements/DECISION_MATRIX.md#L39)、[D030](../requirements/DECISION_MATRIX.md#L40)、[D031](../requirements/DECISION_MATRIX.md#L41)、[D032](../requirements/DECISION_MATRIX.md#L42)、[D033](../requirements/DECISION_MATRIX.md#L43)。

### UIB-P02｜分类与失物/活动专区列表

- 入口/角色：分类/两个场景快捷入口；当前获准浏览者。
- 内容：分类字段筛选与可见结果；双列适用于图片展示的分类，具体名单不据图强定；寻物/招领、活动为专区。
- 动作：UIB-A01, UIB-A02, UIB-A09；组件：UIB-C02, UIB-C03, UIB-C04, UIB-C09。
- 状态和恢复：空结果可清筛选；分页失败仅重试当前游标；丢失/招领核验细节不入列表。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D005](../requirements/DECISION_MATRIX.md#L15)、[D022](../requirements/DECISION_MATRIX.md#L32)、[D025](../requirements/DECISION_MATRIX.md#L35)、[D031](../requirements/DECISION_MATRIX.md#L41)、[D049](../requirements/DECISION_MATRIX.md#L59)、[D050](../requirements/DECISION_MATRIX.md#L60)。

### UIB-P03｜搜索与筛选结果

- 入口/角色：首页搜索→提交查询；当前获准浏览者。
- 内容：关键词与分类/地点/价格/时间等既有组合条件，显示当前条件和结果。
- 动作：UIB-A01；组件：UIB-C02, UIB-C03, UIB-C09。
- 状态和恢复：搜索取消返回原信息流；空/失败分开；变更查询令旧响应失效，不混入新结果；没有AI搜索。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D025](../requirements/DECISION_MATRIX.md#L35)、[D031](../requirements/DECISION_MATRIX.md#L41)。

### UIB-P04｜关注动态

- 入口/角色：关注栏→动态；本人且获准访问。
- 内容：只展示关注关系允许的公开动态；匿名帖子不可从关注来源反查作者。
- 动作：UIB-A01, UIB-A12；组件：UIB-C01, UIB-C03, UIB-C04, UIB-C09。
- 状态和恢复：无关注与有关注无动态分别说明；删除/隐私改变重取后移除；不能用空态掩盖读取失败。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D015](../requirements/DECISION_MATRIX.md#L25)、[D036](../requirements/DECISION_MATRIX.md#L46)、[D043](../requirements/DECISION_MATRIX.md#L53)、[REQ-D011-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L40)。

### UIB-P05｜关注的人

- 入口/角色：关注栏→关注的人；本人；他人列表需隐私授权。
- 内容：过滤后公开资料及关注状态；兴趣标签不在本轮扩为可编辑系统。
- 动作：UIB-A01, UIB-A09, UIB-A12；组件：UIB-C01, UIB-C04, UIB-C09。
- 状态和恢复：取消关注失败保持真实状态并可重试；访问别人私密关注关系统一拒绝。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D015](../requirements/DECISION_MATRIX.md#L25)、[D016](../requirements/DECISION_MATRIX.md#L26)、[D036](../requirements/DECISION_MATRIX.md#L46)、[D043](../requirements/DECISION_MATRIX.md#L53)。

### UIB-P06｜七类发布面板

- 入口/角色：中央发布按钮；按认证状态说明可操作边界。
- 内容：按已确认顺序列七主类；关闭后回到原页发布按钮。
- 动作：UIB-A02；组件：UIB-C01, UIB-C05。
- 状态和恢复：未认证转认证说明并可返回；登录提供方未定不硬编码微信入口；面板不会创建持久草稿。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D004](../requirements/DECISION_MATRIX.md#L14)、[D005](../requirements/DECISION_MATRIX.md#L15)、[D022](../requirements/DECISION_MATRIX.md#L32)、[D037](../requirements/DECISION_MATRIX.md#L47)。

### UIB-P07｜跑腿发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F01。
- 状态和恢复：起终点、报酬和时效的单位/上限引用待决参数；无红星不能作允许空标题的依据。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P08｜闲置发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F02。
- 状态和恢复：金额非负等边界及允许零价格由后续参数合同明确，不能自行批准免费/议价新功能；不加担保支付或重新上架。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D023](../requirements/DECISION_MATRIX.md#L33)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P09｜拼车发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F03。
- 状态和恢复：代申请人数、陪同身份、名额下限及取消规则均待决；不套用活动报名审核合同。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P10｜求代买/帮带发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F04。
- 状态和恢复：帮带完整字段图未给出，按同一类别合同补子场景表；切换只保留语义一致公共字段，放弃已填写专属字段须明确确认，不存草稿。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P11｜拼单发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F05。
- 状态和恢复：目标数量与人数不能混算；达到目标后的状态、取消/人数回退待合同，不承诺平台代购履约。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P12｜找搭子发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F06。
- 状态和恢复：普通搭子与在线活动报名分开；切换活动不沿用不兼容名额，用户明确确认后切换，不自动产生申请关系。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D050](../requirements/DECISION_MATRIX.md#L60)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P13｜活动发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F07。
- 状态和恢复：直接报名成功才入正式名单；审核申请待批不占正式名额；服务端判容量与状态；人数含发起人仍是图示口径需合同确认。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-P14｜普通求助发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F08。
- 状态和恢复：不新增紧急专区或付费置顶；敏感资料不公开；奖励若有仅为信息，不强制收集私有联系方式。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-P15｜寻找失物发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F09。
- 状态和恢复：寻物/招领是专区子场景，不能成为第八主类；证件号/二维码/完整核验特征不得公开。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D049](../requirements/DECISION_MATRIX.md#L59)、[D081](../requirements/DECISION_MATRIX.md#L91)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-P16｜拾物招领发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F10。
- 状态和恢复：联系认领经私密会话核实；不在公开表单收集或展示他人完整身份号、手机号、校园卡号。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D049](../requirements/DECISION_MATRIX.md#L59)、[D081](../requirements/DECISION_MATRIX.md#L91)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-P17｜校园生活发布

- 入口/角色：七类面板或授权编辑返回；获准发布者/作者授权编辑。
- 内容：公共字段与本页专属字段，具体见字段表；匿名默认关闭。
- 动作：UIB-A02, UIB-A03；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09；字段表：UIB-F11。
- 状态和恢复：保留图示预设话题观察；不得据此新增自由标签/自定义主页/推荐算法；话题名单未批准不得写成已冻结枚举。。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D005](../requirements/DECISION_MATRIX.md#L15)、[D022](../requirements/DECISION_MATRIX.md#L32)、[D023](../requirements/DECISION_MATRIX.md#L33)、[D024](../requirements/DECISION_MATRIX.md#L34)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-P18｜七类详情及子场景变体

- 入口/角色：卡片/搜索/分享/历史受权入口；有权访客、本人作者、任务授权处理者分离。
- 内容：按七主类/子场景展示；跑腿地点/时效/报酬，闲置价格/成色，拼车行程/名额，代购/拼单物品/人数，搭子/活动时间/容量，求助/失物状态，校园生活内容；评论/联系及必要动作。
- 动作：UIB-A01, UIB-A03, UIB-A04, UIB-A05, UIB-A06, UIB-A08, UIB-A09, UIB-A12, UIB-A14；组件：UIB-C03, UIB-C04, UIB-C07, UIB-C08, UIB-C10, UIB-C11, UIB-C12, UIB-C15。
- 状态和恢复：生命周期与匿名限制优先于旧缓存；015添加图只在作者/授权编辑流程可用，访客详情只读图片；不判断原图角色一定是什么。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D007](../requirements/DECISION_MATRIX.md#L17)、[D012](../requirements/DECISION_MATRIX.md#L22)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D026](../requirements/DECISION_MATRIX.md#L36)、[D028](../requirements/DECISION_MATRIX.md#L38)、[D038](../requirements/DECISION_MATRIX.md#L48)、[D049](../requirements/DECISION_MATRIX.md#L59)、[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61)。

### UIB-P19｜意向提交面板

- 入口/角色：活跃详情→参与/我能帮忙；具备相应资格的当前用户。
- 内容：展示目标摘要、当前意向输入及规则；拼车本次人数按未决口径标注。
- 动作：UIB-A06；组件：UIB-C04, UIB-C06, UIB-C08, UIB-C11。
- 状态和恢复：提交前再验对象状态；超时同操作核对；拒绝/已关闭/满员不沿用旧成功；代申请未定分支不能固化。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D013](../requirements/DECISION_MATRIX.md#L23)、[D038](../requirements/DECISION_MATRIX.md#L48)、[D088](../requirements/DECISION_MATRIX.md#L98)。

### UIB-P20｜意向结果与本人申请状态

- 入口/角色：意向提交后的确认结果；本人申请者。
- 内容：仅显示对应申请/意向事实、等待确认及安全返回详情/联系入口。
- 动作：UIB-A01, UIB-A09；组件：UIB-C08, UIB-C09, UIB-C11。
- 状态和恢复：关闭弹层不撤销已提交事实；确认参与、拒绝、完成分别重取；静态成功插画不当真实动效证据。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D013](../requirements/DECISION_MATRIX.md#L23)、[D038](../requirements/DECISION_MATRIX.md#L48)、[D088](../requirements/DECISION_MATRIX.md#L98)。

### UIB-P21｜申请/报名管理

- 入口/角色：本人发布内容→管理；发布者/活动组织者；名单按对象授权。
- 内容：待处理/已确认、服务端容量、确认/拒绝及本人已报名状态；活动两种模式分开。
- 动作：UIB-A07, UIB-A08；组件：UIB-C04, UIB-C08, UIB-C09, UIB-C11。
- 状态和恢复：成员请求失败不显示空名单；并发名额冲突重取；审核活动待审不占额；拼车代申请身份/占额仍待决。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D013](../requirements/DECISION_MATRIX.md#L23)、[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61)、[D084](../requirements/DECISION_MATRIX.md#L94)。

### UIB-P22｜消息中心与通知列表

- 入口/角色：消息栏；当前账号获准会话/通知。
- 内容：站内系统、评论、赞等分类及聊天列表；未读只表示本人未查看的站内状态。
- 动作：UIB-A01, UIB-A09, UIB-A10；组件：UIB-C01, UIB-C04, UIB-C09, UIB-C13。
- 状态和恢复：通知点击重新鉴权；拒绝系统通知不影响站内已持久化事实；列表不能泄漏匿名作者身份。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D009](../requirements/DECISION_MATRIX.md#L19)、[D017](../requirements/DECISION_MATRIX.md#L27)、[D034](../requirements/DECISION_MATRIX.md#L44)。

### UIB-P23｜陌生人/匿名消息请求

- 入口/角色：消息请求条目；请求接收者；发送者只读自己允许状态。
- 内容：帖子上下文、过滤后预览、忽略/接受及必要举报拉黑入口。
- 动作：UIB-A10, UIB-A15；组件：UIB-C04, UIB-C08, UIB-C09, UIB-C13。
- 状态和恢复：接受前能发多少/预览多少由M0-05/06合同细化，不由截图推定不限次；拒绝失败不伪装成功。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D011](../requirements/DECISION_MATRIX.md#L21)、[D017](../requirements/DECISION_MATRIX.md#L27)、[REQ-D017-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L16)、[REQ-D017-04](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L19)。

### UIB-P24｜普通与匿名帖子会话

- 入口/角色：有权消息条目/联系TA；真实会话成员；匿名上下文独立。
- 内容：文本、P1私信图片、关联帖子卡、发送状态、请求/拉黑/举报；匿名作者显示匿名身份，普通参与者不自动匿名。
- 动作：UIB-A09, UIB-A11, UIB-A15；组件：UIB-C04, UIB-C07, UIB-C08, UIB-C09, UIB-C13。
- 状态和恢复：断网补拉/去重；已发送只为服务端接收；图片处理失败不可送达；不加P2已读/引用/置顶/免打扰/自动消失。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D011](../requirements/DECISION_MATRIX.md#L21)、[D017](../requirements/DECISION_MATRIX.md#L27)、[D063](../requirements/DECISION_MATRIX.md#L73)、[D088](../requirements/DECISION_MATRIX.md#L98)、[REQ-D017-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L20)、[REQ-D017-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L21)。

### UIB-P25｜我的与本人内容管理

- 入口/角色：我的栏；当前账号本人。
- 内容：认证、本人发布/收藏/评价/反馈/隐私/设置入口及有依据统计；入口状态与实际能力一致。
- 动作：UIB-A01, UIB-A03, UIB-A04, UIB-A05, UIB-A13, UIB-A15, UIB-A16；组件：UIB-C01, UIB-C04, UIB-C09, UIB-C14。
- 状态和恢复：未认证/审核中/失败分别显示；未实现目标流程不展示假详情/假评价；只读当前本人受权记录。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D014](../requirements/DECISION_MATRIX.md#L24)、[D035](../requirements/DECISION_MATRIX.md#L45)、[D043](../requirements/DECISION_MATRIX.md#L53)、[D058](../requirements/DECISION_MATRIX.md#L68)、[REQ-D035-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L33)。

### UIB-P26｜他人公开主页

- 入口/角色：非匿名的公开作者入口；当前有权浏览者。
- 内容：公开资料/公开动态及有依据统计；关注/点赞轨迹默认隐藏；兴趣标签只有现有允许展示范围。
- 动作：UIB-A01, UIB-A09, UIB-A12；组件：UIB-C04, UIB-C09, UIB-C14。
- 状态和恢复：匿名上下文无真实主页入口；私密列表不返回；4.9不作为平均分批准，评价显示沿用SC-06。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D014](../requirements/DECISION_MATRIX.md#L24)、[D016](../requirements/DECISION_MATRIX.md#L26)、[D043](../requirements/DECISION_MATRIX.md#L53)、[REQ-D014-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L13)、[REQ-D014-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L14)。

### UIB-P27｜登录与首次引导

- 入口/角色：登录失效/保护动作/首次进入；待登录者。
- 内容：说明登录/校园认证分层；首次渐进引导可跳过，不反复索取非必要授权；真实提供方待APP-DEC-01。
- 动作：UIB-A01；组件：UIB-C06, UIB-C08, UIB-C09。
- 状态和恢复：取消/提供方失败/网络失败可返回安全入口；不把拒绝可选权限说成账号故障；不擅定匿名游客读取权限。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D004](../requirements/DECISION_MATRIX.md#L14)、[D010](../requirements/DECISION_MATRIX.md#L20)、[D039](../requirements/DECISION_MATRIX.md#L49)、[APP:pending](../reviews/CR-APP-001/PENDING_DECISIONS.md#L27)。

### UIB-P28｜学生/校友认证

- 入口/角色：我的认证/写入前说明；本人申请者、被任务授权审核者分离。
- 内容：最少必要证明及用途告知；未提交/审核中/通过/拒绝状态；校友保留按既定范围资格。
- 动作：UIB-A01；组件：UIB-C06, UIB-C07, UIB-C08, UIB-C09。
- 状态和恢复：材料私有隔离，不进公共日志/相册列表；精确材料/期限由M0-05/07决定；不一律禁止校友全部现场能力。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D010](../requirements/DECISION_MATRIX.md#L20)、[D048](../requirements/DECISION_MATRIX.md#L58)、[D081](../requirements/DECISION_MATRIX.md#L91)、[D084](../requirements/DECISION_MATRIX.md#L94)。

### UIB-P29｜设置/隐私/主题

- 入口/角色：我的设置/隐私入口；本人。
- 内容：跟随系统/浅色/深色；已定隐私默认值与权限说明；提供系统授权拒绝后的替代路径。
- 动作：UIB-A01；组件：UIB-C06, UIB-C08, UIB-C09。
- 状态和恢复：主题变化保持信息和动作语义；精确持久化范围、推送渠道不在本轮定；权限撤销重验而非读取旧敏感缓存。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D041](../requirements/DECISION_MATRIX.md#L51)、[D043](../requirements/DECISION_MATRIX.md#L53)、[D089](../requirements/DECISION_MATRIX.md#L99)、[UI:theme](UI_DESIGN_SYSTEM.md#L189)。

### UIB-P30｜注销说明与公开内容选择

- 入口/角色：设置→注销；本人，经敏感再次验证。
- 内容：列影响与自主选择：删除公开内容，或明确同意保留去身份化公开内容；不把选择默认勾上。
- 动作：UIB-A16；组件：UIB-C06, UIB-C08, UIB-C09。
- 状态和恢复：服务端未知结果不能说已注销；保留记录/备份处理和期限待M0-07；本任务不执行删除。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D044](../requirements/DECISION_MATRIX.md#L54)、[D084](../requirements/DECISION_MATRIX.md#L94)。

### UIB-P31｜评价资格、提交与记录

- 入口/角色：我的评价/符合资格完成记录；真实参与双方，仅各自允许范围。
- 内容：普通帖完成与合格互评记录分开；双方分别确认同一完成事实后可评价；1至5星、有效好评率、零样本。
- 动作：UIB-A13；组件：UIB-C04, UIB-C06, UIB-C08, UIB-C09, UIB-C14。
- 状态和恢复：每参与者每合格记录至多一条有效对方评价；正式无效排除、未决争议不擅判；精度/撤销/重评待合同；匿名聚合不泄漏。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[REQ-D014-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L9)、[REQ-D014-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L10)、[REQ-D014-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L11)、[REQ-D014-04](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L12)、[REQ-D014-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L13)、[REQ-D014-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L14)、[REQ-D035-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L33)。

### UIB-P32｜私密反馈与处理回复

- 入口/角色：我的反馈；本人反馈及任务授权人员。
- 内容：基础反馈文本/类型、本人状态与授权回复；Bug截图仅继承项，附件边界待合同，不自动加公开建议广场。
- 动作：UIB-A15, UIB-A17；组件：UIB-C06, UIB-C07, UIB-C08, UIB-C09, UIB-C16。
- 状态和恢复：敏感反馈仅本人和按任务处理人员可读；提交超时核对；保存/受理/回复不同事实；M4开发/M6运营阶段不变。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D058](../requirements/DECISION_MATRIX.md#L68)、[REQ-D058-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L34)、[REQ-D058-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L35)、[REQ-D058-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L36)。

### UIB-P33｜分享选择、结果与访问

- 入口/角色：详情分享入口；当前有权公开分享者及访问者。
- 内容：保留卡片/小程序码/海报三P1产物要求；App替代候选仍待APP-DEC-02，不生成私密token。
- 动作：UIB-A14；组件：UIB-C04, UIB-C08, UIB-C09, UIB-C15。
- 状态和恢复：生成失败明确提示；接收方重新鉴权；审核/删除/到期不绕过详情权限；不用截图当已获许可海报。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D020](../requirements/DECISION_MATRIX.md#L30)、[REQ-D020-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L22)、[REQ-D020-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L23)、[REQ-D020-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L24)、[APP:pending](../reviews/CR-APP-001/PENDING_DECISIONS.md#L27)。

### UIB-P34｜失物联系认领/找回状态

- 入口/角色：失物专区/详情→联系认领；有权当事人。
- 内容：私信核实部分隐藏关键特征；公开只保留必要物品描述和当前状态；不新增公开证件上传或独立担保流程。
- 动作：UIB-A09, UIB-A05；组件：UIB-C04, UIB-C08, UIB-C09, UIB-C10, UIB-C13。
- 状态和恢复：陌生人看不到核验细节；认领/找回最终状态由授权对象事实更新；不凭按钮猜测已找回。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D049](../requirements/DECISION_MATRIX.md#L59)、[D081](../requirements/DECISION_MATRIX.md#L91)。

### UIB-P35｜举报、申诉及必要后台

- 入口/角色：内容举报/本人处罚申诉/授权后台任务；本人/举报者/相应审核任务角色分别授权。
- 内容：必要举报受理/审核/反馈回复；身份材料、匿名映射和私信不能由普通管理员任意读取。
- 动作：UIB-A15, UIB-A17；组件：UIB-C04, UIB-C06, UIB-C07, UIB-C08, UIB-C09, UIB-C16。
- 状态和恢复：最小对象/任务授权、敏感操作再次验证及审计；组织全功能P2，不因出现管理入口扩展首版。
- 通用读取状态：UIB-S03, UIB-S13, UIB-S14, UIB-S15，写操作/业务状态按下述动作与[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)叠加；空态只用于成功零结果，不把错误/无权混作空。
- 依据：[D046](../requirements/DECISION_MATRIX.md#L56)、[D052](../requirements/DECISION_MATRIX.md#L62)、[D058](../requirements/DECISION_MATRIX.md#L68)、[D084](../requirements/DECISION_MATRIX.md#L94)、[REQ-D024-08](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L32)、[REQ-D058-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L35)。

## 可复用组件

| 组件 | 输入与行为 | 状态 / 可访问性 |
|---|---|---|
| UIB-C01 · 五栏导航 | 当前栏、可见性、未读标记；广场/关注/发布/消息/我的；发布打开面板；返回恢复有权页面上下文，不增加重复消息入口。[D030](../requirements/DECISION_MATRIX.md#L40)、[UI:structure](UI_AND_INTERACTION.md#L3) | UIB-S01, UIB-S13, UIB-S14；宣告标签/选中态；未读不只靠颜色；安全区内独立触控区域 |
| UIB-C02 · 搜索/分类/公告 | 关键词、固定分类、来源标记、折叠态；综合为筛选；失物/活动为专区；筛选成功才替换结果；公告区分平台/校园来源。[D025](../requirements/DECISION_MATRIX.md#L35)、[D031](../requirements/DECISION_MATRIX.md#L41)、[D033](../requirements/DECISION_MATRIX.md#L43) | UIB-S01, UIB-S03, UIB-S05, UIB-S06, UIB-S15；横向分类可滚动/读出；搜索有标签；折叠状态可感知 |
| UIB-C03 · 七类信息卡 | 过滤后的作者展示、业务字段、状态、allowed actions；综合单列；图片分类布局不由截图强行定；卡片联系进入会话，详情参与进入意向，两者各自命名。[D032](../requirements/DECISION_MATRIX.md#L42)、[D038](../requirements/DECISION_MATRIX.md#L48)、[UI:cards](UI_DESIGN_SYSTEM.md#L144)、[UI:privacy](UI_AND_INTERACTION.md#L11) | UIB-S01, UIB-S11, UIB-S17, UIB-S18, UIB-S19；整体浏览与内部按钮分别命名，避免嵌套误触；匿名作者无真实主页入口 |
| UIB-C04 · 作者与匿名标识 | context display identity、公开身份标签；匿名帖/请求/会话/作者回复只读匿名展示；普通评论者仍正常身份；不缓存真实映射。[D011](../requirements/DECISION_MATRIX.md#L21)、[D043](../requirements/DECISION_MATRIX.md#L53)、[REQ-D011-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L40)、[REQ-D017-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L18) | UIB-S01, UIB-S13, UIB-S17；读出匿名作者身份标记；装饰头像不重复朗读 |
| UIB-C05 · 七类发布面板 | 固定七主类、当前认证状态；选类后进入对应表单；关闭返回触发点；未完成认证进入认证说明，不创建草稿。[D005](../requirements/DECISION_MATRIX.md#L15)、[D022](../requirements/DECISION_MATRIX.md#L32)、[D037](../requirements/DECISION_MATRIX.md#L47) | UIB-S01, UIB-S13, UIB-S14；焦点进入标题、按固定顺序移动、关闭后回到发布按钮 |
| UIB-C06 · 字段/校验 | label、值、必填规则来源、单位、参数标识；标签不由placeholder代替；服务端和前端统一校验；提交后错误定位首项；未定规则显式留待决。[D006](../requirements/DECISION_MATRIX.md#L16)、[PRD:fields](../PRD.md#L56)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3) | UIB-S02, UIB-S07, UIB-S08, UIB-S30；读出标签/必填/错误关系；大字体允许换行和滚动 |
| UIB-C07 · 图片上传/预览 | 附件用途/归属、处理状态、权限；帖子/私信/认证附件隔离；发布需完成安全处理；015添加图仅授权编辑上下文；不从截图裁出生产素材。[D028](../requirements/DECISION_MATRIX.md#L38)、[D081](../requirements/DECISION_MATRIX.md#L91)、[D084](../requirements/DECISION_MATRIX.md#L94)、[REQ-D017-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L20) | UIB-S03, UIB-S11, UIB-S12, UIB-S16, UIB-S13；明确图片序号/用途与移除操作；不能只用加号表达上传 |
| UIB-C08 · 主次按钮及危险确认 | 动作、目标、角色、提交状态；可用性来自身份/对象/状态；重复点击复用操作标识；删除/注销列后果并要求明确确认，不代勾选。[D028](../requirements/DECISION_MATRIX.md#L38)、[D044](../requirements/DECISION_MATRIX.md#L54)、[D088](../requirements/DECISION_MATRIX.md#L98) | UIB-S01, UIB-S07, UIB-S08, UIB-S09, UIB-S13；文字说明禁用原因；不靠颜色表达危险/选择；焦点可见 |
| UIB-C09 · 列表/分页/通用反馈 | 当前查询、可见数据、游标、请求身份；成功空列表与失败/无权限分开；刷新/分页失败保留有权数据；切账号清理；不伪造计数。[D025](../requirements/DECISION_MATRIX.md#L35)、[UI:privacy](UI_AND_INTERACTION.md#L11)、[D088](../requirements/DECISION_MATRIX.md#L98) | UIB-S03, UIB-S04, UIB-S05, UIB-S06, UIB-S15, UIB-S13；状态变化适度宣告；骨架不作真实条目朗读；重试有明确对象 |
| UIB-C10 · 详情与生命周期 | 帖子类型、作者角色、审核/完成/到期状态；角色动作分离；旧链接重新鉴权；完成/到期停止新意向；作者编辑可进入审核，不增加重发。[D007](../requirements/DECISION_MATRIX.md#L17)、[D012](../requirements/DECISION_MATRIX.md#L22)、[D026](../requirements/DECISION_MATRIX.md#L36)、[D028](../requirements/DECISION_MATRIX.md#L38)、[D038](../requirements/DECISION_MATRIX.md#L48) | UIB-S01, UIB-S11, UIB-S12, UIB-S17, UIB-S18, UIB-S19, UIB-S20；标题/状态/作者/正文/动作顺序清晰；长文和图片不遮挡底栏 |
| UIB-C11 · 意向与名额 | 本人申请状态、模式、服务端容量；意向提交与选定分开；活动直接报名/审核报名分别处理，待审不占额；拼车多人代申等待政策，不套用活动规则。[D013](../requirements/DECISION_MATRIX.md#L23)、[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61) | UIB-S08, UIB-S09, UIB-S21, UIB-S22, UIB-S23, UIB-S24, UIB-S30；名额文字给分子/分母及口径；成功反馈不宣布已完成 |
| UIB-C12 · 评论/回复/点赞 | 同帖父评论、过滤后作者、稳定游标；P1楼中楼文本、点赞/取消、至少一种稳定排序、本人/授权删除及必要举报审核；@/图评/高级排序P2。[REQ-D024-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L25)、[REQ-D024-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L26)、[REQ-D024-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L29)、[REQ-D024-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L30)、[REQ-D024-07](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L31)、[REQ-D024-08](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L32) | UIB-S01, UIB-S05, UIB-S07, UIB-S08, UIB-S09, UIB-S11, UIB-S20；回复指向可理解；删除后保留安全引用占位；匿名作者标识可读 |
| UIB-C13 · 消息请求与会话 | 当前成员/匿名上下文、请求状态、消息/附件ACK；未接受请求收发按服务端合同；文本/图片可靠保存和补拉；拉黑举报有效；已发送不表示已读。[REQ-D017-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L16)、[REQ-D017-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L17)、[REQ-D017-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L18)、[REQ-D017-04](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L19)、[REQ-D017-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L20)、[REQ-D017-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L21) | UIB-S22, UIB-S25, UIB-S26, UIB-S27, UIB-S28, UIB-S13；聊天输入不被键盘挡；新消息可感知且不强行打断阅读；匿名提示可读 |
| UIB-C14 · 个人资料/完成与评价 | 允许公开资料、真实完成数、有效评价数；默认关注/点赞轨迹私密；好评率只按已批准有效条数；零样本暂无评价；不显示4.9平均分作为已定规则。[D014](../requirements/DECISION_MATRIX.md#L24)、[D043](../requirements/DECISION_MATRIX.md#L53)、[REQ-D014-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L9)、[REQ-D014-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L13)、[REQ-D014-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L14)、[REQ-D035-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L33) | UIB-S01, UIB-S06, UIB-S13, UIB-S17；统计有文字含义；不凭头像/颜色表达认证；匿名关联不可经统计推断 |
| UIB-C15 · 分享产物 | 访问权、匿名输出、产物类别与平台资格；卡片/小程序码/海报P1保留；APP-DEC-02替代待批；关闭/删除/审核内容不经分享绕过权限。[D020](../requirements/DECISION_MATRIX.md#L30)、[REQ-D020-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L22)、[REQ-D020-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L23)、[REQ-D020-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L24)、[APP:pending](../reviews/CR-APP-001/PENDING_DECISIONS.md#L27) | UIB-S03, UIB-S08, UIB-S13, UIB-S17, UIB-S30；分享按钮有明确产物说明；生成失败可返回；不展示私密token |
| UIB-C16 · 反馈/申诉/必要后台 | 本人对象/处理任务、文本及受限证据；基础反馈私密提交与回复；申诉和审核仅按对象任务授权；不新增公开投票或完整组织后台。[D046](../requirements/DECISION_MATRIX.md#L56)、[D058](../requirements/DECISION_MATRIX.md#L68)、[D084](../requirements/DECISION_MATRIX.md#L94)、[REQ-D058-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L34)、[REQ-D058-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L35) | UIB-S02, UIB-S07, UIB-S08, UIB-S09, UIB-S11, UIB-S12, UIB-S13；状态和回复使用文字；表格/表单键盘可用；不朗读隐藏敏感材料 |

## 动作合同

| 动作 | 前置/目标 | 成功事实与失败恢复 |
|---|---|---|
| UIB-A01 · 浏览/筛选/返回 | 按当前读取权限；登录状态及APP-DEC-01未定部分不擅定游客权限；对应列表/详情，回退到有权来源。[D004](../requirements/DECISION_MATRIX.md#L14)、[D008](../requirements/DECISION_MATRIX.md#L18)、[D025](../requirements/DECISION_MATRIX.md#L35) | 读成功显示当前可见数据；不发写请求；状态：UIB-S13 UIB-S14 UIB-S15 UIB-S17 |
| UIB-A02 · 选类/发布 | 完成所需校园认证；输入有效；文件处理完成；相关待决已落实；选类→专属表单→服务端校验/审核。[D004](../requirements/DECISION_MATRIX.md#L14)、[D006](../requirements/DECISION_MATRIX.md#L16)、[D012](../requirements/DECISION_MATRIX.md#L22)、[D037](../requirements/DECISION_MATRIX.md#L47) | 已发布进详情；待审核显示审核状态；状态：UIB-S07 UIB-S08 UIB-S09 UIB-S11 UIB-S12 UIB-S16 |
| UIB-A03 · 编辑帖子/添加图片 | 作者或相应任务授权者；对象允许编辑；不是访客上传；详情→授权编辑表单。[D028](../requirements/DECISION_MATRIX.md#L38)、[D084](../requirements/DECISION_MATRIX.md#L94) | 保存后重取内容/审核状态，不生成编辑历史或重发；状态：UIB-S07 UIB-S09 UIB-S11 UIB-S13 UIB-S17 |
| UIB-A04 · 删除帖子/评论 | 本人或相应对象/任务授权管理员；明确危险确认；目标详情/评论→确认→服务端删除。[D028](../requirements/DECISION_MATRIX.md#L38)、[REQ-D024-07](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L31) | 安全占位及相关列表刷新；不增加重发；状态：UIB-S09 UIB-S13 UIB-S15 UIB-S20 |
| UIB-A05 · 普通帖标记完成 | 作者及服务端业务状态允许；管理/详情→确认完成。[D007](../requirements/DECISION_MATRIX.md#L17)、[D013](../requirements/DECISION_MATRIX.md#L23)、[REQ-D014-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L9) | 关闭新意向；互评资格另核双方同一完成事实；状态：UIB-S09 UIB-S13 UIB-S18 |
| UIB-A06 · 提交意向 | 当前合格参与者、活跃对象；非作者自响应规则由M0-05/06细化；不确定者不可默认通过；详情→意向面板→提交。[D013](../requirements/DECISION_MATRIX.md#L23)、[D038](../requirements/DECISION_MATRIX.md#L48)、[D088](../requirements/DECISION_MATRIX.md#L98) | 仅本人意向已提交，等待发布者确认；状态：UIB-S09 UIB-S13 UIB-S17 UIB-S18 UIB-S19 UIB-S21 UIB-S22 UIB-S30 |
| UIB-A07 · 确认/拒绝申请 | 发布者/组织者且对象/申请有效；服务端复核容量与权限；申请管理→具体申请。[D013](../requirements/DECISION_MATRIX.md#L23)、[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61) | 已选定或拒绝；既有关系重取，不能推断完成；状态：UIB-S09 UIB-S13 UIB-S21 UIB-S23 UIB-S24 UIB-S30 |
| UIB-A08 · 活动报名/退出 | 服务端确认的认证、活动资格、模式和当前容量；退出按后续合同；活动详情→直接报名或审核申请；本人报名→退出。[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61) | 直接报名成功才加入；审核待批不占名额；退出成功才更新名额；状态：UIB-S09 UIB-S13 UIB-S19 UIB-S21 UIB-S22 UIB-S23 UIB-S24 |
| UIB-A09 · 联系TA/发私信 | 完成必要认证；授权会话；请求、拉黑及匿名上下文均有效；卡片/详情→帖子绑定会话或消息请求。[D004](../requirements/DECISION_MATRIX.md#L14)、[D011](../requirements/DECISION_MATRIX.md#L21)、[D017](../requirements/DECISION_MATRIX.md#L27) | 进入允许的会话；不提交参与意向或确认完成；状态：UIB-S13 UIB-S14 UIB-S22 UIB-S25 UIB-S26 |
| UIB-A10 · 接受/忽略请求 | 请求接收方；当前请求未被撤销/处理；服务端约束；消息请求→处理。[REQ-D017-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L16)、[REQ-D017-04](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L19) | 成功后取当前请求/会话状态；失败不假装已接受；状态：UIB-S09 UIB-S13 UIB-S22 UIB-S25 |
| UIB-A11 · 发送文本/图片 | 认证、会话成员、请求状态与拉黑校验；图片安全处理完成；授权会话→发送。[REQ-D017-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L17)、[REQ-D017-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L20)、[REQ-D017-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L21) | 服务端接收后仅显示已发送；ACK丢失同消息标识重试/补拉；状态：UIB-S09 UIB-S16 UIB-S25 UIB-S26 UIB-S27 UIB-S28 |
| UIB-A12 · 评论/回复/点赞/收藏/关注 | 按已批准身份与对象权限；匿名作者回复保持匿名；可见性和重复写校验；相应内容/关系端点的文档占位，不定义实际URL。[D015](../requirements/DECISION_MATRIX.md#L25)、[D024](../requirements/DECISION_MATRIX.md#L34)、[REQ-D024-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L25)、[REQ-D024-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L26) | 持久确认后更新文本/计数；分页稳定；失败回退或等待核对；状态：UIB-S07 UIB-S09 UIB-S11 UIB-S13 UIB-S15 |
| UIB-A13 · 提交/查看评价 | 双方分别确认同一合格完成记录；当前真实参与者；每人每记录至多一条有效对方评价；我的评价→有资格记录→1至5星→提交。[REQ-D014-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L10)、[REQ-D014-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L11)、[REQ-D014-05](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L13)、[REQ-D014-06](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L14) | 4/5星好评，按有效评价条数分母；零样本暂无评价；不新增平均分；状态：UIB-S07 UIB-S09 UIB-S13 UIB-S30 |
| UIB-A14 · 分享 | 内容当前可访问；匿名输出/素材许可/相应平台能力已核验；APP-DEC-02替代未批；分享卡片/码/海报（具体替代不在本轮选择）。[REQ-D020-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L22)、[REQ-D020-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L23)、[REQ-D020-03](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L24)、[APP:pending](../reviews/CR-APP-001/PENDING_DECISIONS.md#L27) | 生成与打开均重验可见性；不含私密令牌；状态：UIB-S09 UIB-S13 UIB-S17 UIB-S30 |
| UIB-A15 · 提交反馈/申诉/举报 | 本人或有权主体；附件限授权用途，不使敏感内容公开；私密表单→提交→本人状态。[D046](../requirements/DECISION_MATRIX.md#L56)、[D058](../requirements/DECISION_MATRIX.md#L68)、[REQ-D058-01](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L34)、[REQ-D024-08](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L32) | 真实受理后显示状态；不把举报已提交说成处罚已生效；状态：UIB-S07 UIB-S09 UIB-S11 UIB-S13 |
| UIB-A16 · 注销账号 | 用户本人明确选择公开内容处理；再次验证；相关数据政策已落实；设置→后果/两种公开内容选择→确认。[D044](../requirements/DECISION_MATRIX.md#L54)、[D084](../requirements/DECISION_MATRIX.md#L94) | 仅服务端确认后结束会话；保留/清理按授权政策；状态：UIB-S09 UIB-S13 UIB-S14 UIB-S30 |
| UIB-A17 · 后台审核/反馈处理 | 最小职责、当前任务和对象授权；敏感访问再次验证/审计；必要后台任务列表→对象→决定/回复。[D010](../requirements/DECISION_MATRIX.md#L20)、[D058](../requirements/DECISION_MATRIX.md#L68)、[D084](../requirements/DECISION_MATRIX.md#L94)、[REQ-D058-02](../reviews/M0-02/SUBREQUIREMENT_SCOPE_MATRIX.md#L35) | 只更新授权对象状态；不形成无限匿名映射/私信读取权；状态：UIB-S09 UIB-S11 UIB-S12 UIB-S13 |

与图片/状态组/动作的完整双向索引见[机器规范台账](../reviews/M0-03B/evidence/spec_register.json)。页面字段详见[表单字段规范](M0_03B_FORM_FIELD_SPEC.md)。所有目标行为未运行，不因文档覆盖宣告业务完成。
