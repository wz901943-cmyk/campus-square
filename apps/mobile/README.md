# Flutter 工程骨架

由官方Flutter 3.47.5标签生成，SDK Git/engine/Dart实际配对见 [工具链](../../docs/reviews/M0-11/TOOLCHAIN_AND_LOCKS.md)。只有无外部服务的工程占位文字，没有账号、帖子、聊天或产品UI实现。Android/iOS模板、默认图标和org.example标识均为工程占位，不是产品视觉冻结、真实应用标识或分发配置；未引入第三方登录/推送/图片SDK，也未批准iPad正式支持。

在指定SDK下运行 flutter pub get --enforce-lockfile、flutter analyze --no-pub、flutter test --no-pub。Android debug构建命令为 flutter build apk --debug --no-pub；具体结果以本轮报告为准。iOS须另有已授权macOS/Xcode目标；Windows测试不替代iOS编译或真机测试。模板release调试签名回退已移除，生产签名未配置。最低OS模板值不是APP-DEC-05产品承诺。
