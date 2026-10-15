# ChatGPT × Codex × GitHub 知识同步政策

**GitHub main 中合并的资料及代码是权威工程来源。** 设计变更以确认记录和 CR 为准，不能用旧附件覆盖新分支。

1. Codex 完成具体 Issue 后，保留真实代码、测试日志与必要文档更新；同步更新 PROJECT_PROGRESS.md、HANDOFF.md 与 CHANGELOG.md。
2. 只有用户明确批准后的新产品决策，才能更新 DECISION_LOG.md、PRD、相关技术与验收资料；核心变更用 CR_TEMPLATE.md。
3. 本地运行 python scripts/build_chatgpt_pack.py 和 python scripts/check_knowledge.py，复核差异，提交 Git 并经 PR 审查后合并。
4. ChatGPT 项目附件不会随 GitHub 自动刷新：手动替换过期 CHATGPT_KNOWLEDGE_PACK.md；若连接工具可读最新 GitHub，查询时仍要确认分支和版本。
5. 新聊天或新的 Codex 会话，首先阅读 AGENTS.md、PROJECT_CONTEXT.md、DECISION_LOG.md、PROJECT_PROGRESS.md、HANDOFF.md；再看实际 Issue、PR、代码和测试。
6. 无法访问最新仓库时必须说明“仅有静态快照，不能核实最新工程状态”。不要伪造测试、审批、已部署或账户授权。
