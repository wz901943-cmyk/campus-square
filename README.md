# 校园信息广场（campus-square）

本项目为独立运营的校园信息广场微信小程序。当前阶段：**V1.0 设计基线已冻结、知识库已归档、实际小程序与后端业务代码尚未开始**。

## 新会话从这里开始

- ChatGPT：阅读 CHATGPT_PROJECT_INSTRUCTIONS.md 和 CHATGPT_KNOWLEDGE_PACK.md，核查 GitHub 最新 main、Issue、PR 后再判断状态。
- Codex：以本仓库**根目录**为工作目录，先读 AGENTS.md、PROJECT_CONTEXT.md、DECISION_LOG.md、PROJECT_PROGRESS.md、HANDOFF.md，再使用 prompts/CODEX_NEW_SESSION.md。
- GitHub：设计决策、代码、测试和变更记录以经批准合并的仓库版本为准；ChatGPT 项目附件只是静态快照。

## 基线与资料

- 100 项原始决策：docs/requirements/DECISION_MATRIX.md
- 100 项来源证据：docs/requirements/SOURCE_EVIDENCE.md
- 正式 PRD：docs/PRD.md；架构：docs/TECHNICAL_ARCHITECTURE.md；数据库：docs/DATABASE_DESIGN.md
- UI 已确认视觉基线：docs/design/UI_DESIGN_SYSTEM.md
- 五份原始导入的 Word 归档：docs/original_word/
- 进度：PROJECT_PROGRESS.md；交接：HANDOFF.md；受控变更：DECISION_LOG.md 和 CR_TEMPLATE.md

产品七个一级分类固定为：校园跑腿、闲置交易、拼车出行、代购拼单、搭子组队、其他求助、校园生活。失物招领归其他求助；活动报名是搭子组队下的功能场景，不新增一级分类。

## 项目管理 / 同步

阅读 INSTALL_GUIDE.md 与 SYNC_POLICY.md。运行：
```bash
python scripts/check_knowledge.py
python scripts/build_chatgpt_pack.py
```
脚本只检查文件/生成本地知识快照，不会自动提交 Git、刷新 ChatGPT 项目附件或部署服务。

> 历史导入资料已从 suyin/campus_square_v1/repository 整理至根目录；五份 Word 从历史目录迁移至 docs/original_word。初始导入版本仍保留在 Git 历史中，不应把旧版记录的“未创建仓库”当作现状。
