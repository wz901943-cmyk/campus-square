# APP-DEC-05｜分项确认与受控影响登记

负责人于2026-10-18明确确认：“校园信息广场 V1.0 的 iOS 开发优先采用云端 macOS + Xcode 构建方案，不以购买实体 Mac 为必要前提。”来源为当前任务明确指令；精确消息时刻/永久链接未知保持null；批准人current_user，不编造姓名或独立GitHub APPROVE。

| 项目 | 当前记录 |
|---|---|
| 构建资源方向 | approved，仅cloud macOS + Xcode优先 |
| 主要开发设备 | 现有Windows笔记本，主要Flutter开发由Codex协助 |
| iPhone | 已有，优先未来真机功能测试；型号/OS未知 |
| iPad | 已有，适用兼容性验证；V1.0正式支持仍pending |
| 实体Mac | 当前没有，无立即购买计划；必要时备选 |
| iOS编译/签名/发布 | 保留Apple/macOS/Xcode、会员/证书及分发要求，本轮未实施 |
| APP-DEC-05总体 | pending_user_approval，单列已确认构建方向，不整体approved |
| 其他待批 | Android/iOS最低OS、完整机型/OS矩阵、性能阈值、最终预算、供应商与账号权限、Flutter/Xcode实测锁定组合 |
| 其他APP-DEC | 01/02/03/04/06仍pending_user_approval；07既有平台规划批准保持 |
| 本次文档交付验收 | not_reviewed，评审人、时刻及结论待负责人填写 |

本记录为CR-APP-001资源补充，按D100/D092受控登记，不产生新的产品取舍。D001–D100原表、SC-01～06、35子REQ、P0/P1/P2、Android+iOS首期/HarmonyOS后续、FastAPI/Vue3、匿名/权限/数据政策与UI均保留。

G09-16仍open：“必须先购Mac”不是iOS开发前提；尚缺具体云目标/工具链/费用和真机矩阵。G09-18实际CI权限/配置、G09-19预算及其余外部缺口未满足。B05/R11/R13及其余平台风险继续open。iPad探索性兼容通过也不能关闭正式支持决策。

隐私/安全：本轮无源码发送给构建供应商、无新GitHub App、无Apple账户/证书/私钥访问或Secrets。未来接入须明确只授权目标私有库并评审该库治理资料、源码及制品的处理范围；“只选本库”不代表“只传Flutter目录”。与生产/业务数据和凭据隔离；日志不含学生资料、匿名映射或密钥；签名权限另批。

数据库/API/UI影响：无，无迁移及运行版本回退。文档可通过独立revert PR撤回，不篡改历史；将来变更已确认方向需负责人新决定。本轮不恢复M0-11、不创建Flutter工程/workflow，不购买、注册、签名、分发或合并PR。
