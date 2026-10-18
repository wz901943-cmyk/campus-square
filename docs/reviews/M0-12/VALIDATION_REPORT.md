# 当前交付状态｜本地通过，远端发布待明确授权

M0-12本机工程检查已完成，精确工程提交 `501d274421efacf5917229c97402295b9eb3d408` 的20项完整联跑全部通过，含37项Python工程用例与1项Flutter空壳widget；随后仅补充发布状态文档，未改工程代码/锁。真实记录见 [精确工程提交结果](evidence/exact_engineering_head_quality.json)。Flutter CI已核验官方3.47.5标签指向批准的精确提交，并在检出时同时验证标签/提交，以保留SDK版本识别。

Git transport受本机沙箱凭据管理器限制，尚未推送；连接器create_blob又被自动审批拒绝，理由是一般M0-12启动授权未明确涵盖具体内容和私有目标仓库。该操作未执行，未上传blob、未建立远端分支/PR、未触发远端CI，不用其他路径绕过。当前为 `local_quality_passed_remote_publication_pending_approval`；完整待发清单和中文Draft正文存于本地 `D:/suyin/m0-12-tools-20261018/PUBLICATION_PREVIEW.md`。

继续需负责人明确授权：将清单中的完整文件内容发送到既有私有仓库 `wz901943-cmyk/campus-square`，创建Draft PR并运行无秘密基础CI。仍不合并、不改Ready、不自批独立人工review、不进入M0-13或M1。远端CI保持not_run，M0整体验收/上线批准未发生。

以下为发布前检查记录，按各自输入/时点保留。

---

# M0-12 实际验证报告

当前：local_quality_ready_remote_pending。本机最终联跑20项入口全部通过；远端CI尚未运行，待Draft PR创建后的真实回读。此处不登记M0整体验收或独立人工review通过。

- 输入：本轮未提交工程文件，检出基准 `4e4fdd87b6306ae744cec3bd4f8c7d471d70f998`；具体工程文件和锁哈希见 [本机记录](evidence/local_quality_results.json)。该基准不是修改后工程已在main生效的声明。代码输入在执行前采集、结束后核对无变化。
- 命令：`uv run --locked --all-packages python scripts/quality.py --group all`，实际exit 0；20条检查记录全部passed。精确提交/远端SHA在发布后另外复验。
- Python：Ruff格式与静态、Mypy严格类型通过；[37项工程测试](evidence/test_results.json)通过，其中既有smoke 6项、M0-12新增31项，包括原合同正控制、需求关联/匿名字段/秘密输出/CI权限等临时材料负例、非零退出、缺工具、超时和真实CLI失败传播。不是241业务用例的执行结果。
- 管理端：Prettier、TypeScript严格检查、Vite构建通过；只是原空壳，无Vue行为组件、真实后台或业务端到端验证。
- Flutter：Dart格式、Flutter分析、既有1项空壳widget通过；实际临时目录改到被忽略的项目内 `.quality-private/tmp`，不依赖写系统目录。未重新构建APK/iOS、未启动模拟器/真机。
- 契约：M0-06的68个schema、68份合成正例、47份合成拒绝例通过；日期格式校验已显式启用并锁定其依赖；匿名/公开身份白名单检查通过。未运行51项业务API。
- 需求/快照：5类工程检查映射覆盖13份当前代码文件，六层范围分别标注；18份知识来源正文及哈希一致。此为本地工程关联，不替代M0-13。
- 秘密：最终联跑时扫描901个当前Git文件，116个不可解码二进制未做内容扫描；识别器未发现匹配。发布最终扫描另回读新增文档数量；不声称完整历史或PII审计。
- [依赖审计](evidence/advisory_results.json)：Python Windows/Linux目标各59个注册包，npm根锁与admin锁、Pub的23个托管包查询均未报已知漏洞；Pub的3个SDK包明确不在公告扫描中。所有级别漏洞/服务失败均阻断，无忽略或自动audit fix。
- Workflow：官方Actions四份精确SHA核验，actionlint 1.7.12实际exit 0（未安装shellcheck，单独禁用该可选后端并明确记录）；最小只读权限与无持久凭据检查通过。main protected=false，未修改保护或声称强制禁止绕过合并。
- [范围完整性](evidence/scope_integrity.json)：原885文件中867原始字节不变；18个当前工程/管理/派生文件按白名单修改，5份活动文档旧正文逐字节保留；3份旧Python文件除导入顺序外AST相同，旧root npm依赖条目保留。旧合同、模型、原图、来源、M0-01～11历史证据及DECISION_LOG不变。

初次失败与修复：[摘要](evidence/initial_failure_summary.json)、[合成URL被阻断](evidence/initial_fixture_rejection.json)、[Dart环境失败](evidence/initial_dart_environment_failure.json)。初次pytest为13通过/22临时目录错误，随后改为任务内临时目录；初次合同漏启日期校验被联跑阻断，加入FormatChecker及正控制；Flutter组件临时文件复制受限在项目内目录下解决。失败没有改写为当时通过。

本轮仅受托工程审查；独立人工review=not_reviewed，评审人/时刻/证据空。241业务用例not_run、20外部缺口/3合同缺口/14风险及APP门禁保留。中文Draft、不合并，不启动M0-13～15/M1。
