# M0-02 Codex 续验交接（同任务，不启动M0-03）

GitHub 本分支基线：`9d58836f5fc08e9040b6cb9fa86cccec72de55bc`。本任务获用户在 2026-10-16 当前聊天单独授权。当前已通过连接GitHub创建候选范围文档；**Codex没有在本机运行，下面的命令尚未执行**。

## 执行步骤

1. 遵循根目录 `AGENTS.md` 启动读取顺序，核对 `origin/main`、`docs/m0-02-v1-scope-closure`、实际HEAD和工作区状态。先保护现有未提交改动，必要时使用独立克隆或worktree，禁止覆盖其他工作。
2. 阅读 `docs/reviews/M0-02/` 全部内容，确认35个子REQ、评论8项、分享3项、14条候选P分层未获用户批准；审核每条引用 D、来源行范围、权限及匿名边界，修正错误但不能擅自变更范围。
3. 对实际变更执行适用的完整文档检查，至少按 `SYNC_POLICY.md` 运行：

```powershell
python scripts/build_chatgpt_pack.py
python scripts/check_knowledge.py
python -X utf8 scripts/check_m0_01.py --source-root D:\\suyin\\campus_square_v1
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --check
```

   注意 M0-01检查器是否支持新增M0-02文件须先审阅脚本；不适用项要据实说明，不能强行声称通过。原始本地资料不在当前设备时报告缺口，不自行替换旧来源哈希或猜路径。检查知识包18项源索引、受保护历史文件、来源、文档链接、机密泄漏、删除与范围白名单；保留真实退出码、日志及失败/复验。
4. 将实际执行的版本/环境/命令/结果写入 `VALIDATION_REPORT.md` 和必要的机器证据；更新 `PROJECT_PROGRESS.md`、`HANDOFF.md`、`CHANGELOG.md` 与知识包（仅在真实生成通过时提交）。
5. 在本分支后续commit，并更新既有M0-02 draft PR；不更改 `main`，不自批合并、不实现业务、不启动M0-03。
6. 用户对SC-01～SC-06的取舍批准发生后，才把获批条目的候选状态改为批准并同步活动范围文件；任何未获批项保持待批准。没有批准不宣布M0-02范围闭合或整体验收通过。

## 仍未执行

没有运行本地Git/Python环境、知识包重建、Word渲染、功能测试、微信联调、数据库迁移或生产部署。连接GitHub已只读复验远端9个文件、35条JSON和矩阵对应、修正D045来源行及未误入历史文件；该远端结构检查不能替代上方必需的本地检查。
