# M0-02 首版子范围矩阵（候选，未人工验收）

基线：`9d58836f5fc08e9040b6cb9fa86cccec72de55bc`。任务启动获用户于 2026-10-16 在当前会话明确授权；**本授权不等于对P1/P2候选取舍的批准**。依照 [M0-01追踪规则](../M0-01/REQUIREMENT_TRACEABILITY.md) 建立 `REQ-Dxxx-nn`；原 D001–D100 不修改。机器数据：[subrequirements.json](evidence/subrequirements.json)。

- 本轮已登记 **35** 条子需求，涉及 11 个原 D；候选待批准 **14** 条。其余 21 条为已有基线原则的细化映射，不代表本任务/功能已验收或实现。
- `baseline`：已有能力/总P原则可追溯；不表示逐子项P或阶段已获人工批准；`candidate`：仅是拟议首版/后续划分，需人工决定。涉及混合P的条目不可用本文改写原矩阵。
- 子REQ在本任务文档新实例化，不追写M0-01历史JSON；未来M0-13创建实际Issue前没有实现Issue链接。

| 子REQ | 子能力 | 建议P | 范围性质 | 建议阶段 | 依赖/边界 | 验收条件 |
|---|---|---|---|---|---|---|
| REQ-D014-01 | 互助/交易完成事实可追踪 | P1 | 源基线映射 | M2/M4 | 双方真实参与记录与完成状态 | 每个完成事实保留参与双方/对应响应/行为人/版本；用于产生评价资格的完成事实须由双方分别确认同一互助/交易记录已完成；普通帖子标记完成仍遵守D007/D013，不据此自动授予评价资格；单方confirmed_at、发布者确认申请或接单均不证明双方完成；未双方确认完成不形成评价资格 |
| REQ-D014-02 | 有效双向评价资格 | P1 | 候选·待人工批准 | M4 | 同一记录双方确认完成、授权身份与争议规则 | 只有双方分别确认完成的互助/交易记录才允许参与双方互评；单方申请、接单或单一confirmed_at不得推断评价资格；重复及越权拒绝 |
| REQ-D014-03 | 提交与查看最小评价 | P1 | 候选·待人工批准 | M4 | 评价资格、匿名保护、审核与数据政策 | 提交/撤销/查看权限和恶意内容审核有用例，非参与者不能伪造评价 |
| REQ-D014-04 | 已完成次数与基础评价记录 | P1 | 候选·待人工批准 | M4 | 事实模型和主页展示权限 | 统计仅含真实有效完成；匿名来源不可经关联数据推断 |
| REQ-D014-05 | 好评率定义及显示 | P1 | 候选·待人工批准 | M4 | 评价尺度、分子分母、争议撤销规则需批准 | 无样本不得假设100%；统计公式、分母及争议影响在批准前不进入实现 |
| REQ-D014-06 | 评价匿名隔离与聚合安全 | P0 | 源基线映射 | M4/M5 | M0-05隐私与权限、M0-07数据政策 | 作者真实关联、时间、标签、聚合变化及日志/导出均不能泄漏匿名身份 |
| REQ-D014-07 | 增强信用档案展示（具体增强项待批准） | P2 | 候选·待人工批准 | 后续 | 首版最小评价与事实摘要 | 仅保留增强信用展示候选占位；具体项未定，不将装饰/排名视为原D014已选能力，不自造信用分、复杂权重或排行榜 |
| REQ-D017-01 | 陌生人消息请求与接收设置 | P1 | 源基线映射 | M3 | M0-05权限合同 | 未接受请求的收发受限；拒绝/拉黑有效且不可绕过 |
| REQ-D017-02 | 基础文本私信和持久化 | P1 | 源基线映射 | M3 | 会话模型/内容审核与访问控制 | 成功状态区分本地等待/服务端接收；断线后可补拉，重复消息幂等 |
| REQ-D017-03 | 匿名帖专属会话隔离 | P0 | 源基线映射 | M3 | M0-05匿名DTO与后端授权 | 匿名会话无法由会话成员ID/通知/公开主页关联发布者真实身份 |
| REQ-D017-04 | 聊天拉黑举报与联系隐私 | P0/P1 | 源基线映射 | M3 | 举报最小处理闭环及对象权限 | 拉黑后拒绝发送；举报有受理审计；非参与者不能查看私信 |
| REQ-D017-05 | 私信图片发送/接收 | P1 | 候选·待人工批准 | M3 | M0-07私有文件隔离/审核/EXIF清理 | 图片只向授权会话成员开放；扫描不通过不得送达；撤销与过期策略可测试 |
| REQ-D017-06 | 已纳入范围消息的离线可靠投递 | P0/P1 | 源基线映射 | M3/M5 | 已纳入范围的消息类型、幂等键、服务端ACK、补拉；图片仅在REQ-D017-05获批后适用 | 文本必须可靠保存和补拉；ACK丢失/重复请求不形成重复消息，不得声称对方已读；图片只有REQ-D017-05获批后适用同等可靠性，本文不批准图片首版归属 |
| REQ-D020-01 | 帖子分享卡片 | P1 | 源基线映射 | M2/M6 | 公开可见性与匿名输出、微信能力 | 分享卡片不输出匿名作者身份；审核/删除/过期内容不能绕开详情权限 |
| REQ-D020-02 | 小程序码生成与访问 | P1 | 源基线映射 | M2/M6 | 真实微信主体接口资格待M0-09核验 | 小程序码映射公开可访问资源，不包含私密令牌；联调未完成不得标已测试 |
| REQ-D020-03 | 分享海报及下载 | P1 | 源基线映射 | M2/M6 | 素材许可、匿名可见性、图像生成 | 海报不泄漏匿名真实身份、敏感位置信息或认证材料；截图核验 |
| REQ-D024-01 | 楼中楼文本评论/回复 | P1 | 候选·待人工批准 | M3 | 同帖父评论与服务端对象权限 | 不同帖子父评论ID拒绝；稳定分页；匿名帖作者仍以匿名回复 |
| REQ-D024-02 | 评论点赞与取消 | P1 | 候选·待人工批准 | M3 | 认证用户/幂等键/私密点赞记录 | 同用户-评论组合去重；计数可靠且不显示默认隐藏的点赞轨迹 |
| REQ-D024-03 | @用户提及 | P2 | 候选·待人工批准 | 后续 | 提及权限、通知去重、匿名不可定位 | 不得通过@定位匿名帖作者；如果选择P1必须补提及权限和反滥用设计 |
| REQ-D024-04 | 图片评论 | P2 | 候选·待人工批准 | 后续 | 上传隔离、审核、私有文件和EXIF清理 | 如果首版选择P1，必须增加权限/审核/删除/异常测试，否则保持候选P2 |
| REQ-D024-05 | 评论作者及匿名作者标识 | P0/P1 | 源基线映射 | M3 | 匿名上下文身份映射与最小DTO | 匿名帖作者回复显示匿名作者；普通参与者不能伪装原帖作者 |
| REQ-D024-06 | 评论排序与稳定分页 | P1 | 候选·待人工批准 | M3 | 排序规则+同时间次序 | 至少一种稳定排序，分页无遗漏/重复；多种高级排序另定 |
| REQ-D024-07 | 本人/授权管理员删除评论 | P1 | 候选·待人工批准 | M3 | 对象权限、引用占位、数据政策 | 普通用户仅能删除本人评论，不能删除他人内容；管理员仅按对象/任务授权删除并记录审计；有子回复处理及审核留存策略 |
| REQ-D024-08 | 评论举报及必要内容审核 | P0/P1 | 源基线映射 | M3 | M2/M3最小受理/处理与审计 | 违规文本/图片阻止公开；举报有可追踪处理；不可将审核整体拖至M4 |
| REQ-D035-01 | 我的页面评价入口与真实功能一致 | P1 | 候选·待人工批准 | M3/M4 | D014批准的评价子范围 | 无首版评价则不得展示可用的虚假评价详情；可采用明确的不可用状态经批准 |
| REQ-D058-01 | 基础意见反馈提交 | P1 | 源基线映射 | M4/M6 | 受理范围、隐私、存储和权限 | 认证用户可提交，服务端校验，保存成功后可查询本人反馈状态；个人信息、安全漏洞等敏感反馈不公开，仅本人及按任务授权处理人员可见，不进入公开建议广场或公开日志 |
| REQ-D058-02 | 后台反馈受理及回复 | P1 | 候选·待人工批准 | M4/M6 | 管理员最小权限、反馈状态模型 | 管理员仅按任务授权受理/分类/回复并审计；普通用户无后台越权；个人信息、安全漏洞等敏感反馈不公开，仅本人及按任务授权处理人员可见 |
| REQ-D058-03 | 试运营反馈整理与跟进 | P1 | 源基线映射 | M6 | SC-05待批准的基础反馈开发阶段、真实自愿用户；M4为建议并非已批准前置 | 试运行时能记录处理结果；开发阶段按SC-05明确批准；M6运营过程不能替代基础反馈实际开发证据 |
| REQ-D058-04 | 公开建议广场与投票 | P2 | 源基线映射 | 后续 | 基础反馈先交付 | 单独后续任务；首版分母不计公开投票和复杂共创分析 |
| REQ-D045-01 | 基本消息可靠保存 | P0/P1 | 源基线映射 | M3 | D017身份与消息合同 | 持续保存、幂等、补拉和隐私保护为首版底线 |
| REQ-D045-02 | 已读/引用/置顶/免打扰/自动消失 | P2 | 源基线映射 | 后续 | 基本持久聊天 | 增强交互独立跟踪；服务器ACK不得冒充对方已读 |
| REQ-D011-01 | 所有分类匿名发布的跨功能隐私 | P0 | 源基线映射 | M2–M5 | 身份与文件权限 | 主页、关注、评论、评价、分享、通知、私信、日志均验证匿名隔离 |
| REQ-D059-01 | 完整核心版分期界限 | P0/P1/P2 | 源基线映射 | M0–M6 | D098冻结策略 | 首版分母仅批准的P0/P1，不能以100项D作为已实现功能总数 |
| REQ-D098-01 | P0/P1/P2冻结与变更门禁 | P0 | 源基线映射 | M0–M6 | 用户审查候选子范围 | 候选P级不自动批准；核心变更必须有影响分析和明确批准 |
| REQ-D100-01 | 人工审批及阶段退出条件 | P0 | 源基线映射 | M0–M6 | 受控变更+验收证据 | PR合并、结构验证与M0-02人工验收分别记录 |

