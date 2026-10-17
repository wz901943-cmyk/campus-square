# M0-03B｜M0-03A发现的本轮处理与剩余边界

原M0-03A的13条发现及状态记录均按原字节保留，仍open。本文件说明哪些文字规范已补、哪些仍待产品决定/参数/视觉/许可或真实验证；没有把“文档补齐”当成风险已关闭。用户已委托助手完成常规审查，并授权审查无问题后合并，这不虚构独立人工审查。

| 原发现 / 本轮处置 | 已补规范 | 尚未解决及后续责任 |
|---|---|---|
| UIA-F01 · existing_rule_text_supplied | 评价沿用SC-01/06：1至5星、有效条数好评率、零样本暂无评价；未将4.9解释为新平均分。 [M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md)、[M0_03B_STATE_AND_ROLE_SPEC](../../design/M0_03B_STATE_AND_ROLE_SPEC.md) | 4.9图示原意、显示精度/争议流程与真实匿名安全仍未验证。 |
| UIA-F02 · boundary_text_supplied_policy_pending | 不增加自由帖子标签；预设话题/个人兴趣只保留观察，不批准字典或新增编辑能力。 [M0_03B_FORM_FIELD_SPEC](../../design/M0_03B_FORM_FIELD_SPEC.md)、[M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md) | 字典、可编辑范围与P级仍需负责人决定，不能据合并默许。 |
| UIA-F03 · draft_field_proposal_supplied | 非校园生活标题原则必填、生活选填，明确是公共初稿延续的待确认提议。 [M0_03B_FORM_FIELD_SPEC](../../design/M0_03B_FORM_FIELD_SPEC.md) | 最终字段必填批准未新增；三联图不改，不能从无星号断言可空。 |
| UIA-F04 · role_constraint_supplied | 015添加图仅允许作者/任务授权编辑上下文；访客详情不提供上传。 [M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md)、[M0_03B_STATE_AND_ROLE_SPEC](../../design/M0_03B_STATE_AND_ROLE_SPEC.md) | 原图角色未核实；后续接口/对象权限及文件安全需要真实测试。 |
| UIA-F05 · action_separation_supplied | 联系TA进入会话；我想一起进入意向并等待确认；卡片和详情不强行同一按钮。 [M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md)、[M0_03B_STATE_AND_ROLE_SPEC](../../design/M0_03B_STATE_AND_ROLE_SPEC.md) | 实际导航与服务端合同未实施/未验证。 |
| UIA-F06 · scenario_contract_boundary_pending | 活动两模式/审核待批不占额采用已有规则；拼车代申、普通搭子、拼单人数不复用活动容量。 [M0_03B_FORM_FIELD_SPEC](../../design/M0_03B_FORM_FIELD_SPEC.md)、[M0_03B_STATE_AND_ROLE_SPEC](../../design/M0_03B_STATE_AND_ROLE_SPEC.md) | 陪同身份、重复/取消/占额计数及发起人是否计入仍待决。 |
| UIA-F07 · parameter_references_supplied | 长度/数量/金额/时间、单位与上下限使用参数台账占位，样例数字不冻结。 [M0_03B_FORM_FIELD_SPEC](../../design/M0_03B_FORM_FIELD_SPEC.md) | M0-04/06参数、单位及前后端校验合同未批准/未执行。 |
| UIA-F08 · privacy_states_supplied | 七类匿名、评论/主页/关注/私信/分享/附件的显示及拒绝边界均写入。 [M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md)、[M0_03B_STATE_AND_ROLE_SPEC](../../design/M0_03B_STATE_AND_ROLE_SPEC.md) | 匿名DTO、文件元数据、聚合推断及真实越权测试仍未运行。 |
| UIA-F09 · written_state_contract_supplied | 补齐加载/空/失败/重试/审核/拒绝/完成/到期/删除等状态及恢复动作。 [M0_03B_STATE_AND_ROLE_SPEC](../../design/M0_03B_STATE_AND_ROLE_SPEC.md)、[M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md) | 没有补画新UI或运行应用，视觉/业务状态验收不宣称通过。 |
| UIA-F10 · theme_and_accessibility_contract_supplied | 补主题选择/语义token、字体/触控/键盘/减少动态效果规则，并计算旧候选配色对比度。 [M0_03B_THEME_ACCESSIBILITY_SPEC](../../design/M0_03B_THEME_ACCESSIBILITY_SPEC.md) | 深色色值、具体触控/字体/动效数值仍待明确；未真机/屏幕阅读验证，不称无障碍合规。 |
| UIA-F11 · target_flow_text_supplied | 补搜索、登录认证、评价、反馈、注销、分享、认领联系及必要后台的文字路径。 [M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md) | 无原图页面只记文字规范覆盖；不冒充已有视觉稿、实现或许可。 |
| UIA-F12 · platform_dependencies_preserved | 当前Flutter Android/iOS方向与历史小程序外观区分，相关平台入口标APP待决。 [M0_03B_PAGE_AND_COMPONENT_SPEC](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md)、[M0_03B_THEME_ACCESSIBILITY_SPEC](../../design/M0_03B_THEME_ACCESSIBILITY_SPEC.md) | APP-DEC-01～06仍待批准，未选提供方/推送/分享替代/渠道/预算。 |
| UIA-F13 · asset_provenance_gate_preserved | 局部普通兔子和授权素材使用边界写清，截图不裁切成生产资源。 [M0_03B_THEME_ACCESSIBILITY_SPEC](../../design/M0_03B_THEME_ACCESSIBILITY_SPEC.md) | 独立素材与字体许可凭据仍未提供，不能关闭素材风险或宣告完整M0-03结束。 |

## 当前决策边界

无需重新批准已有SC-01～06；评价继续按已批准好评率、真实完成和匿名保护处理。自由帖子标签仍不增加；标题与具体字典、多人代申请口径和参数只作为明确标记的待确认设计，不能因合并本文件自动升级为产品批准。

完整M0-03仍有深色具体配色/视觉状态、素材许可与阶段验收待完成。M0-04～M0-10的参数、权限、API、数据、状态机、平台及测试合同只列交接，不在本轮启动。完成本轮授权文档审查/合并后停止。
