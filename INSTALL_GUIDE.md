# 校园信息广场三端共享知识库｜使用指南

## 1. GitHub
正式仓库：https://github.com/wz901943-cmyk/campus-square。经用户审查合并的 main 为工程权威。五份原始导入 Word 在 docs/original_word/；源码与原始证据保存在 docs/requirements/。

## 2. ChatGPT 项目
在“校园信息广场”项目设置中，将 CHATGPT_PROJECT_INSTRUCTIONS.md 的正文复制至项目指令。上传当前 CHATGPT_KNOWLEDGE_PACK.md，并按需上传五份 Word、UI 参考图。不要上传整个旧 ZIP 替代新目录；项目附件通常不会自动随 GitHub 变更刷新。

## 3. Codex
在 Windows 将 campus-square 仓库克隆到本地，以根目录作为工作目录，并让 Codex 先阅读 prompts/CODEX_NEW_SESSION.md 与 AGENTS.md。先核对 git status、分支、Issue/PR、源文件和工程进度，后执行具体授权任务。

## 4. 每次完成开发或批准新设计后
```bash
python scripts/check_knowledge.py
python scripts/build_chatgpt_pack.py
git diff --check
```
人工查看差异后提交、开 PR，按批准流程合并。将新版 CHATGPT_KNOWLEDGE_PACK.md 手动替换到 ChatGPT 项目，或在受支持模式下直接读取已合并仓库文件。

## 5. 重要边界
- 不允许把“有文档”当成“功能已开发、测试或上线”。
- 生产部署、真实数据删除、破坏性迁移、敏感权限变更等须明确批准。
- 同步脚本只在本地修改快照，不自动向 GitHub/ChatGPT 发送文件。
- 旧路径 suyin/campus_square_v1 仅在历史 commit 中保留；导入的原始哈希清单见 docs/archive/，它对应迁移前的路径。
