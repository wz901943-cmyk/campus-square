# M0-06｜API、DTO与业务状态合同

**当前结论：设计交付已通过委托助手验收。** [最终验收与证据](FINAL_ACCEPTANCE.md)列明实际结果及未决实施门禁。

本轮由“好，继续下一步吧”授权，沿用“你帮我验收了就行”的助手验收委托；随后“没合并的就帮我合并了吧”明确授权检查和审查通过后的PR合并。PR #19已复验13/13并普通合并，当前main基准`6e2dfae5b1ecd5cf05c7541d7087c8ab1cdb1091`；旧Draft/未合并文字保留为原时点，不改M0-05原始证据。本轮独立分支`docs/m0-06-api-contracts`，PR以main为base。

| 交付 | 内容 |
|---|---|
| [HTTP与字段合同](HTTP_AND_DTO_CONTRACT.md) | 51项操作的身份/对象/状态、输入输出白名单、拒绝、幂等及门禁 |
| [OpenAPI设计文件](openapi.design.json) / [独立JSON Schema](contract_schemas.json) | 68个封闭字段schema；不是运行API或生产政策冻结 |
| [状态与事务](STATE_AND_TRANSACTION_CONTRACT.md) | 23条状态/事件约束，审核版本、报名容量、真实双方完成事实 |
| [消息与补拉](MESSAGE_AND_ADAPTER_CONTRACT.md) | WS业务帧、stored ACK、跨HTTP/WS幂等、补拉、权限撤销及模拟/真实边界 |
| [场景走查](SCENARIO_WALKTHROUGHS.md) | 40条书面场景；真实接口/WS/数据库并发未运行 |
| [来源与覆盖](SOURCE_AND_REQUIREMENT_TRACEABILITY.md) | 75项来源摘录/哈希，35稳定子REQ逐项映射及P2/平台门禁 |
| [阶段出口](STAGE_EXIT_REPORT.md) / [验证](VALIDATION_REPORT.md) | 已交付与未定分支、实际命令/结果、委托验收和合并停止点 |

合同只细化已定P0/P1的首批形状和安全语义。登录提供方/凭据发行、敏感调阅审批、真实数据用途/期限、部分场景字段/匿名聚合仍有明确门禁；不把JSON Schema通过当业务正确、接口已实现或上线批准。51是设计操作数，68是schema数，示例与负例数量另记，均不作为已实现功能完成率。