全部业务实现 `not_started`、业务测试 `not_run`、人工验收 `not_reviewed`。14条候选保持 `pending`，其余21条也不表示获得本任务人工验收。

阶段与任务依赖均为规划参考；D020三产物M2/M6与原任务M3映射差异（F07）、D058基础开发M4/运营M6（F09）等待SC-04/05批准，不作为既成前置。真实合同/API/数据/用例分别留在M0-05/06/07/08/10；本次没有启动这些任务。

## 来源、风险与候选门禁

父D来源均为 SOURCE_EVIDENCE 的1基行号，绑定上方main基准；每条的原消息ID、关联工程约束来源、风险与任务参考见JSON。

| 子REQ | 父D来源 | 风险/冲突 | 相关决策 | 阶段状态 |
|---|---|---|---|---|
| REQ-D014-01 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | F01, R01, R05 | SC-01 | planning_only_not_product_approval |
| REQ-D014-02 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | F01, R01, R02 | SC-01 | planning_only_not_product_approval |
| REQ-D014-03 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | F01, R01, R02 | SC-01 | planning_only_not_product_approval |
| REQ-D014-04 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | F01, R01, R02 | SC-01 | planning_only_not_product_approval |
| REQ-D014-05 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | F01, R01 | SC-01, SC-06 | planning_only_not_product_approval |
| REQ-D014-06 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | R02 | SC-01 | planning_only_not_product_approval |
| REQ-D014-07 | [D014 L541-599](../../requirements/SOURCE_EVIDENCE.md#L541) | F01, R01 | SC-01 | planning_only_not_product_approval |
| REQ-D017-01 | [D017 L702-745](../../requirements/SOURCE_EVIDENCE.md#L702) | F08, R02 | SC-03 | planning_only_not_product_approval |
| REQ-D017-02 | [D017 L702-745](../../requirements/SOURCE_EVIDENCE.md#L702) | F08, R02 | SC-03 | planning_only_not_product_approval |
| REQ-D017-03 | [D017 L702-745](../../requirements/SOURCE_EVIDENCE.md#L702) | R02 | SC-03 | planning_only_not_product_approval |
| REQ-D017-04 | [D017 L702-745](../../requirements/SOURCE_EVIDENCE.md#L702) | F08, R02, R06 | SC-03 | planning_only_not_product_approval |
| REQ-D017-05 | [D017 L702-745](../../requirements/SOURCE_EVIDENCE.md#L702) | F08, R16 | SC-03 | planning_only_not_product_approval |
| REQ-D017-06 | [D017 L702-745](../../requirements/SOURCE_EVIDENCE.md#L702) | F08, R02 | SC-03 | planning_only_not_product_approval |
| REQ-D020-01 | [D020 L842-886](../../requirements/SOURCE_EVIDENCE.md#L842) | F07, R16 | SC-04 | pending |
| REQ-D020-02 | [D020 L842-886](../../requirements/SOURCE_EVIDENCE.md#L842) | F07, R08, R16 | SC-04 | pending |
| REQ-D020-03 | [D020 L842-886](../../requirements/SOURCE_EVIDENCE.md#L842) | F07, R16 | SC-04 | pending |
| REQ-D024-01 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01, R02 | SC-02 | planning_only_not_product_approval |
| REQ-D024-02 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-03 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01, R02 | SC-02 | planning_only_not_product_approval |
| REQ-D024-04 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-05 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R02 | SC-02 | planning_only_not_product_approval |
| REQ-D024-06 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-07 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-08 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R06 | SC-02 | planning_only_not_product_approval |
| REQ-D035-01 | [D035 L1560-1620](../../requirements/SOURCE_EVIDENCE.md#L1560) | F01, R01 | SC-01 | planning_only_not_product_approval |
| REQ-D058-01 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09, R05 | SC-05 | pending |
| REQ-D058-02 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09, R05 | SC-05 | pending |
| REQ-D058-03 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09 | SC-05 | pending |
| REQ-D058-04 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09 | SC-05 | planning_only_not_product_approval |
| REQ-D045-01 | [D045 L2031-2078](../../requirements/SOURCE_EVIDENCE.md#L2031) | R02 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D045-02 | [D045 L2031-2078](../../requirements/SOURCE_EVIDENCE.md#L2031) | F08 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D011-01 | [D011 L389-431](../../requirements/SOURCE_EVIDENCE.md#L389) | R02 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D059-01 | [D059 L2667-2710](../../requirements/SOURCE_EVIDENCE.md#L2667) | CF-H07 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D098-01 | [D098 L4506-4561](../../requirements/SOURCE_EVIDENCE.md#L4506) | CF-H05, CF-H07 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D100-01 | [D100 L4619-4639](../../requirements/SOURCE_EVIDENCE.md#L4619) | CF-H05 | 既有冻结/工程约束 | planning_only_not_product_approval |

## 未纳入35条的原始子项

本表聚焦本轮争议，不代替完整D追踪。D045撤回/删除、聊天搜索、图片预览，D017未读提醒，以及D058 Bug截图/功能建议等原子项继续保留原决定；不因未单列而取消、自动延期或计入已完成。图片预览/截图附件等具体边界需关联范围与后续合同确认，未读提醒可联查D009/D034。见[独立复核](INDEPENDENT_REVIEW.md)的来源覆盖限制。
