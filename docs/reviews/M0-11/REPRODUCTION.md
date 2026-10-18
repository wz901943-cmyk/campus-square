# iOS 首次云端构建的实测补充

负责人在Codemagic个人账户为本私有仓库选择Mac mini M2，项目路径apps/mobile，分支feat/m0-11-engineering-foundation；按PR #26原提交f76f30f执行一次Flutter3.47.5 Debug模拟器构建。实际命令为`flutter build ios --debug --simulator`，Xcode26.6（17F113）成功生成Runner.app，未配置分发签名。该次已发生的操作替代下文“尚未执行”的当时状态。[补证与来源](CLOUD_IOS_BUILD.md)。

本次不自动触发第二次云构建。没有第二次干净云复现或云端锁前后对比证据，不把单次成功称为跨平台字节一致构建。完整原始日志仍未归档。

本地可用`python -B docs/reviews/M0-11/evidence/inspect_ios_artifact.py --archive <本地Runner.app.zip> --expected-sha ba997b71fe2541e44188384842cbabb85146feab5c951899f142e25d77ffbbdc --output <本地输出JSON>`只读核验本次产物CRC、清单、plist和Mach-O平台，不安装/执行应用，不上传ZIP。输出路径不要放入应用或历史证据目录。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 基础复现

先按工具链记录安装精确Python/uv、Node/npm及Flutter配对；安装命令不会批准云/生产、操作真实数据或更换产品决策。当前Windows操作使用本轮工具目录，未永久改系统PATH。uv/npm/Pub/Gradle各自缓存放任务目录，缓存不入Git。

本机PowerShell先在仓库根目录点调用本轮工具链入口，只影响当前会话：

    . ./scripts/use-toolchain.ps1 -ToolsRoot D:/suyin/m0-11-tools-20261018

随后从仓库根目录执行：

    uv sync --locked --all-packages
    uv run --locked --all-packages pytest
    npm ci
    npm --prefix apps/admin ci
    npm run build:admin

Flutter：

    cd apps/mobile
    flutter pub get --enforce-lockfile
    flutter analyze --no-pub
    flutter test --no-pub
    flutter build apk --debug --no-pub

最后一项依赖实际Android SDK/NDK、JDK及Gradle/Maven网络；缺失或失败必须报告，不能按前3项推断APK成功。iOS编译需要另获授权的macOS/Xcode资源，当前未执行。调试包不是发布包或设备验收。

基础服务：scripts/dev.ps1 -Target api或admin；worker-status只打印未接入并退出2。默认端口8000与Vite默认端口仅本机使用，API端口占用会报错；Vite开发入口会显示实际选用端口，不关闭用户其他进程。API /health/live只证明进程存活，/health/ready预期503，/posts预期404。未配置dev/test/prod不默认为skeleton。

干净目录复现从Git跟踪及未忽略源文件清单复制，排除.git、.venv、node_modules、.dart_tool、build/dist、local.properties和缓存；重新锁校验安装并执行实际检查。相同依赖锁SHA、源码SHA、工具版本、输出结果分别绑定；不是第二台机器、无缓存下载、二进制完全一致或CI证据。

Windows Java若不读取现有HTTP(S)_PROXY，需要在任务专属GRADLE_USER_HOME/gradle.properties配置已有代理；不提交该本机配置或凭据，不关闭TLS验证、不改系统代理。WSL直连DNS/apt失败保留原日志，离线公开镜像及依赖按摘要/锁哈希校验，不修改Windows DNS或开放代理端口。

Git基础：本轮工作区core.autocrlf=false，历史换行按原字节保留，新工程按.gitattributes使用LF；不要对历史资料运行renormalize。新克隆时显式使用git -c core.autocrlf=false clone，并在该仓库设置git config --local core.autocrlf false。
