# 新 ChatGPT / Codex 会话交接

**日期：2026-10-15｜仓库：wz901943-cmyk/campus-square**

## 已确定
- V1.0 产品决策 D001–D100 与五份 Word 已归档。
- 私有GitHub仓库已存在；知识库整理PR #1已合并，main核对基准为 `25ce87f5c78bcd4c0fa96eae7febb4583a066ea5`。
- 当前只修正 [PR #3](https://github.com/wz901943-cmyk/campus-square/pull/3)，沿用 `sync/latest-campus-square-v1-20261015` 原分支；原样导入提交为 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`。PR已创建但尚未合并，修正提交以PR实际head为准，不把生成快照时HEAD冒充最终提交。
- 当前工作根目录是本PR的独立worktree：`D:\suyin\sync_runs\20261015-latest-baseline\worktree`。原克隆 `D:\Projects\campus-square` 有其他分支未提交工程文件；不得切换、覆盖或混入。其他设备使用自己的Git根目录，不照搬该Windows路径。
- 原始34份资料位于 `D:\suyin\campus_square_v1`，未修改；管理文档整合差异见 [登记](docs/sync/PR3_MANAGEMENT_INTEGRATION.md)。当前M0-00三份审查材料、17项风险及五个证据文件已在PR分支，仍须人工验收，历史内容与哈希不改。
- M0 尚未有业务代码；M1–M6 未启动，无任何线上部署、人工产品验收或 CI 业务通过记录。

## 待确认设计资料
- 《校园信息广场 V1.0 · 发布表单公共规范》已入库至 docs/design/PUBLISH_FORM_COMMON_SPEC.md，状态：**设计初稿，待确认**。包含公共字段、八步发布流程、匿名与审核等约束。
- 不要将该初稿等同于新审批通过的冻结范围；进入 M2 发布模块开发前，需按正式需求/历史 D001–D100 核对并取得用户确认。

## 下一步（按顺序）
1. 人工审查PR #3的管理文档修正和来源差异，并分别给出本轮验收、PR是否合并及M0-00材料验收结论；三者不自动互相替代。
2. 当前停在待人工验收。本轮未启动M0-01～M0-15或其他开发；后续需用户对具体任务另行授权，不能因PR合并自动启动工程骨架。
3. 新会话按AGENTS顺序读取，再核对远端PR状态、当前分支、HEAD和工作树。需要刷新快照时先运行 `python scripts/build_chatgpt_pack.py`，再运行 `python scripts/check_knowledge.py`；本轮已运行的结果见 [验证记录](docs/sync/evidence/pr3_management_validation.json)。
4. ChatGPT项目指令和附件不会自动更新；仅在用户授权相应外部操作时替换，未操作前保持未同步外部附件状态。

## 会话结束时必须更新
- 时间、作者/会话；仓库、分支和 HEAD SHA；
- 对应 Issue/PR/CR、改动文件；
- 实际执行的命令/测试/证据，失败和风险；
- 未提交修改、未做事项、下一任务与所需审批。

## 停止条件
不得把设计文档当作业务实现。重大需求变更、正式部署、真实数据删除、破坏性数据库操作和生产资源变更须先获用户明确批准。

本轮验证仅为文档、链接、快照、来源与敏感信息检查；实际结果见新验证记录。业务测试、构建、迁移、UI预览均未运行，人工验收人、时间及通过证据为空。旧知识包会被本轮新生成的派生快照替换，但M0-00历史证据不更新。
