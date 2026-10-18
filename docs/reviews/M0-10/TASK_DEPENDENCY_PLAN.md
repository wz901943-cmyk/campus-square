# M0-10｜任务依赖补充层

原TASK_BACKLOG与任务顺序保留；[dependency_graph.json](evidence/dependency_graph.json)为当前可评审规划。原23任务ID仍在，新增名字只是本地拟细分，不是假GitHub Issue。57节点包括原聚合引用、M0准备、业务拟细分与阶段门禁；节点数不代表完成数。拓扑无环只说明依赖结构，不说明环境就绪/阶段获准。

```mermaid
flowchart LR
 A[M1 会话 后台 告知] --> B[M1 生命周期底座]
 B --> C[M1 私有文件与扫描]
 C --> D[M1 认证与阶段验收]
 D --> E[M2 公告 广场 审核底座]
 E --> F[M2 发帖 响应 举报 分享]
 F --> G[M3 评论 私信图片 可靠消息 举报]
 G --> H[M4 活动 真实双方完成 评价 基础反馈]
 H --> I[M5 实际集成与恢复 发布准备]
 I --> J[M6 经批准真实试运行与反馈]
```

各箭头还受真实适用测试、负责人阶段结论和具体任务启动限制。发布准备不直接授权生产；20外部缺口与新合同缺口另有入口门禁。完整依赖：

