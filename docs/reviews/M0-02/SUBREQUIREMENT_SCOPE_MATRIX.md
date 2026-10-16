# M0-02 首版子范围矩阵（六组范围已批准，任务待人工验收）

原设计基线main：`9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；本次批准登记起点：`06775ecc02c9fd3b8a26d3b8e6f1b9daa8eb52df`。用户明确报告ChatGPT完整六组方案后的“全部同意”，并在当前指令逐项重述和重申批准；依据见[批准记录](evidence/scope_approval_record.json)和[六项规则](evidence/scope_decisions.json)。原批准精确时间和独立URL未知，保持null。

35个稳定ID和11个父D均保留。原14条候选现在全部approved（P1为11条、P2为3条），pending为0；其余21条仍保留既有来源映射性质。获批P2仅代表已批准分期，不算首版交付，也不代表未定义具体设计获批。所有业务实现not_started、业务验证not_run、任务人工验收not_reviewed。

| 子REQ | 子能力 | 当前P | 范围性质 | 阶段 | 依赖/边界 | 验收条件 |
|---|---|---|---|---|---|---|
| REQ-D014-01 | 互助/交易完成事实可追踪 | P1 | 源基线映射 | M2/M4 | 双方真实参与记录与完成状态 | 真实完成次数只统计真实有效完成记录；用于评价资格的互助/交易记录须双方分别确认同一完成事实，保留双方/对应响应/行为人/版本；普通帖子完成仍按D007/D013，不由单一confirmed_at、接单或发布者确认申请推断互评资格；完成次数不按评价条数重复计数 |
| REQ-D014-02 | 有效双向评价资格 | P1 | 原候选·已批准 | M4 | SC-01已批准；同一记录双方确认完成、授权身份与后续争议合同 | 仅同一互助/交易记录中分别确认完成的参与双方获得互评资格；每名参与者针对同一符合资格的完成记录最多有效评价对方一次；非参与者、重复及越权拒绝；普通帖子完成规则不变 |
| REQ-D014-03 | 提交与查看最小评价 | P1 | 原候选·已批准 | M4 | SC-01/SC-06已批准；评价资格、5星规则、匿名保护、审核与后续数据政策 | P1支持最小评价提交、展示及记录；使用1至5星并按已批准资格去重；非参与者不能伪造评价；正式无效的争议或撤销评价不计统计；撤销/争议工作流留后续合同，评价与展示不得泄漏匿名身份 |
| REQ-D014-04 | 已完成次数与基础评价记录 | P1 | 原候选·已批准 | M4 | SC-01已批准；真实完成事实、评价记录与主页展示权限 | P1展示有依据的真实完成次数和基础评价记录；完成次数按完成记录而非评价条数统计；仅统计真实有效事实；匿名来源不可经关联、时间或聚合变化推断 |
| REQ-D014-05 | 5星评价及有效评价好评率 | P1 | 原候选·已批准 | M4 | SC-01/SC-06已批准；有效评价资格、唯一性与正式无效判定；争议工作流及数据生命周期后续细化 | 采用1至5星；4星和5星为好评；好评率=有效好评数量÷有效评价总数量×100%；无有效评价只显示“暂无评价”，不显示好评百分比（包括100%）；每名参与者对同一符合评价资格的完成记录最多有效评价对方一次；被正式判定无效的争议或撤销评价不计统计；资格、统计和展示不得暴露匿名发布者真实身份 |
| REQ-D014-06 | 评价匿名隔离与聚合安全 | P0 | 源基线映射 | M4/M5 | M0-05隐私与权限、M0-07数据政策 | 作者真实关联、时间、标签、聚合变化及日志/导出均不能泄漏匿名身份 |
| REQ-D014-07 | 增强信用档案展示（P2分期已批准） | P2 | 原候选·已批准 | 后续 | SC-01已批准P2分期；具体增强设计仍需后续明确，不引入信用算法 | 增强信用档案展示保留为P2，不计首版；本次只批准分期，不批准未定义装饰或排名；不得自行引入信用分、权重、排行榜或扩展统计口径 |
| REQ-D017-01 | 陌生人消息请求与接收设置 | P1 | 源基线映射 | M3 | M0-05权限合同 | 未接受请求的收发受限；拒绝/拉黑有效且不可绕过 |
| REQ-D017-02 | 基础文本私信和持久化 | P1 | 源基线映射 | M3 | 会话模型/内容审核与访问控制 | 成功状态区分本地等待/服务端接收；断线后可补拉，重复消息幂等 |
| REQ-D017-03 | 匿名帖专属会话隔离 | P0 | 源基线映射 | M3 | M0-05匿名DTO与后端授权 | 匿名会话无法由会话成员ID/通知/公开主页关联发布者真实身份 |
| REQ-D017-04 | 聊天拉黑举报与联系隐私 | P0/P1 | 源基线映射 | M3 | 举报最小处理闭环及对象权限 | 拉黑后拒绝发送；举报有受理审计；非参与者不能查看私信 |
| REQ-D017-05 | 私信图片发送/接收 | P1 | 原候选·已批准 | M3 | SC-03已批准P1；M0-05/06/07/08的会话鉴权、私有文件、安全审核及生命周期合同 | P1图片发送/接收仅限授权会话成员；验证真实图片类型与安全检测，隔离审核、EXIF/GPS清理、私有存储及文件生命周期；失败不得送达；离线补拉、ACK丢失重试和幂等可靠性完整适用；具体期限待数据政策明确 |
| REQ-D017-06 | 已纳入范围消息的离线可靠投递 | P0/P1 | 源基线映射 | M3/M5 | SC-03已批准图片P1；文本和图片消息、幂等键、服务端ACK及离线补拉合同 | P1文本和图片均须可靠保存、离线补拉；ACK丢失/重复请求不形成重复消息；不得将服务端接收冒充对方已读；匿名会话隔离、拉黑举报与消息可靠性不延期 |
| REQ-D020-01 | 帖子分享卡片 | P1 | 源基线映射 | M2/M3/M6 | SC-04已批准M2实现主要能力/M3社交联动/M6真实验证；公开可见性、匿名输出与微信条件 | 分享卡片不输出匿名作者身份；审核/删除/过期内容不能绕开详情权限 |
| REQ-D020-02 | 小程序码生成与访问 | P1 | 源基线映射 | M2/M3/M6 | SC-04已批准M2实现主要能力/M3社交联动/M6真实验证；微信主体/接口资格待M0-09及后续真实核验 | 小程序码映射公开可访问资源，不包含私密令牌；联调未完成不得标已测试 |
| REQ-D020-03 | 分享海报及下载 | P1 | 源基线映射 | M2/M3/M6 | SC-04已批准M2实现主要能力/M3社交联动/M6真实验证；素材许可、匿名可见性与图像生成条件 | 海报不泄漏匿名真实身份、敏感位置信息或认证材料；截图核验 |
| REQ-D024-01 | 楼中楼文本评论/回复 | P1 | 原候选·已批准 | M3 | SC-02已批准P1；同帖父评论、身份与服务端对象权限 | 不同帖子父评论ID拒绝；稳定分页；匿名帖作者仍以匿名回复 |
| REQ-D024-02 | 评论点赞与取消 | P1 | 原候选·已批准 | M3 | SC-02已批准P1；认证用户、幂等与私密点赞记录 | 同用户-评论组合去重；计数可靠且不显示默认隐藏的点赞轨迹 |
| REQ-D024-03 | @用户提及 | P2 | 原候选·已批准 | 后续 | SC-02已批准P2；后续提及权限、通知去重及匿名不可定位 | @用户保留为已批准P2，不计首版；不得通过@定位匿名帖作者；未来进入实现前须明确提及权限、通知和反滥用合同 |
| REQ-D024-04 | 图片评论 | P2 | 原候选·已批准 | 后续 | SC-02已批准P2；后续上传隔离、审核、文件权限与EXIF清理 | 图片评论保留为已批准P2，不计首版且不视为删除；未来实现仍须完整权限/审核/删除/异常保护，不因P2削弱安全要求 |
| REQ-D024-05 | 评论作者及匿名作者标识 | P0/P1 | 源基线映射 | M3 | 匿名上下文身份映射与最小DTO | 匿名帖作者回复显示匿名作者；普通参与者不能伪装原帖作者 |
| REQ-D024-06 | 评论排序与稳定分页 | P1 | 原候选·已批准 | M3 | SC-02已批准P1至少一种稳定排序；高级排序P2，稳定次序/分页合同后续细化 | P1至少一种稳定排序，分页无遗漏或重复；@、图片评论及未另行批准的高级排序保留P2，不擅定热度算法或新增首版排序承诺 |
| REQ-D024-07 | 本人/授权管理员删除评论 | P1 | 原候选·已批准 | M3 | SC-02已批准P1；本人/管理员对象和任务权限、引用占位、后续数据政策 | 普通用户仅能删除本人评论，不能删除他人内容；管理员仅按对象/任务授权删除并记录审计；有子回复处理及审核留存策略 |
| REQ-D024-08 | 评论举报及必要内容审核 | P0/P1 | 源基线映射 | M3 | M2/M3最小受理/处理与审计 | 违规文本/图片阻止公开；举报有可追踪处理；不可将审核整体拖至M4 |
| REQ-D035-01 | 我的页面评价入口与真实功能一致 | P1 | 原候选·已批准 | M3/M4 | SC-01已批准P1评价与记录；主页匿名保护、真实接口与状态合同 | “我的”页面提供与P1最小评价提交/展示及记录一致的评价入口；不展示虚假评价详情或虚假好评率；入口、详情和聚合数据不得反向关联匿名身份；实现与业务测试仍待后续实际交付 |
| REQ-D058-01 | 基础意见反馈提交 | P1 | 源基线映射 | M4/M6 | SC-05已批准M4提交/存储/后台处理及回复，M6真实运营；身份、私密访问和数据政策 | 认证用户可提交，服务端校验，保存成功后可查询本人反馈状态；个人信息、安全漏洞等敏感反馈不公开，仅本人及按任务授权处理人员可见，不进入公开建议广场或公开日志 |
| REQ-D058-02 | 后台反馈受理及回复 | P1 | 原候选·已批准 | M4/M6 | SC-05已批准M4受理/回复；管理员任务/对象权限、审计及反馈状态合同 | 管理员仅按任务授权受理/分类/回复并审计；普通用户无后台越权；个人信息、安全漏洞等敏感反馈不公开，仅本人及按任务授权处理人员可见 |
| REQ-D058-03 | 试运营反馈整理与跟进 | P1 | 源基线映射 | M6 | SC-05已批准M4基础反馈开发、M6真实运营收集处理跟进；真实自愿用户及上线门禁 | M4须有基础反馈提交、存储、后台受理及回复的实际开发证据；M6在合法批准后进行真实运营收集、处理和跟进；运营过程不替代M4开发或业务验证；敏感反馈不公开 |
| REQ-D058-04 | 公开建议广场与投票 | P2 | 源基线映射 | 后续 | 基础反馈先交付 | 单独后续任务；首版分母不计公开投票和复杂共创分析 |
| REQ-D045-01 | 基本消息可靠保存 | P0/P1 | 源基线映射 | M3 | D017身份与消息合同 | 持续保存、幂等、补拉和隐私保护为首版底线 |
| REQ-D045-02 | 已读/引用/置顶/免打扰/自动消失 | P2 | 源基线映射 | 后续 | 基本持久聊天 | 增强交互独立跟踪；服务器ACK不得冒充对方已读 |
| REQ-D011-01 | 所有分类匿名发布的跨功能隐私 | P0 | 源基线映射 | M2–M5 | 身份与文件权限 | 主页、关注、评论、评价、分享、通知、私信、日志均验证匿名隔离 |
| REQ-D059-01 | 完整核心版分期界限 | P0/P1/P2 | 源基线映射 | M0–M6 | D098冻结策略 | 首版分母仅批准的P0/P1，不能以100项D作为已实现功能总数 |
| REQ-D098-01 | P0/P1/P2冻结与变更门禁 | P0 | 源基线映射 | M0–M6 | 用户审查候选子范围 | 候选P级不自动批准；核心变更必须有影响分析和明确批准 |
| REQ-D100-01 | 人工审批及阶段退出条件 | P0 | 源基线映射 | M0–M6 | 受控变更+验收证据 | PR合并、结构验证与M0-02人工验收分别记录 |

## 来源、风险与批准映射

父D行号仍指向不变SOURCE_EVIDENCE原段和原消息UUID；本次新分期/统计口径另连批准记录，不能倒写成历史原对话已定义。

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
| REQ-D020-01 | [D020 L842-886](../../requirements/SOURCE_EVIDENCE.md#L842) | F07, R16 | SC-04 | approved |
| REQ-D020-02 | [D020 L842-886](../../requirements/SOURCE_EVIDENCE.md#L842) | F07, R08, R16 | SC-04 | approved |
| REQ-D020-03 | [D020 L842-886](../../requirements/SOURCE_EVIDENCE.md#L842) | F07, R16 | SC-04 | approved |
| REQ-D024-01 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01, R02 | SC-02 | planning_only_not_product_approval |
| REQ-D024-02 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-03 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01, R02 | SC-02 | planning_only_not_product_approval |
| REQ-D024-04 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-05 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R02 | SC-02 | planning_only_not_product_approval |
| REQ-D024-06 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-07 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R01 | SC-02 | planning_only_not_product_approval |
| REQ-D024-08 | [D024 L1027-1070](../../requirements/SOURCE_EVIDENCE.md#L1027) | F02, R06 | SC-02 | planning_only_not_product_approval |
| REQ-D035-01 | [D035 L1560-1620](../../requirements/SOURCE_EVIDENCE.md#L1560) | F01, R01 | SC-01 | planning_only_not_product_approval |
| REQ-D058-01 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09, R05 | SC-05 | approved |
| REQ-D058-02 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09, R05 | SC-05 | approved |
| REQ-D058-03 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09 | SC-05 | approved |
| REQ-D058-04 | [D058 L2615-2663](../../requirements/SOURCE_EVIDENCE.md#L2615) | F09 | SC-05 | planning_only_not_product_approval |
| REQ-D045-01 | [D045 L2031-2078](../../requirements/SOURCE_EVIDENCE.md#L2031) | R02 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D045-02 | [D045 L2031-2078](../../requirements/SOURCE_EVIDENCE.md#L2031) | F08 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D011-01 | [D011 L389-431](../../requirements/SOURCE_EVIDENCE.md#L389) | R02 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D059-01 | [D059 L2667-2710](../../requirements/SOURCE_EVIDENCE.md#L2667) | CF-H07 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D098-01 | [D098 L4506-4561](../../requirements/SOURCE_EVIDENCE.md#L4506) | CF-H05, CF-H07 | 既有冻结/工程约束 | planning_only_not_product_approval |
| REQ-D100-01 | [D100 L4619-4639](../../requirements/SOURCE_EVIDENCE.md#L4619) | CF-H05 | 既有冻结/工程约束 | planning_only_not_product_approval |

阶段批准表示交付安排，绝非已实现/测试；M2/M3/M6分享和M4/M6反馈按[批准后任务映射](APPROVED_TASK_MAPPING.md)解释，原TASK_BACKLOG和历史冲突不改写。未启动后续任务。

## 未完全拆解的继承原子项

D045撤回/删除、聊天搜索、图片预览，D017未读提醒（可交叉查D009/D034），D058 Bug截图/功能建议等继续保留原来源追踪。本次六组批准不对这些残余项擅自新增、删除或重新分P；图片预览/截图附件等具体边界后续明确。35条不等于整个项目首版分母。
