# 2026-10-18｜APP-DEC-05 仅构建资源方向确认

APP-DEC-05总体仍pending_user_approval，仅build_resource_direction子项approved；最低OS、完整矩阵、iPad正式支持、性能/预算、供应商和账号/工具链待定。01/02/03/04/06待批，07原批准保留。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。** [当前登记](IOS_CLOUD_BUILD/README.md)。本轮仅Draft文档PR待人工验收，不合并、不启动开发/云构建/签名或采购。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# 2026-10-17｜PR #9 合并后状态入口

PR #9 已于北京时间 2026-10-17 09:53:49 合并；本轮核验 main 为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`。最新事实与本轮 Draft 文档交付边界见 [独立同步记录](../../sync/POST_PR9_STATUS_SYNC_20261017.md)。

**下方 PR #8/更早的“当前”、旧 main、Open / Draft / 未合并和待审说明仅描述原时点；原正文、历史检查和评估结论保留。本轮未批准 APP-DEC-01～06、未关闭 14 项风险门禁、未启动 M0-03 或客户端开发。文档验证不代表业务/真机/性能/部署/上架通过。**

# 2026-10-17｜PR #8 后当前状态

本轮核验 main **`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6/#7/#8 均已合并，对应提交与来源见[全局审查记录](POST_PR8_STATE_AUDIT.md)。**CR-APP-001 迁移影响评估项目方接受状态为 accepted**，负责人明确授权的 PR #6 合并已完成；GitHub 原生 APPROVE review 因作者不能自批而未创建，不声称独立 reviewer approval。

Flutter + Dart 首期 Android 与 iOS；HarmonyOS 后续第三客户端适配、当前不开发。M0-02 accepted / PR #5 merged；APP-DEC-01～06 全部 pending_user_approval，SC-04 小程序码替代未批，14 项 B01–B07/R08–R14 门禁仍 open；产品/优先级/架构合同不变。本轮仅独立 Draft 文档 PR 待审，人工验收 not_reviewed，不合并/不改 Ready/不启动 M0-03；文档合并不证明业务、Flutter 构建、真机/性能或部署通过。

**以下为本文件原登记及设计/评估正文：旧“当前”、Open/Draft/未合并、评估 not_reviewed、旧 main/当前任务或“本 PR 待审”按各原时点保留。既定 APP-DEC-07 平台约束仍有效；历史机器台账只证明原事件，当前状态另见上述全局记录，不改写旧证据。**

# 2026-10-17｜PR #6 合并后状态覆盖层

> 本节为当前权威状态。下方保留的 PR #6 合并前文字用于历史审计；遇到冲突时以本节为准。

- **PR #6（CR-APP-001）已合并**：2026-10-17T00:36:58Z，普通 Merge 提交 [`b11817290ed7d665cea0a676fcaca0a29582a9de`](https://github.com/wz901943-cmyk/campus-square/commit/b11817290ed7d665cea0a676fcaca0a29582a9de)。
- **PR #7（合并后状态同步）已合并**：2026-10-17T00:51:45Z，提交 [`7f732908a1e54cba6c7bb08c8bd803f2a672b2f3`](https://github.com/wz901943-cmyk/campus-square/commit/7f732908a1e54cba6c7bb08c8bd803f2a672b2f3)。当前核验的 main HEAD 为该提交。
- 项目负责人已接受 CR-APP-001 迁移影响评估并授权合并 PR #6。GitHub 独立 APPROVE review 未创建，因为 PR 作者不能批准自己的 PR；这不改变本对话中项目负责人的明确接受与合并授权。
- **APP-DEC-01～06 全部仍为 `pending_user_approval`**；SC-04 小程序码替代方案未获批准；B01–B07、R08–R14 共 14 项风险门禁全部仍为 `open`；未选择分发渠道。
- PR #6/#7 都是文档交付，不代表 Flutter 客户端已经实现或通过测试。M0-03、客户端工程、业务实现、构建、真机/性能测试、数据库迁移、部署与上架仍未启动/未验收。

---

# APP-DEC-07｜已确认架构规划与待决项分开记录

**APP-DEC-07 = approved（仅平台规划）**：项目负责人于 2026-10-16 明确确认 Flutter 为 V1.0 Android + iOS 首期主客户端技术；HarmonyOS 为后续第三客户端适配目标，当前不开发、不属于首期实施范围。[决策及来源](HARMONYOS_DECISION.md)。后续启动须另建实施任务、技术评估、测试和人工验收；本次不选定 HarmonyOS 实施方案。

按现有审批/验收分离规则，此项已有负责人明确确认，不新增为 pending。下方 APP-DEC-01～06 六项及其[历史机器台账](evidence/reconcile/pending_decisions.json)原样保留，仍全部 pending_user_approval；本次不批准其任一项、不选择渠道/SDK/预算，不关闭既有风险。项目负责人已于 2026-10-17 接受 CR-APP-001 迁移影响评估并授权合并 PR #6；GitHub 独立 APPROVE review 未创建（PR 作者不能批准自己的 PR）。其他客户端实现、业务测试、设备/性能测试、部署及上架验收仍未执行。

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

**历史状态（截至 PR #6 合并前）**：当时 CR 评估人工验收记录为 not_reviewed，PR #6 为 Open/Draft/未合并。该段只用于记录当时状态，不代表当前状态；当前状态见本文件顶部覆盖层。正式分发、APP-DEC-01～06 的批准以及后续开发阶段仍需项目负责人另行明确授权。[机器台账](evidence/reconcile/pending_decisions.json)与本表的六项待决状态及风险门禁一致。
