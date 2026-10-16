# 决策日志（不替代原始 100 项记录）

## 已确定基线
| 编号 | 事项 | 状态 | 权威参照 |
| --- | --- | --- | --- |
| BASE-001 | 第100项 C，V1.0 冻结，M0–M6，核心变更先审批 | 已确认 | 决策矩阵 D100 |
| BASE-002 | 七个一级分类及固定顺序 | 已确认 | PRD、PROJECT_CONTEXT.md |
| BASE-003 | 失物招领归“其他求助”，活动报名归“搭子组队” | 已确认 | PRD / UI 规范 |
| BASE-004 | P0/P1 首版，P2 后续 | 已确认 | PRIORITY_SCOPE.md |
| BASE-005 | 微信原生小程序 + FastAPI + Vue 3，模块化 Monorepo | 已确认 | TECHNICAL_ARCHITECTURE.md |
| BASE-006 | 服务学校当前统一写“本校”，不暗示官方授权 | 已确认 | 原资料补充 |
| BASE-007 | 匿名/私信隔离、内容审核、信息保护及受控生产操作 | 已确认 | AGENTS.md、工程规范 |
| UI-001 | 第二版手绘校园首页为视觉方向基准、局部黄色卫衣白兔、五栏导航 | 风格基准已确认；详细视觉规范仍为初稿、待最终确认 | docs/design/UI_DESIGN_SYSTEM.md |
| UI-002 | V2 产品级 UI 优化应保留视觉语言，具体改动经评审后实施 | 迭代讨论中 | UI 设计稿与后续审批 |
| FORM-DRAFT-001 | 七分类动态发布表单公共字段、流程、审核、隐私和状态处理规范 | 设计初稿，待确认；不可自动视为冻结决策 | docs/design/PUBLISH_FORM_COMMON_SPEC.md |
| META-001 | GitHub 为权威来源，ChatGPT 使用静态知识快照，Codex 读仓库根目录 AGENTS.md | 本次知识管理约定 | SYNC_POLICY.md |

历史 D001–D100 的精确选择与原消息来源，请直接查阅 docs/requirements/DECISION_MATRIX.md 及 SOURCE_EVIDENCE.md。这里不补写不存在的原始投票。

## 变更审批
涉及一级分类、匿名隐私、权限、安全、产品定位、P0/P1 范围或生产数据/上线的变更，先使用 CR_TEMPLATE.md 提交：原因、影响、候选方案、数据迁移/回滚、测试验收与用户明确批准。未批准的 UI 草图或口头设想不能推翻正式基线。

## 新决定记录模板
- 编号及日期：
- 原状态 / 新状态：
- 决策原文及用户确认：
- 影响的 D/REQ、M/P、API/数据/安全：
- CR / Issue / PR / Commit：
- 测试证据及人工验收：


## CR-APP-001 平台方向登记（2026-10-16）

- 原状态：BASE-005/D062微信原生小程序；D068严格模块化Monorepo。
- 新方向：Flutter + Dart Android/iOS独立App；FastAPI和Vue3等职责及既定产品、匿名P0/七分类/五栏/UI/M0–M6保留。方向已由current_user明确确认，原决定精确时刻/独立URL未知保持null，登记日期不冒充原批准时间。
- 授权仅独立迁移评估/文档/真实检查/独立PR；当前工程main尚为原文档。登录提供方、推送、SC-04小程序码替代、地域主体渠道及预算/设备需要后续决策。不能将旧BASE-005文字当当前客户端方向。
- SC-01～SC-06此前“全部同意”批准经PR #5固定HEAD证据核对；未独立取得外部原聊天。产品范围approved，M0-02最终人验not_reviewed；PR #5 open/draft/未合并。保留原评分口径、私信图片P1、评论分期及反馈M4/M6，不导入或改写该PR。
- [评估与CR](docs/reviews/CR-APP-001/README.md)；[来源/审批](docs/reviews/CR-APP-001/evidence/authorization_record.json)；[100D影响](docs/reviews/CR-APP-001/DECISION_IMPACT_MATRIX.md)。原100D和历史来源不改；本评估待人工审查，正式上线未批准，后续任务未授权。
