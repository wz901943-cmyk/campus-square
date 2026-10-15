# ChatGPT × Codex × GitHub 知识同步政策

**GitHub main中合并的资料和代码是已生效工程事实；待合并PR必须另标状态。** 产品决定以V1.0原始来源和用户明确批准的受控变更为准。本次用户指定 `D:\suyin\campus_square_v1` 的34份资料为导入来源，又明确授权只整合PR #3管理文档；不能以旧附件、远端旧文件或静态知识包反向覆盖原始本地资料。当前PR尚未合并。

1. Codex 完成具体 Issue 后，保留真实代码、测试日志与必要文档更新；同步更新 PROJECT_PROGRESS.md、HANDOFF.md 与 CHANGELOG.md。
2. 只有用户明确批准后的新产品决策，才能更新 DECISION_LOG.md、PRD、相关技术与验收资料；核心变更用 CR_TEMPLATE.md。
3. 以当前Git根目录为工作目录，先运行 `python scripts/build_chatgpt_pack.py`，再运行 `python scripts/check_knowledge.py`。检查文档链接、来源差异、敏感信息和Git diff后，只在已授权分支提交/推送；PR须人工审查，合并另需用户授权。脚本本身不提交、推送或部署。
4. ChatGPT 项目附件不会随 GitHub 自动刷新：手动替换过期 CHATGPT_KNOWLEDGE_PACK.md；若连接工具可读最新 GitHub，查询时仍要确认分支和版本。
5. 新聊天或新的 Codex 会话，首先阅读 AGENTS.md、PROJECT_CONTEXT.md、DECISION_LOG.md、PROJECT_PROGRESS.md、HANDOFF.md；再看实际 Issue、PR、代码和测试。
6. 无法访问最新仓库时必须说明“仅有静态快照，不能核实最新工程状态”。不要伪造测试、审批、已部署或账户授权。

## 原始来源、活动文档和历史证据

- 原始34份资料不改写；原样导入提交为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`。导入映射为 `repository/*` 到Git根目录、`word/*` 到 `docs/original_word/*`。`docs/archive/` 的旧清单保留原路径及原哈希，不是当前树的清单。
- AGENTS、README、PROJECT_PROGRESS、CHANGELOG是活动管理文档，本次获准在保留V1.0决定基础上整合；它们应如实不同于原始资料。差异和原始/当前SHA-256登记在 [整合记录](docs/sync/PR3_MANAGEMENT_INTEGRATION.md)及 [比较清单](docs/sync/evidence/pr3_source_comparison.json)。不为追求旧哈希而省略实际更新。
- `docs/reviews/M0-00/` 的三份报告、五个证据文件和旧哈希保持不变。历史输出清单的9项按导入提交核验；其中活动进度/日志现有2项不同是有意整合，另外7项仍应匹配。历史“未建立仓库/未创建PR”只描述当时审查，不覆盖现在工程状态。
- 代码、测试、文档、人工验收、批准和部署分别记录。M0-00人工验收与PR #3合并尚未发生，本次同步不是M0-01或M0-13实施。

## 静态知识包的生成基准

现有生成脚本的“Git HEAD”是生成时工作区的检出基准，正文可能包含该基准之后尚未提交的本轮文档修改；不能将它称为快照最终提交或main已合并版本。最终提交使用PR实际head；每个内嵌来源另有哈希索引，检查应核对正文和源文件一致。

脚本的源哈希使用读取文本后统一换行的UTF-8内容；原始字节SHA-256见本次比较清单，两种口径分别核验。本轮只重新生成派生知识包，没有修改生成器或业务代码，没有自动上传ChatGPT附件。现有结构脚本不检查完整语义或业务功能，本轮补充检查结果存入新的验证文件，不覆盖M0-00结果。
