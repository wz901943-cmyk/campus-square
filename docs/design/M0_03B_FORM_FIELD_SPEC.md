# M0-03B｜七类与子场景表单字段规范

**状态：M0-03B文字规范草案；非产品规则新批准、非实现/真机验收。** 本次只补文字行为与结构，不新增视觉稿、不改38张原图。已批准规则优先；本轮交互细化为待合并文档设计；未批准字段/参数/平台选择明确保持待决。下列UIB编号仅用于文档关联，不是已存在路由、接口或实现。

所有写入同时判断身份、对象权限、业务状态和内容/文件安全；服务端过滤与拒绝是底线，不能只禁用客户端按钮。成功、内容审核、响应确认、双方完成、评价资格是不同事实。图示数字、固定话题及小程序外观不自动扩展产品决定。

## 公共字段

本节不从示例图冻结长度、数量或校验数值。“既定”指已有需求约束；“初稿提议”不等于负责人已批准。表单图中的0/30、0/500、0/200、0/9和示例金额/日期不构成配置。

| 字段 | 必填/可选及来源性质 | 展示、校验与隐私 |
|---|---|---|
| category 分类 | 既定：固定七主类且每帖一主类 | 与面板一致；失物/活动为子场景；服务端拒绝未知类别 |
| title 标题 | 初稿提议：除校园生活外原则必填；生活选填；最终必填表待确认 | 标签与必填说明一致；不能从三联图无红星反推允许空；计数引用PAR-TITLE |
| body 正文 | 既有有效内容要求，具体最短/最长待PAR-BODY | 空白/无有效内容错误就近说明；不回显内部过滤详情 |
| images 图片 | 各类别必填/选填待确认；数量/格式/字节/像素分别待PAR-IMAGES | 校验、隔离审核与EXIF/GPS清理完整适用；失败项可重试/移除，未通过不得公开 |
| anonymous 匿名开关 | 七类支持；旧公共初稿默认关闭 | 用户显式开启，说明帖子/作者回复/绑定会话匿名；不能让普通参与者伪装匿名作者 |
| location 地点 | 按业务场景，预设地点或自定义描述 | 可拒绝定位后手动填写；不是自定义帖子标签，不强制精确定位权限 |
| deadline 截止 | 仅时效场景 | 明确时区与关系，PAR-TIME未定；服务端到期关闭不能靠客户端时钟保证 |
| contact 联系方式 | 优先站内私信，不强制公开电话/微信 | 不能把私密联系方式复制到列表、分享、日志 |

