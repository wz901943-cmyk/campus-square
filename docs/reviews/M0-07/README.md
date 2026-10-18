# M0-07｜数据政策、文件与生命周期设计

当前状态：**负责人已明确确认POL-01～08用途与期限，设计交付已通过委托助手最终验收。** 本轮启动与文档审查委托、具体政策确认和合并授权分别记录，见[八项政策](POLICY_PROPOSAL.md)及[原文批准证据](evidence/owner_policy_approval.json)。实际验收以[阶段出口](STAGE_EXIT_REPORT.md)和机器记录为准。

基准为已合并PR #20的 `08d421890bd9161faa66856f0263b9a38ff685f2`；独立分支 `docs/m0-07-data-lifecycle`。PR标题与正文使用中文。D/35REQ/SC/UIC/P级、原图与历史证据保留。

| 文件 | 内容 |
|---|---|
| [用途与期限提案](POLICY_PROPOSAL.md) | 8项明确待确认政策与12类期限、理由及未批行为 |
| [数据分类](DATA_CLASSIFICATION.md) | 25类的最小字段、用途、访问、留存与恢复处理 |
| [文件安全](FILE_SECURITY_CONTRACT.md) | 隔离、真实格式、扫描审核、元数据、授权传输及幂等清理 |
| [权利与注销](RIGHTS_AND_DELETION_CONTRACT.md) | 拒绝非必要授权、撤回、查阅复制更正、D044两选择及共享内容 |
| [备份与恢复](BACKUP_AND_RESTORE_CONTRACT.md) | 有限备份谱系、删除账本、恢复前重放及故障停止条件 |
| [SDK与客户端](CLIENT_AND_THIRD_PARTY_BOUNDARY.md) | 照片/推送/缓存、最小化及未决供应商与未成年人门禁 |
| [来源与覆盖](SOURCE_TRACEABILITY.md) | 原始行摘录/哈希、35REQ不改、官方来源和适用性限制 |
| [场景走查](SCENARIO_WALKTHROUGHS.md) | 书面场景与有针对性的合成反例；不冒充真实服务测试 |
| [阶段验收边界](STAGE_EXIT_REPORT.md) / [验证报告](VALIDATION_REPORT.md) | 实际结果、政策待确认、独立人验与运行未做项 |

本任务不建业务接口/数据库、不收集真实材料、不接外部SDK、不执行真实删除、迁移、购买或部署。不启动M0-08/M1；用途/期限已获项目方确认，但真实资料收集仍受处理依据、主体/告知、专业核验、服务与身份门禁约束。
