# M0-08｜数据模型、约束与迁移边界评审

当前设计交付已通过委托助手验收；实际结论见[最终验收](FINAL_ACCEPTANCE.md)及[阶段出口](STAGE_EXIT_REPORT.md)。负责人“好，下一步吧”启动本轮，沿用已获委托助手验收和检查通过后普通PR合并授权，只限本任务。独立分支`docs/m0-08-data-model`，基准PR #21已合并提交`f3d228e14f151037c3d24a2d4c1d185103fbbbb0`。

| 文件 | 内容 |
|---|---|
| [实体关系总览](ENTITY_RELATIONSHIPS.md) | 80个分期实体及关键关系图；不是80个已实现功能 |
| [首批字段字典](M1_FIELD_DICTIONARY.md) | 27个首批实体的字段、类型、空值、默认、键、基数、索引及门禁 |
| [后续字段字典](LATER_FIELD_DICTIONARY.md) | M2–M5后续实体，不在M0全部迁移 |
| [约束与事务](CONSTRAINT_AND_TRANSACTION_CONTRACT.md) | 131条外键、161条分期结构化行检查、29项事务/权限合同 |
| [表单字段](FORM_FIELD_MAPPING.md) / [操作映射](API_MODEL_MAPPING.md) | 七主类/11变体、51项原API到模型；不扩写接口 |
| [迁移与恢复边界](MIGRATION_BOUNDARY.md) | 8批静态排序、M1文件前置、M2/M3新增目标约束及兼容/恢复 |
| [45条场景](SCENARIO_WALKTHROUGHS.md) | 模型、当前权限、幂等、容量、删除恢复的书面走查 |
| [来源与需求](SOURCE_AND_REQUIREMENT_TRACEABILITY.md) | 71项精确来源、35REQ/P级及初稿差异 |
| [验证报告](VALIDATION_REPORT.md) | 64个合成目录/关系/容量检查、实际完整校验与未执行项 |

字段目录和CHECK使用结构化设计记法，不是可直接运行的DDL。161项包括分期替换的临时行检查，不同时全装；153项普通索引候选未做执行计划，不照单全建。PK/必要UNIQUE与FK属于结构约束；索引顺序/数量须对应查询与实际负载验证。

M0-07用途/期限POL-01～08及批准快照保持；同表多类记录按真实用途选择政策，不取最长RT，也不把持久投递事实按诊断期限清掉。客户端缓存、临时导出/影响评估正文在各自受限域，不为它们新建任意数据库正文副本。

无SQL/Alembic/数据库操作、安装、业务接口或真实数据处理。APP/14风险与G-DATA/G-FILE/G-HISTORY/G-SCENE/G-REVIEW等未决前置保留；本轮结束后停止，不启动M0-09/M1、迁移、购买或部署。