| 节点/阶段/性质 | 前置 | 范围与门禁 |
|---|---|---|
| M0-00 / M0 / historical_document | 无 | 任务顺序与治理； |
| M0-01 / M0 / historical_document | M0-00 | 来源基线； |
| M0-02 / M0 / historical_document | M0-01 | 批准范围； |
| M0-03 / M0 / historical_document | M0-01, M0-02 | 已受托验收的UI设计范围； |
| M0-04 / M0 / historical_document | M0-01, M0-02 | 技术基线； |
| M0-05 / M0 / historical_document | M0-02, M0-04 | 权限匿名合同； |
| M0-06 / M0 / historical_document | M0-02, M0-04, M0-05 | API状态合同； |
| M0-07 / M0 / historical_document | M0-02, M0-05 | 用途期限与生命周期； |
| M0-08 / M0 / historical_document | M0-02, M0-04, M0-05, M0-06, M0-07 | 分期数据模型； |
| M0-09 / M0 / historical_document | M0-04, M0-05, M0-07 | 环境外部授权设计； |
| M0-10 / M0 / engineering_task | M0-02, M0-03, M0-06, M0-08, M0-09 | 测试与依赖准备； |
| M0-11 / M0 / engineering_task | M0-04, M0-06, M0-09 | 工程骨架与锁；G09-01,G09-18 |
| M0-12 / M0 / engineering_task | M0-10, M0-11 | 质量与CI入口；G09-01,G09-18 |
| M0-13 / M0 / engineering_task | M0-01, M0-09, M0-10, M0-11 | 真实任务追踪； |
| M0-14 / M0 / engineering_task | M0-08, M0-11, M0-12 | 首批隔离迁移；G09-01,G09-18 |
| M0-15 / M0 / stage_gate | M0-01, M0-02, M0-03, M0-04, M0-05, M0-06, M0-07, M0-08, M0-09, M0-10, M0-11, M0-12, M0-13, M0-14 | M0负责人退出审查； |
| M0-DOC / M0 / legacy_aggregate | M0-00, M0-01, M0-02, M0-03, M0-04, M0-05, M0-06, M0-07, M0-08, M0-09, M0-10 | 原文档任务聚合引用； |
| M0-CONTRACT / M0 / legacy_aggregate | M0-04, M0-05, M0-06, M0-08, M0-10 | 原合同任务聚合引用； |
| M0-REPO / M0 / legacy_aggregate | M0-DOC, M0-11, M0-12, M0-14 | 原工程任务聚合引用； |
| M0-TRACK / M0 / legacy_aggregate | M0-REPO, M0-13 | 原追踪任务聚合引用； |
| M1-SESSION / M1 / business_task | M0-15, M0-REPO, M0-CONTRACT | 登录提供方与自有会话；G09-12,G-IDENTITY |
| M1-ADMIN / M1 / business_task | M0-CONTRACT, M1-SESSION | 最小后台/MFA/受派敏感访问；G09-08,G09-20,G-ADMIN |
| M1-PRIVACY / M1 / business_task | M1-SESSION | 分场景告知/隐私设置/撤权；G09-20 |
| M1-DATA-BASE / M1 / proposed_scope_refinement | M1-SESSION, M1-ADMIN, M1-PRIVACY | 生命周期账本与停止使用/清理底座；G09-20,G-DATA |
| M1-FILE-BASE / M1 / proposed_scope_refinement | M1-SESSION, M1-ADMIN, M1-PRIVACY, M1-DATA-BASE | 私有files与隔离扫描/用途授权；G09-05,G09-06,G09-08,G-FILE |
| M1-VERIFY / M1 / business_task | M1-SESSION, M1-FILE-BASE, M1-DATA-BASE, M1-ADMIN, M1-PRIVACY | 学生/校友最小证明人工认证与转换；G09-12,G09-20,G-DATA |
| M1-EXIT / M1 / stage_gate | M1-VERIFY, M1-ADMIN, M1-PRIVACY, M1-FILE-BASE, M1-DATA-BASE | M1闭环/实际测试及负责人阶段门禁； |
| M2-ANNOUNCE-BASE / M2 / proposed_scope_refinement | M1-EXIT, M1-ADMIN | D033公告最小读写与权限底座；G10-ANNOUNCE |
| M2-FEED / M2 / business_task | M1-EXIT, M1-VERIFY, M0-CONTRACT, M2-ANNOUNCE-BASE | 七类/表单/搜索/详情；G-FORM,G10-SEARCH |
| M2-MOD-BASE / M2 / proposed_scope_refinement | M2-FEED, M1-FILE-BASE, M1-ADMIN | 内容审核版本与失败拒绝底座；G09-07,G-FILE |
| M2-POST / M2 / business_task | M2-FEED, M2-MOD-BASE, M1-DATA-BASE | 已审核文字图片/匿名/编辑完成删除到期；G-FORM,G-FILE,G-DATA |
| M2-MOD / M2 / business_task | M2-POST, M1-ADMIN, M2-MOD-BASE | 发布及复核完整闭环/限流/版本； |
| M2-REPORT / M2 / proposed_scope_refinement | M2-POST, M1-ADMIN, M2-MOD-BASE | 帖子举报/受派处理最小能力； |
| M2-RESPONSE / M2 / business_task | M2-POST | 本人意向及确认/普通完成；G-SCENE |
| M2-SHARE / M2 / proposed_scope_refinement | M2-POST, M1-PRIVACY | 三分享产物主要实现；G09-13 |
| M2-EXIT / M2 / stage_gate | M2-FEED, M2-POST, M2-MOD, M2-REPORT, M2-RESPONSE, M2-SHARE, M2-ANNOUNCE-BASE | M2闭环/实际测试及负责人阶段门禁； |
| M3-SOCIAL / M3 / business_task | M2-EXIT, M2-POST, M1-PRIVACY, M2-SHARE | 核心评论/社交/主页与分享联动； |
| M3-CHAT / M3 / business_task | M2-EXIT, M2-POST, M0-CONTRACT, M1-FILE-BASE | 请求/当前成员/匿名会话/联系限制；G-HISTORY |
| M3-FILES / M3 / proposed_scope_refinement | M3-CHAT, M1-FILE-BASE, M1-DATA-BASE | 私信图片与当前会话授权/撤权；G-FILE |
| M3-RELIABLE / M3 / business_task | M3-CHAT, M3-FILES | 文本/图片持久确认与HTTP/WS补拉去重； |
| M3-NOTIFY / M3 / business_task | M3-SOCIAL, M3-RELIABLE | 站内事实与获准外部推送；G09-15 |
| M3-REPORT / M3 / proposed_scope_refinement | M3-SOCIAL, M3-CHAT, M2-REPORT, M1-ADMIN | 评论/会话必要举报与受派证据； |
| M3-EXIT / M3 / stage_gate | M3-SOCIAL, M3-CHAT, M3-FILES, M3-RELIABLE, M3-NOTIFY, M3-REPORT | M3闭环/实际测试及负责人阶段门禁； |
| M4-LOST / M4 / business_task | M3-EXIT, M2-POST, M3-CHAT | 寻物/招领筛选与私密核验；G-SCENE |
| M4-EVENT / M4 / business_task | M3-EXIT, M2-POST, M1-VERIFY | 两种活动报名/人数/名单与并发；G-SCENE |
| M4-COMPLETION / M4 / proposed_scope_refinement | M3-EXIT, M2-RESPONSE | 真实双方分别确认完成事实； |
| M4-REVIEW / M4 / proposed_scope_refinement | M4-COMPLETION, M1-PRIVACY | 最小评价/有效分母/匿名隔离；G-REVIEW |
| M4-FEEDBACK / M4 / proposed_scope_refinement | M3-EXIT, M1-ADMIN, M1-DATA-BASE | 私密反馈提交/存储/受理/回复； |
| M4-GOV / M4 / business_task | M3-EXIT, M1-ADMIN, M2-MOD, M3-CHAT, M2-REPORT, M3-REPORT, M2-ANNOUNCE-BASE, M4-FEEDBACK | 公告治理/处罚申诉/必要配置；G10-GOV |
| M4-EXIT / M4 / stage_gate | M4-LOST, M4-EVENT, M4-COMPLETION, M4-REVIEW, M4-FEEDBACK, M4-GOV | M4闭环/实际测试及负责人阶段门禁； |
| M5-DATA / M5 / business_task | M4-EXIT, M1-DATA-BASE, M1-FILE-BASE, M0-14 | 跨域生命周期/迁移兼容/真实恢复汇总；G09-11 |
| M5-QUALITY / M5 / business_task | M4-EXIT | 六层回归/安全匿名/容量设备汇总；G09-16 |
| M5-RELEASE / M5 / business_task | M5-DATA, M5-QUALITY | 发布准备/告警/兼容回退/合规报告；G09-02,G09-09,G09-14,G09-17,G09-19,G09-20 |
| M5-EXIT / M5 / stage_gate | M5-RELEASE | M5质量与发布准备负责人门禁； |
| M6-PILOT / M6 / business_task | M5-EXIT, M5-RELEASE | 合法自愿试运行与停止放量；G09-14,G09-17,G09-20 |
| M6-FEEDBACK-OPS / M6 / proposed_scope_refinement | M6-PILOT, M4-FEEDBACK | 真实反馈收集/处理/跟进； |
| M6-EXIT / M6 / stage_gate | M6-PILOT, M6-FEEDBACK-OPS | 真实运行证据与负责人阶段结论； |

聚合M0-DOC/REPO/CONTRACT/TRACK只帮助旧引用对接，不能用“资料已整理”推断真实工程/追踪/CI/迁移已完成。M0-15依赖M0-01～14必要真实证据且必须负责人对具体交付给出结论，不由本轮委托设计验收自批。
