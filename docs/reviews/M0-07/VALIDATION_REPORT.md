# M0-07｜实际验证与限制

完整检查命令：

```powershell
python docs/reviews/M0-07/evidence/validate.py --output D:/suyin/m0-07-tools-20261018/validation_final_local_head.json
```

提交前检查记录路径为 `evidence/validation_preconfirmation.json` 及 `evidence/validation_results.json`。首次完整检查17/18通过，仅报告过早链接尚未生成的结果文件导致链接检查失败；原结果保存在 `evidence/validation_initial_failed.json`，已将报告改为记录路径。首次提交后复验17/18通过，发现场景文档末尾多一个空行，已修复；该次原结果保存在仓库外 `validation_final_local_head_failed.json`。精确最终HEAD复验另存仓库外任务工具目录，避免修改被验证的提交；各记录时点不同，不相互冒充。

检查覆盖不可变基线/旧正文、49项原始来源哈希与行摘录、25类最小化与目的/访问、12类期限起算/单位/待批标记、35REQ阶段/P级、12项文件规则、40条书面场景、58个合成探针、政策门禁、前序风险、4个官方来源、16工作区与34来源文件保护、全部JSON、18源知识包正文/哈希、链接、秘密模式及Git完整性。

58个合成探针实际执行：当前鉴权设计、转发/跨会话/撤权/过期/旧扫描拒绝、证明任务与MFA条件、日志/审计嵌套及自由文本泄漏拒绝、删除账本空洞/冲突/重复/乱序、备份镜像不得延寿及日历月边界。模型明确位于evidence/contract_probe.py，不是生产策略引擎；不证明真实权限、文件扫描、恢复或时间性能。

25类生命周期与15条重点案例为书面审查（共40条），并未执行400条业务流程。负责人已在首次方案审查后明确确认用途与期限；原validation_preconfirmation/results是确认前检查，不改写其pending_owner_policy历史结论。确认后预验收另存validation_preacceptance.json，最终验收检查另存validation_after_acceptance.json，精确HEAD复验保存在仓库外。专业适用性、真实服务、设备与部署均不是本校验器可以批准的事项。

确认后首轮检查另发现已审提案快照移入evidence目录使其相对链接失效；已将原字节快照放回同级目录，批准哈希未变，复验18/18通过。该次原结果留于仓库外 `validation_post_policy_initial_failed.json`。最终设计验收见[最终验收](FINAL_ACCEPTANCE.md)。
