# 新 ChatGPT / Codex 会话交接

**日期：2026-10-15｜仓库：wz901943-cmyk/campus-square**

## 已确定
- V1.0 产品决策 D001–D100 与五份 Word 已归档。
- 私有 GitHub 仓库已存在，本次整理在 docs/organize-shared-knowledge-v1 分支提交，经 PR 人工审查合并后生效。
- M0 尚未有业务代码；M1–M6 未启动，无任何线上部署、人工产品验收或 CI 业务通过记录。

## 待确认设计资料
- 《校园信息广场 V1.0 · 发布表单公共规范》已入库至 docs/design/PUBLISH_FORM_COMMON_SPEC.md，状态：**设计初稿，待确认**。包含公共字段、八步发布流程、匿名与审核等约束。
- 不要将该初稿等同于新审批通过的冻结范围；进入 M2 发布模块开发前，需按正式需求/历史 D001–D100 核对并取得用户确认。

## 下一步（按顺序）
1. 审查本次知识库结构 PR：确认七分类、来源文档、Word 档案、根目录 AGENTS.md 和同步规则。
2. 合并后，在真实工作目录运行 python scripts/check_knowledge.py 与 python scripts/build_chatgpt_pack.py，并提交生成的最新快照。
3. 将 CHATGPT_PROJECT_INSTRUCTIONS.md 复制到 ChatGPT“校园信息广场”项目指令，替换项目内陈旧知识包附件。
4. Codex 在仓库根目录读取 prompts/CODEX_NEW_SESSION.md；经用户明确授权后开始 M0 工程骨架，建立第一个工程 Issue/PR。

## 会话结束时必须更新
- 时间、作者/会话；仓库、分支和 HEAD SHA；
- 对应 Issue/PR/CR、改动文件；
- 实际执行的命令/测试/证据，失败和风险；
- 未提交修改、未做事项、下一任务与所需审批。

## 停止条件
不得把设计文档当作业务实现。重大需求变更、正式部署、真实数据删除、破坏性数据库操作和生产资源变更须先获用户明确批准。
