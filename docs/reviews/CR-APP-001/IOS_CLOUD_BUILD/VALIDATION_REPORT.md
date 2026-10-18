# 云端 iOS 方向登记｜验证与未执行项

本轮只验证文档、来源、受控状态及知识同步。实际执行命令：

- python -B scripts/build_chatgpt_pack.py：使用原生成器重建18源知识快照。
- python -B scripts/check_knowledge.py：结构检查，结果见本轮实际回执。
- python -B docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/validate.py --output docs/reviews/CR-APP-001/IOS_CLOUD_BUILD/evidence/validation_results.json：本轮范围、批准分项/待决、历史字节、原始D/SC/政策/机器证据、26官方来源登记、知识18源正文与哈希、链接/JSON/敏感模式、Git空白和对象完整性检查。实际结果见[JSON](evidence/validation_results.json)，不把脚本存在记成通过。

最终本地HEAD与GitHub实际PR HEAD另输出到仓库外回执，避免把生成时HEAD冒充最终提交。本轮不运行旧阶段的分支专用allowlist校验来覆盖历史证据，不改旧验证脚本。

未执行：真实云端构建、Flutter工程创建或安装、Xcode编译、云模拟器、iPhone/iPad安装与测试、证书/私钥或Apple账号访问、签名、TestFlight/ASC上传、App Store发布、采购、付费开通、生产Secrets/数据操作。没有供应商账号/额度实核，不报告已可用或免费余额。本次人工验收not_reviewed；只创建Draft PR，不合并、不改Ready、不启动M0-11/M1。

保护检查已实际完成：20个其他工作区、6940个跟踪文件及34份原始资料，内容/mtime/HEAD/status保持一致；完整清单仅在仓库外保存。

首次文档检查为11/12：验证报告链接指向本次尚未生成的结果JSON，链接检查发生在输出创建之前。失败结果见[首次失败记录](evidence/validation_initial_failed.json)，仓库外亦保留副本；输出文件生成后完整复验，不删除失败历史。最终结果以下列实际JSON及PR精确HEAD回执为准。

修正后完整文档检查已实际12/12通过，原知识结构检查退出0；精确最终提交仍另复验。保护摘要见[记录](evidence/protected_workspaces.json)，完整原始清单不上传。
