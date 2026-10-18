# M0-11｜Monorepo、依赖锁与基础构建

负责人“好，开始下一步吧”启动本轮，随后选择“本机隔离搭建（推荐）”。实际基准为PR #25合并提交5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。仅本轮工程骨架与可复现基础构建；不启动M0-12/13/14/15或M1，不自动批准云构建、付费、Apple账号、签名和上线。

[工程范围](SCOPE_AND_ARCHITECTURE.md)、[工具链与锁](TOOLCHAIN_AND_LOCKS.md)、[复现](REPRODUCTION.md)、[本地环境](LOCAL_ENVIRONMENT.md)、[验证](VALIDATION_REPORT.md)、[验收状态](ACCEPTANCE.md)。实际执行记录和失败保存在evidence及本地工具目录；本轮本机检查已完成；iOS原生构建未验证，不填整体双平台通过。

工程目录apps/mobile、apps/admin、services/api、services/worker、packages/contracts、tests、config、ops。当前客户端是Flutter Android/iOS；原M0-00小程序目录文字是历史记录，不在本轮创建小程序或HarmonyOS端。
