# APP-DEC-07｜已确认架构规划与待决项分开记录

**APP-DEC-07 = approved（仅平台规划）**：项目负责人于 2026-10-16 明确确认 Flutter 为 V1.0 Android + iOS 首期主客户端技术；HarmonyOS 为后续第三客户端适配目标，当前不开发、不属于首期实施范围。[决策及来源](HARMONYOS_DECISION.md)。后续启动须另建实施任务、技术评估、测试和人工验收；本次不选定 HarmonyOS 实施方案。

按现有审批/验收分离规则，此项已有负责人明确确认，不新增为 pending。下方 APP-DEC-01～06 六项及其[历史机器台账](evidence/reconcile/pending_decisions.json)原样保留，仍全部 pending_user_approval；本次不批准其任一项、不选择渠道/SDK/预算，不关闭既有风险。本次交付人工验收 not_reviewed，PR #6 Open / Draft / 未合并。

# CR-APP-001 当前待决台账与风险门禁

本轮 `CR-APP-001-RECONCILE` 只整合已发生事实和验证。Flutter + Dart / Android + iOS方向已确认；M0-02 accepted、PR #5 merged、SC-01～SC-06 approved。下列六项仍全部为 **pending_user_approval**，批准人、批准时刻、批准证据均null。建议不等于批准；没有选定渠道、SDK、预算或修改冻结业务范围。

| ID | 仍待批准的具体内容 | 主要依赖/风险门禁 | 当前状态 |
|---|---|---|---|
| APP-DEC-01 | 主账号登录提供方、自有手机号/微信移动应用等组合、实名与校园认证分层及iOS等价隐私登录 | B03；M0-05/06/09及M1实现合同；Apple 4.8例外不凭“校园”推定 | pending_user_approval |
| APP-DEC-02 | SC-04小程序码如何受控替代、卡片/QR/海报的精确物料与阶段/可见性用例 | B04；原三物料P1、M2主要实现/M3联动/M6真实验证不撤销。HTTPS二维码只是候选 | pending_user_approval |
| APP-DEC-03 | 实际地域、个人/组织运营主体、Android渠道及iOS分发方式 | B01/R14；Apple大陆ICP有条件要求、Google Play目标API仅在选该渠道时适用；无渠道选择或备案满足证据 | pending_user_approval |
| APP-DEC-04 | 推送服务、无GMS设备覆盖/兜底、供应商数据流和费用 | B07/R08/R09；站内事实与补拉不依赖服务商送达承诺 | pending_user_approval |
| APP-DEC-05 | 最低OS、真机矩阵、macOS/Xcode构建资源、性能和费用预算 | B05/R11/R13；60 FPS及统计/场景是建议，未实测、未采购；target API不是最低OS | pending_user_approval |
| APP-DEC-06 | Apple匿名聊天用途风险应对、实际审核材料与SC-04受影响合同签署顺序 | B02/B04；不删除匿名P0、不保证过审；若需变更核心业务另走CR | pending_user_approval |

原B01～B07、R08～R14全部 **open**；原M0-00的17风险继续独立保留。B06的注销去身份化留存与Apple删除规则张力仍待核，不因新增ICP/目标API资料被关闭。法规/渠道适用性未决时不签相关实施合同、不采购或上线；本轮只登记缺口。

五文件文本冲突在本分支整合中解决，仅说明文档协调动作已完成；R12的后续版本/来源回退风险继续open，并增加自动负例，不能把“冲突标记清除”当所有治理风险已消除。

当前任务与CR评估人工验收仍not_reviewed；PR #6保持Open/Draft/未合并。正式分发、APP-DEC批准、PR合并和后续阶段均需用户另行授权。[机器台账](evidence/reconcile/pending_decisions.json)与本表一致。
