# M0-10｜REQ → 任务 → 六层用例 → 证据

原35稳定子REQ只覆盖重点扩展范围，不能当整个首版分母。原ID、原P级、原阶段和原验收条件保留；[机器矩阵](evidence/requirement_test_matrix.json)逐层给出适用/不适用理由。表级用例只覆盖结构依赖，不能独自满足业务验收；共享策略用例也不等于真实提供方通过。不强凑每条REQ六层各一条，避免虚假覆盖。

| 原REQ/P级/阶段 | 计划任务 | 六层计划用例数量 | 执行状态 |
|---|---|---|---|
| REQ-D014-01 / P1 / M2/M4 | M2-RESPONSE, M4-COMPLETION, M4-EVENT, M4-REVIEW, M5-QUALITY | unit:9, interface:1, database:5, component:0, end_to_end:1, regression:1 | not_run |
| REQ-D014-02 / P1 / M4 | M2-RESPONSE, M4-COMPLETION, M4-REVIEW, M5-QUALITY | unit:5, interface:2, database:5, component:0, end_to_end:1, regression:1 | not_run |
| REQ-D014-03 / P1 / M4 | M4-COMPLETION, M4-REVIEW, M5-QUALITY | unit:4, interface:2, database:5, component:0, end_to_end:1, regression:1 | not_run |
| REQ-D014-04 / P1 / M4 | M2-RESPONSE, M3-SOCIAL, M4-COMPLETION, M4-REVIEW, M5-QUALITY | unit:3, interface:1, database:5, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D014-05 / P1 / M4 | M3-SOCIAL, M4-COMPLETION, M4-REVIEW, M5-QUALITY | unit:5, interface:2, database:5, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D014-06 / P0 / M4/M5 | M2-POST, M3-CHAT, M3-NOTIFY, M3-SOCIAL, M4-COMPLETION, M4-REVIEW, M5-QUALITY | unit:3, interface:2, database:5, component:2, end_to_end:1, regression:1 | not_run |
| REQ-D014-07 / P2 / 后续 | P2后续，仅边界回归 | unit:0, interface:0, database:0, component:0, end_to_end:0, regression:0 | not_run |
| REQ-D017-01 / P1 / M3 | M3-CHAT, M3-FILES, M3-RELIABLE, M3-REPORT, M5-QUALITY | unit:3, interface:2, database:7, component:0, end_to_end:1, regression:1 | not_run |
| REQ-D017-02 / P1 / M3 | M3-CHAT, M3-FILES, M3-RELIABLE, M3-REPORT, M5-QUALITY | unit:0, interface:3, database:8, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D017-03 / P0 / M3 | M2-POST, M3-CHAT, M3-FILES, M3-NOTIFY, M3-RELIABLE, M3-REPORT, M3-SOCIAL, M5-QUALITY | unit:3, interface:4, database:8, component:2, end_to_end:1, regression:1 | not_run |
| REQ-D017-04 / P0/P1 / M3 | M2-REPORT, M3-CHAT, M3-FILES, M3-RELIABLE, M3-REPORT, M4-FEEDBACK, M4-GOV, M5-QUALITY | unit:5, interface:4, database:7, component:1, end_to_end:2, regression:1 | not_run |
| REQ-D017-05 / P1 / M3 | M1-FILE-BASE, M3-CHAT, M3-FILES, M3-RELIABLE, M3-REPORT, M5-QUALITY | unit:2, interface:3, database:8, component:1, end_to_end:1, regression:2 | not_run |
| REQ-D017-06 / P0/P1 / M3/M5 | M1-SESSION, M2-MOD, M2-POST, M3-CHAT, M3-FILES, M3-NOTIFY, M3-RELIABLE, M3-REPORT, M4-EVENT, M5-QUALITY, M6-PILOT | unit:3, interface:2, database:8, component:1, end_to_end:2, regression:2 | not_run |
| REQ-D020-01 / P1 / M2/M3/M6 | M2-FEED, M2-SHARE, M3-NOTIFY, M3-SOCIAL, M5-QUALITY | unit:1, interface:0, database:2, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D020-02 / P1 / M2/M3/M6 | M2-FEED, M2-SHARE, M3-NOTIFY, M3-SOCIAL, M5-QUALITY | unit:1, interface:0, database:2, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D020-03 / P1 / M2/M3/M6 | M2-FEED, M2-SHARE, M3-NOTIFY, M3-SOCIAL, M5-QUALITY | unit:1, interface:0, database:2, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D024-01 / P1 / M3 | M3-REPORT, M3-SOCIAL, M5-QUALITY | unit:2, interface:2, database:3, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D024-02 / P1 / M3 | M3-REPORT, M3-SOCIAL, M5-QUALITY | unit:3, interface:1, database:3, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D024-03 / P2 / 后续 | P2后续，仅边界回归 | unit:0, interface:0, database:0, component:0, end_to_end:0, regression:0 | not_run |
| REQ-D024-04 / P2 / 后续 | P2后续，仅边界回归 | unit:0, interface:0, database:0, component:0, end_to_end:0, regression:0 | not_run |
| REQ-D024-05 / P0/P1 / M3 | M2-POST, M3-CHAT, M3-NOTIFY, M3-REPORT, M3-SOCIAL, M5-QUALITY | unit:4, interface:2, database:3, component:2, end_to_end:1, regression:1 | not_run |
| REQ-D024-06 / P1 / M3 | M3-REPORT, M3-SOCIAL, M5-QUALITY | unit:1, interface:1, database:3, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D024-07 / P1 / M3 | M2-MOD, M2-POST, M3-REPORT, M3-SOCIAL, M5-QUALITY | unit:7, interface:1, database:3, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D024-08 / P0/P1 / M3 | M2-MOD, M2-REPORT, M3-REPORT, M3-SOCIAL, M4-FEEDBACK, M4-GOV, M5-QUALITY | unit:5, interface:1, database:3, component:1, end_to_end:2, regression:1 | not_run |
| REQ-D035-01 / P1 / M3/M4 | M0-14, M3-SOCIAL, M4-COMPLETION, M4-REVIEW, M5-QUALITY | unit:2, interface:0, database:2, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D058-01 / P1 / M4/M6 | M1-SESSION, M4-FEEDBACK, M4-GOV, M5-QUALITY | unit:2, interface:1, database:3, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D058-02 / P1 / M4/M6 | M4-FEEDBACK, M4-GOV, M5-QUALITY | unit:1, interface:2, database:3, component:1, end_to_end:1, regression:1 | not_run |
| REQ-D058-03 / P1 / M6 | M4-FEEDBACK, M6-FEEDBACK-OPS, M6-PILOT | unit:1, interface:0, database:3, component:0, end_to_end:0, regression:1 | not_run |
| REQ-D058-04 / P2 / 后续 | P2后续，仅边界回归 | unit:0, interface:0, database:0, component:0, end_to_end:0, regression:0 | not_run |
| REQ-D045-01 / P0/P1 / M3 | M2-FEED, M2-MOD, M2-POST, M3-CHAT, M3-FILES, M3-RELIABLE, M3-REPORT, M4-EVENT, M5-QUALITY | unit:1, interface:3, database:3, component:1, end_to_end:1, regression:2 | not_run |
| REQ-D045-02 / P2 / 后续 | P2后续，仅边界回归 | unit:0, interface:0, database:0, component:0, end_to_end:0, regression:0 | not_run |
| REQ-D011-01 / P0 / M2–M5 | M0-12, M0-13, M0-15, M1-ADMIN, M1-DATA-BASE, M1-FILE-BASE, M1-PRIVACY, M1-SESSION, M1-VERIFY, M2-FEED, M2-MOD, M2-POST, M2-REPORT, M3-CHAT, M3-FILES, M3-NOTIFY, M3-SOCIAL, M5-DATA, M5-QUALITY, M5-RELEASE, M6-PILOT | unit:6, interface:1, database:5, component:1, end_to_end:2, regression:6 | not_run |
| REQ-D059-01 / P0/P1/P2 / M0–M6 | M0-12, M0-13, M0-15, M1-ADMIN, M1-PRIVACY, M1-SESSION, M1-VERIFY, M2-FEED, M5-QUALITY, M5-RELEASE, M6-PILOT | unit:1, interface:0, database:2, component:0, end_to_end:1, regression:3 | not_run |
| REQ-D098-01 / P0 / M0–M6 | M0-12, M0-13, M0-15, M1-ADMIN, M1-PRIVACY, M1-SESSION, M1-VERIFY, M2-FEED, M5-QUALITY, M5-RELEASE, M6-PILOT | unit:1, interface:0, database:2, component:0, end_to_end:1, regression:3 | not_run |
| REQ-D100-01 / P0 / M0–M6 | M0-12, M0-13, M0-15, M1-ADMIN, M1-PRIVACY, M1-SESSION, M1-VERIFY, M2-FEED, M5-QUALITY, M5-RELEASE, M6-PILOT | unit:1, interface:0, database:2, component:0, end_to_end:1, regression:3 | not_run |

[100D路线](evidence/decision_test_routes.json)另外保留原选择/摘要/P级/阶段与活跃受控补充：D062历史小程序由APP-DEC-07确定Flutter Android/iOS，HarmonyOS后续；分享按SC-04 M2主要实现/M3联动/M6真实验证；反馈按SC-05 M4基础/M6运营。不是重写原D或取消原P1。

P2功能不设首版业务用例/任务，只由REG-SCOPE核边界；不把该负面范围检查算P2已实现。未细化残余合同仍留门禁，不能凭此目录宣称所有100D已经完成全部可执行自动化或100%行为覆盖。
