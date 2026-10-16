# M0-02 文档预检与验证限制

日期 2026-10-16；来源 main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；分支 `docs/m0-02-v1-scope-closure`。本轮通过已连接 GitHub 的只读读取核实合并基线和来源，再以当前聊天授权建立独立分支。实际 Codex 本地工作树、Python版本、Git diff、知识包脚本及CI环境**未被此远端接口会话执行或验证**，不得将以下预检冒充这些检查。

## 实际执行的结构预检（GitHub文档生成调用内的JavaScript断言）

- unique_subreq_ids：passed
- valid_parent_d：passed
- source_defined：passed
- comment_eight：passed
- sharing_three：passed
- pending_has_no_approval：passed
- all_not_implemented：passed
- safety_preserved：passed
- all_five_topics：passed

实际统计：35条子REQ；候选待用户批准 14；D024为8条、D020为3条；均未实现/未运行业务测试。生成内容还需在有完整本地仓库的Codex环境重跑规范要求的链接、校验、来源哈希、知识包和秘密扫描；以上预检不是集成/业务测试。

## 未执行或待后续处理

- 没有在本会话运行 `python scripts/build_chatgpt_pack.py` / `python scripts/check_knowledge.py` / `python scripts/check_m0_01.py`；不能宣称知识包已刷新或原始字节完整性已复验。需要在同一分支克隆/隔离工作区完成这项工作并更新报告。
- 未执行本地Git diff --check、完整库链接检查、历史Word/来源哈希复核、秘密检查、业务六层测试、数据库迁移、微信联调、真实设备预览和部署。
- 未来PR合并前必须完成适用检查，保留真实输出及失败/复验记录；不能将本报告作为已达到M0-02完整验收的证明。
- M0-02产品取舍SC-01～SC-06尚待用户批准；按需部分关闭，不得擅自修改冻结P级/DECISION_LOG。

状态：文档候选草案已编制；结构预检通过，但**完整文档验证尚未完成**；`human_acceptance_status=not_reviewed`、`deployment_status=not_run`。

## 追加：GitHub远端回读预检

完成首次候选提交后，通过 GitHub 读取本分支9个文件（五份M0-02文档、子REQ JSON、三份活动文档），实际执行并通过13项有限断言：远端文件可读、JSON可解析、ID唯一、35条ID均在矩阵、D024八项、D020三项、D045证据行2031–2078已修正、14项待批准没有被标已批准、受保护历史文件不在本次变更清单、简单明文密钥模式未命中、CHANGELOG/HANDOFF/PROJECT_PROGRESS均含任务记录。该模式扫描不是完整秘密审计。

GitHub compare回读显示相对main基准 ahead 1（在D045修正和交接补交之前），首次提交仅改九个预定路径，没有删除；后续提交需再次回读真实HEAD/文件列表。这里没有声称运行本地diff、18项知识包检查、完整来源语义对照或业务测试，全部仍待Codex本地续验。续验步骤见 [CODEX_HANDOFF](CODEX_HANDOFF.md)。
