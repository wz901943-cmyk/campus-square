# 证据保存与适用限制

统一入口将安全结果元数据写入 `.quality-results/<group>.json`，包含实际命令、退出码、耗时、原始输出长度/哈希、检出HEAD、GitHub运行号、锁输入与明确的not_run边界。任一非零/工具缺失/异常/网络查询失败均返回失败。原始子进程输出及JUnit只放被忽略的 `.quality-private/`，可能含代码片段，不进入CI artifact、Git或知识包。CI无论成功失败都尝试保存安全JSON，7天保留；引导失败时文件可能不存在，GitHub步骤状态是失败证据，不能凭缺少artifact记通过。

阶段交付将已审查的本机结果另复制到本目录evidence，并绑定输入版本/文件哈希；不覆盖M0-01～11历史记录。初次失败保留，修复后结果另列。GitHub的PR合成merge SHA、PR提交SHA和本地检出基准分别记录；未经实际执行不称精确HEAD重跑。原M0-11的32条命令、Android/iOS构建均属原输入历史，本轮不重贴为新构建。

秘密检查扫描Git当前tracked及未忽略新文件，对私钥、已知token格式、云访问键、带密码URL、长凭据赋值及不应入库私密文件阻断，只输出路径/行号/规则，不输出匹配值。它是有限识别器，不是完整Git历史、任意秘密、真实学生资料或图片/Word/PDF内容审计；无法解码的二进制只计数并保留原哈希，不宣称内容扫描通过。无整文件白名单或静默忽略已知发现。

依赖审计只向既定公开服务发送公开依赖名/版本；无源代码、环境变量或账户凭据上传。结果是查询时刻的已知公告，非无漏洞保证、恶意软件认证或完整供应链审计。Pub的SDK依赖、Flutter/Dart引擎、Android/Gradle/JDK/Xcode及系统组件不在本轮包公告扫描范围。Windows/Linux的Python各有实际分母；npm包含开发依赖；未使用audit fix或忽略漏洞开关。网络/不完整/分页/未知来源拒绝记为通过。

需求链接是M0-12的本地工程映射，不提前建立M0-13真实Issue/Projects/版本追踪系统。六层业务测试仍not_run，数据库和端到端当前无实现而不适用；没有性能/最低OS/iPad正式支持批准。20外部缺口、3合同缺口、14风险及原APP待决保留，M0整体验收、独立人工review和发布批准均未发生。

官方依据：[GitHub安全使用](https://docs.github.com/en/actions/reference/security/secure-use)、[workflow权限与语法](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)、[uv命令与audit](https://docs.astral.sh/uv/reference/cli/)、[OSV批量查询](https://github.com/google/osv.dev/blob/master/docs/api/post-v1-querybatch.md)。Actions精确版本见 `.quality/toolchain.json`；actionlint 1.7.12本地二进制已按官方release提供的SHA-256校验，仅用于本次workflow语法检查，未加入项目运行依赖。