依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D011](../requirements/DECISION_MATRIX.md#L21)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[D023](../requirements/DECISION_MATRIX.md#L33)、[PRD:fields](../PRD.md#L56)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

## 十一个表单变体

### UIB-F01｜跑腿发布

所属主类：校园跑腿；参考：ARCHIVE-THREE-PANEL-V1。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| pickup | 起取地点 | 业务所需，具体必填表待确认 |
| dropoff | 送达地点 | 业务所需 |
| reward | 报酬/费用说明 | 信息字段，不收款 |
| finish_time | 期望完成时间 | 时区、截止关系后续合同 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。起终点、报酬和时效的单位/上限引用待决参数；无红星不能作允许空标题的依据。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-F02｜闲置发布

所属主类：闲置交易；参考：ARCHIVE-THREE-PANEL-V1。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| price | 价格 | 明确金额单位，非支付请求 |
| condition | 成色/物品状态 | 固定选项是否必填待确认 |
| handover | 交接地点/方式 | 不默认公开联系方式 |
| item_images | 物品图 | 必填/数量待配置 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。金额非负等边界及允许零价格由后续参数合同明确，不能自行批准免费/议价新功能；不加担保支付或重新上架。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D023](../requirements/DECISION_MATRIX.md#L33)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-F03｜拼车发布

所属主类：拼车出行；参考：UI-REF-001。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| origin | 出发地 | 业务所需 |
| destination | 目的地 | 业务所需 |
| departure | 出发时间 | 时区及截止关系待合同 |
| capacity | 计划总人数/余量 | 截图含发起人，但跨场景口径未冻结 |
| cost | 费用/AA说明 | 仅信息 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。代申请人数、陪同身份、名额下限及取消规则均待决；不套用活动报名审核合同。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-F04｜求代买/帮带发布

所属主类：代购拼单；参考：UI-REF-032。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| subtype | 求代买/我可以帮带 | 固定子场景，不新建主类 |
| goods | 物品及数量 | 业务所需 |
| purchase_place | 购买/送达地点 | 按子场景 |
| deadline | 截止时间 | 有时效才出现 |
| cost | 预算/报酬说明 | 不收款 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。帮带完整字段图未给出，按同一类别合同补子场景表；切换只保留语义一致公共字段，放弃已填写专属字段须明确确认，不存草稿。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-F05｜拼单发布

所属主类：代购拼单；参考：UI-REF-029。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| goods | 拼单物品 | 业务所需 |
| target_count | 目标参与人数 | 计量单位/发起人计入待决 |
| cost | 价格/费用分摊 | 仅信息 |
| deadline | 截止时间 | 有时效 |
| handover | 交接说明 | 必要 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。目标数量与人数不能混算；达到目标后的状态、取消/人数回退待合同，不承诺平台代购履约。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-F06｜找搭子发布

所属主类：搭子组队；参考：UI-REF-009。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| subtype | 搭子类型 | 预设类型不等于自定义帖子标签 |
| activity | 计划一起做的事 | 有效描述 |
| expected_count | 希望人数 | 图示可不设；精确规则待决 |
| time_frequency | 时间/频率 | 按场景 |
| location | 地点 | 按需 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。普通搭子与在线活动报名分开；切换活动不沿用不兼容名额，用户明确确认后切换，不自动产生申请关系。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D050](../requirements/DECISION_MATRIX.md#L60)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

### UIB-F07｜活动发布

所属主类：搭子组队；参考：UI-REF-024。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| activity_name | 活动名称 | 既有D050所需 |
| start_end | 活动时间/时段 | 顺序/时区/结束必填待细化 |
| location | 活动地点 | D050所需 |
| capacity | 人数上限 | D050所需，具体边界待参数 |
| admission | 直接报名/审核报名 | 已批准两种模式；默认仅历史建议 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。直接报名成功才入正式名单；审核申请待批不占正式名额；服务端判容量与状态；人数含发起人仍是图示口径需合同确认。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D050](../requirements/DECISION_MATRIX.md#L60)、[D051](../requirements/DECISION_MATRIX.md#L61)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-F08｜普通求助发布

所属主类：其他求助；参考：UI-REF-023。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| help_type | 求助类型 | 按预设子场景 |
| description | 求助描述 | 必要有效内容 |
| location | 地点 | 按需 |
| deadline | 截止时间 | 有时效才出现 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。不新增紧急专区或付费置顶；敏感资料不公开；奖励若有仅为信息，不强制收集私有联系方式。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D006](../requirements/DECISION_MATRIX.md#L16)、[D013](../requirements/DECISION_MATRIX.md#L23)、[D018](../requirements/DECISION_MATRIX.md#L28)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-F09｜寻找失物发布

所属主类：其他求助；参考：UI-REF-036。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| item_type | 物品类别 | 预设类别 |
| lost_time | 丢失时间 | 可表达已知范围，精确规则待合同 |
| lost_place | 丢失地点 | 不公开过细敏感行踪 |
| traits | 物品特征 | 保留部分私密核验特征 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。寻物/招领是专区子场景，不能成为第八主类；证件号/二维码/完整核验特征不得公开。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D049](../requirements/DECISION_MATRIX.md#L59)、[D081](../requirements/DECISION_MATRIX.md#L91)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-F10｜拾物招领发布

所属主类：其他求助；参考：UI-REF-013。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| item_type | 物品类别 | 预设类别 |
| found_time | 拾得时间 | 按已知情况 |
| found_place | 拾得地点 | 公开粒度受限 |
| custody | 保管/领取说明 | 避免公开精确敏感核验信息 |

标题：原则必填，沿用公共初稿的待确认提议；未视为冻结。联系认领经私密会话核实；不在公开表单收集或展示他人完整身份号、手机号、校园卡号。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D049](../requirements/DECISION_MATRIX.md#L59)、[D081](../requirements/DECISION_MATRIX.md#L91)、[FORM:rules](PUBLISH_FORM_COMMON_SPEC.md#L27)。

### UIB-F11｜校园生活发布

所属主类：校园生活；参考：UI-REF-033。公共字段全部适用，按场景明确是否显示。

| 专属字段 | 含义 | 当前规则及边界 |
|---|---|---|
| title | 标题 | 图示/初稿选填 |
| body | 正文 | 必要有效内容 |
| topics | 预设话题 | 固定字典、可编辑和P级待决，不能自由新增 |

标题：校园生活标题选填（图示/公共初稿）。保留图示预设话题观察；不得据此新增自由标签/自定义主页/推荐算法；话题名单未批准不得写成已冻结枚举。
状态：未编辑/本地错误/上传失败/提交中/结果未知/成功/审核中/拒绝/权限或登录失效；详细恢复按[状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)执行。
依据：[D005](../requirements/DECISION_MATRIX.md#L15)、[D022](../requirements/DECISION_MATRIX.md#L32)、[D023](../requirements/DECISION_MATRIX.md#L33)、[D024](../requirements/DECISION_MATRIX.md#L34)、[FORM:fields](PUBLISH_FORM_COMMON_SPEC.md#L3)。

## 提交与编辑时序

1. 进入时核验身份与对象编辑权，展示字段用途、必填说明和已允许参数；权限不足时不加载私密旧值。
2. 填写时可在当前会话内校验；切子场景前说明将丢弃哪些不兼容字段，用户明确同意后再切。不会产生草稿箱。
3. 提交时先前端检查，随后服务端独立检查身份、对象/状态、内容、附件及幂等；提交按钮进入进行中并阻止重复动作。
4. 明确成功才显示成功；正常内容发布进入详情，待审核显示审核说明。作者编辑后的内容按风险重新审核，不能直接继承旧版本审核结果。
5. 超时且结果未知时不立即报失败再生成新请求；查询或用同一操作标识幂等重试，核实后刷新对应结果。
6. 已删除、已完成、已到期、名额冲突或权限变更时停止不再允许的写入；保留允许范围内的错误说明与返回路径，不提供重新上架或离线队列。

## 尚未冻结的参数交接

| 参数 | 单位/用途 | 后续节点 / 当前性质 |
|---|---|---|
| PAR-TITLE · 标题长度 | 字符/计数口径待定 | M0-04/06；UI-REF-001等0/30不是批准值；value=null / not_frozen |
| PAR-BODY · 正文长度 | 字符/计数口径待定 | M0-04/06；0/500仅样例；value=null / not_frozen |
| PAR-INTENT · 意向留言长度 | 字符/计数口径待定 | M0-04/06；0/200仅样例；value=null / not_frozen |
| PAR-IMAGES · 图片数量与文件限制 | 每帖/消息数、字节、像素、类型分别定 | M0-04/06/07；最多9张为旧建议，不当已批准上限；value=null / not_frozen |
| PAR-TIME · 时间/时区/截止关系 | 明确时区、精度、允许范围 | M0-04/06；不从截图示例锁定默认日期；value=null / not_frozen |
| PAR-MONEY · 金额/报酬/分摊 | 货币、精度、范围、是否允许零另定 | M0-04/06；仅信息不收款，不从样例定上下限；value=null / not_frozen |
| PAR-CAPACITY · 人数/代申请占额 | 人/份/组及是否含发起人分场景 | M0-05/06/08；活动已有规则保留，跨场景仍待决；value=null / not_frozen |
| PAR-RETRY · 超时/退避/重试窗口 | 毫秒/秒及上限 | M0-04/06；写入结果未知始终用同一幂等标识核对；value=null / not_frozen |
| PAR-RATING · 好评率显示精度 | 百分数显示精度，公式不变 | M0-06/08；不自定四舍五入或新分母；value=null / not_frozen |
| PAR-ACCESS · 触控/字体/动效预算 | 逻辑尺寸、缩放档、时长分别定 | M0-03后续/M0-04/10；旧px不是Flutter逻辑像素；APP-DEC-05仍待批；value=null / not_frozen |

本轮提供完整的字段责任及状态结构；参数为空并非缺省允许无限制。相关实现前由后续受控任务明确值/来源/版本/前后端约束，未定关键分支不能固化为实际接口。
