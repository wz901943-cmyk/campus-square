# 2026-10-17｜PR #9 合并后状态入口

PR #9 已于北京时间 2026-10-17 09:53:49 合并；本轮核验 main 为 `9be5e006b4ca301b3eb6e1cc820efd1890b0f1e8`。最新事实与本轮 Draft 文档交付边界见 [独立同步记录](../../sync/POST_PR9_STATUS_SYNC_20261017.md)。

**下方 PR #8/更早的“当前”、旧 main、Open / Draft / 未合并和待审说明仅描述原时点；原正文、历史检查和评估结论保留。本轮未批准 APP-DEC-01～06、未关闭 14 项风险门禁、未启动 M0-03 或客户端开发。文档验证不代表业务/真机/性能/部署/上架通过。**

# 2026-10-17｜PR #8 后当前状态

本轮核验 main **`16c060f7b626d6d8a78d030742943c9a9ed145a4`**；PR #6/#7/#8 均已合并，对应提交与来源见[全局审查记录](POST_PR8_STATE_AUDIT.md)。**CR-APP-001 迁移影响评估项目方接受状态为 accepted**，负责人明确授权的 PR #6 合并已完成；GitHub 原生 APPROVE review 因作者不能自批而未创建，不声称独立 reviewer approval。

Flutter + Dart 首期 Android 与 iOS；HarmonyOS 后续第三客户端适配、当前不开发。M0-02 accepted / PR #5 merged；APP-DEC-01～06 全部 pending_user_approval，SC-04 小程序码替代未批，14 项 B01–B07/R08–R14 门禁仍 open；产品/优先级/架构合同不变。本轮仅独立 Draft 文档 PR 待审，人工验收 not_reviewed，不合并/不改 Ready/不启动 M0-03；文档合并不证明业务、Flutter 构建、真机/性能或部署通过。

**以下为本文件原登记及设计/评估正文：旧“当前”、Open/Draft/未合并、评估 not_reviewed、旧 main/当前任务或“本 PR 待审”按各原时点保留。既定 APP-DEC-07 平台约束仍有效；历史机器台账只证明原事件，当前状态另见上述全局记录，不改写旧证据。**

# APP-DEC-07｜HarmonyOS 后续第三客户端适配规划

所属 CR：CR-APP-001；沿用 [PR #6](https://github.com/wz901943-cmyk/campus-square/pull/6) 与分支 `docs/cr-app-001-flutter-impact`。批准日期：2026-10-16；登记日期：2026-10-17（Asia/Shanghai）。审批对象为平台规划，状态 **approved**；客户端实施不在本次授权内。

## 原话与批准来源

> Flutter 是 V1.0 的主客户端技术，首期开发 Android + iOS；HarmonyOS 作为第三客户端，纳入后续适配目标，但当前不启动 HarmonyOS 开发。

来源为项目负责人（current_user）在本次指令中的正式确认，原消息精确时刻及独立永久 URL 未提供，保持 null。由 Codex 代为登记，不是 Codex 自行作出的架构批准，也不是 GitHub 原生 Approve Review。[机器记录](evidence/harmonyos/decision_record.json)保留批准对象、日期、原文和未授权范围；GitHub 登记通过本分支文件及 PR #6 本次追加说明追踪。

## 编号与治理依据

核对 `DECISION_LOG.md` 新决定模板、`docs/decisions/CHANGE_CONTROL.md`、`docs/reviews/M0-01/STATUS_RECORD_RULES.md` 与 CR `README.md` / `PENDING_DECISIONS.md` / `evidence/reconcile/pending_decisions.json`：现有 APP-DEC 编号连续为 01～06，均为待批实施选择。本次沿用同一体系顺延为 **APP-DEC-07**，没有与既有编号冲突，也没有新建 CR 或 PR。

负责人已明确确认本项架构规划，按指定范围的 `approval_status=approved` 登记，无须再次批准同一规划。APP-DEC-01～06 继续 pending_user_approval，批准人/时刻/证据全部 null。规划批准、实施任务启动、PR 审核、交付人工验收与发布相互独立。

## 决策与实施边界

1. Flutter + Dart 是 V1.0 Android + iOS 首期主客户端技术。
2. HarmonyOS 是 V1.0 后续第三客户端适配目标；当前阶段不开发 HarmonyOS。
3. HarmonyOS 不属于当前 Android/iOS 首期实施范围，不据此提前增加实现。
4. 后续真正启动 HarmonyOS 适配时，须另行建立实施任务、技术评估、测试和人工验收；本项没有选择其实现技术、适配方式、SDK、设备或发布渠道。
5. D001–D100 已冻结产品需求保持不变；不修改原选择/来源、35 子 REQ、SC-01～06、P0/P1/P2 或 M0–M6。
6. 本决策不改变 CR-APP-001 已完成的 Android/iOS 迁移结论，不重新执行 reconcile 或迁移评估，保留原报告和历史证据。
7. 不创建 HarmonyOS 工程，不写 ArkTS/ArkUI，不安装或配置 DevEco Studio / HarmonyOS SDK，不启动 M0-03，不新建 CR/PR，不合并 PR #6，不标记人工验收通过。

## 平台矩阵与架构约束

| 平台 | 状态 |
|---|---|
| Android | V1.0 首期开发 |
| iOS | V1.0 首期开发 |
| HarmonyOS | V1.0 后续适配目标，第三客户端 |
| HarmonyOS 当前开发 | 不启动 |

Android、iOS 与后续 HarmonyOS 共用统一后端 API / 核心业务规则 / 数据模型。认证、权限、帖子、评论、私信等业务合同继续统一；文件、消息、推送等能力不得设计成只能服务 Flutter 的不可替换结构。只保留可替换的架构边界，不为 HarmonyOS 提前实施。当前平台矩阵及逻辑图见[架构活动层](ARCHITECTURE_AND_DEPENDENCIES.md)。FastAPI、Vue 3 和既有隐私/匿名/权限约束不变，APP-DEC-01～06 仍控制相关未决方案。

## 交付与停止点

本轮文档、检查和文件同步见[本次验证报告](HARMONYOS_VALIDATION.md)。交付人工验收 **not_reviewed**，评审人/时刻/证据 null；PR #6 保持 Open / Draft / 未合并。没有客户端实施、业务/真机测试或部署结果。完成登记及必要同步后立即停止，等待项目负责人人工审查。
