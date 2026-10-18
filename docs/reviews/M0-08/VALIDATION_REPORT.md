# M0-08｜验证方法、真实结果与限制

完整校验命令：

```powershell
python docs/reviews/M0-08/evidence/validate.py --output D:/suyin/m0-08-tools-20261018/validation_final_local_head.json
```

提交前检查分别存`evidence/validation_preacceptance.json`与`evidence/validation_results.json`。精确最终本地/远端/合并HEAD复验保存仓库外任务工具目录，避免修改被验证提交；以各记录的execution_head、worktree_changes_present及时间为准。当前通过组数以实际JSON为准，不预填结果。

校验覆盖560份基准文件/旧正文、71项原始来源哈希与行摘录，80实体/558列/131外键/161项含临时CHECK的结构化目录，27首批静态依赖、7分类/11表单、51API、35REQ/P级、29事务合同，M0-07政策/批准快照保留、前序合并与平台门禁、17工作区/34来源文件保护、4份PostgreSQL17官方资料、JSON/链接/18源知识包/秘密模式及Git完整性。

`evidence/model_probe.py`实际运行64个合成检查：目录变异拒绝缺同域外键/NULL绕过/P2/不合法FK候选键/正文审计；关系样例拒绝跨帖/会话/文件owner/用途、错任务回复、同人双方、自评/星级/重复有效评价、报名成员串用户、审核版本/结果缺字段、过期幂等元数据；两个加入顺序与重复取消验证容量代数。它只覆盖所声明的模型规则，不连接PostgreSQL、不解析SQL、不验证数据库类型实现、权限服务、真实锁/隔离/触发器或恢复。

45条MC场景是书面走查，不计作45个真实业务测试。未运行DDL、Alembic、空库升级、FK/CHECK实际拒绝、并发/死锁重试、性能计划、文件扫描、OS设备或备份恢复。不能由本轮模型通过声称全库migration-ready、真实越权安全、专业合规或上线通过。
