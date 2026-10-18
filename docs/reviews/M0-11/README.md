# M0-11 当前入口｜工程基础构建与云端模拟器补证

当前工程范围已通过受托助手验收，状态engineering_scope_accepted_ios_simulator_build_verified。[云端构建补证](CLOUD_IOS_BUILD.md)、[当前验收](ACCEPTANCE.md)、[当前验证](VALIDATION_REPORT.md)。iOS模拟器原生编译和产物静态检查已通过，不再把iOS描述为“完全未编译”。本次不含真机/签名、持续CI或后续阶段；PR #26继续Draft且不合并。原始运行记录按时点保留。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# M0-11｜Monorepo、依赖锁与基础构建

负责人“好，开始下一步吧”启动本轮，随后选择“本机隔离搭建（推荐）”。实际基准为PR #25合并提交5da58110a15d63d506c0c440beaad059aad48fe1；独立分支feat/m0-11-engineering-foundation。仅本轮工程骨架与可复现基础构建；不启动M0-12/13/14/15或M1，不自动批准云构建、付费、Apple账号、签名和上线。

[工程范围](SCOPE_AND_ARCHITECTURE.md)、[工具链与锁](TOOLCHAIN_AND_LOCKS.md)、[复现](REPRODUCTION.md)、[本地环境](LOCAL_ENVIRONMENT.md)、[验证](VALIDATION_REPORT.md)、[验收状态](ACCEPTANCE.md)。实际执行记录和失败保存在evidence及本地工具目录；本轮本机检查已完成；iOS原生构建未验证，不填整体双平台通过。

工程目录apps/mobile、apps/admin、services/api、services/worker、packages/contracts、tests、config、ops。当前客户端是Flutter Android/iOS；原M0-00小程序目录文字是历史记录，不在本轮创建小程序或HarmonyOS端。
