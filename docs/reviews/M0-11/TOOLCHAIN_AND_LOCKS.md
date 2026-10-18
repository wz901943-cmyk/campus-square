# 云端工具链观察补充

Codemagic本次实际Flutter3.47.5/Dart3.13.4与本机锁定版本一致；云端framework/engine精确提交和SDK包SHA未提供，不凭版本号填入本机revision。机器日志为Xcode26.6（17F113）、CocoaPods1.16.2，Java17.0.19及Codemagic CLI0.70.0。UI选项为latest，后续应显式固定镜像，但本次不修改云设置或重建。

产物Runner/App使用iOSSimulator SDK26.5；预编译Flutter.framework的SDK元数据为26.2，分别保存，不将SDK号等同Xcode号。BuildMachineOSBuild=25F80，缺sw_vers原始输出，macOS完整版本保持未知。没有取得云端构建后的原生锁或证明云端Pub锁前后未变；不造Podfile.lock/Package.resolved。现有源码和6个锁均未修改。[详细记录](evidence/cloud_ios_build_record.json)。

<!-- M0_11_CLOUD_SUPPLEMENT_CURRENT_END -->

以下为补证前历史正文，保留原始字节；“iOS未编译”等描述仅对应当时状态。

---

# 工具链与锁

实际版本及输入哈希见[evidence/toolchain_and_inputs.json](evidence/toolchain_and_inputs.json)。沿用M0-04精确Python3.13.16/uv0.13.1、Node24.22.0/npm11.19.1及已验证后端/Vue组合；用真实解析器生成uv.lock、根/管理端package-lock和pubspec.lock，不复制探针锁冒充应用锁。

Flutter采用官方3.47.5标签提交6a19cca56475dbfba1478ee68d7bd0c2ef891da1，实际Dart3.13.4、engine af7e796e161ae0bb1ff0758c71a7105418bd9ded。官方SDK索引/安装包404后改用官方Git标签克隆并由SDK自身取得配对组件；没有伪造SDK下载SHA。精确标签处于detached/[user-branch]，doctor的channel告警保持，不切换或自动升级。

Android模板原生工具实际为Gradle9.3.1、AGP9.1.0、Kotlin2.4.0、SDK36、build-tools36.0.0及NDK28.2.13676358。Gradle wrapper分发SHA按官方响应校验并写入属性；allprojects启用依赖锁，由真实:app:dependencies --write-locks生成app/gradle.lockfile，报告无FAILED项。此锁覆盖已解析的配置，不代表release、仪器测试或全部平台已经构建。Gradle/Flutter自身构建插件按SDK提交和精确插件版本约束，不宣称应用锁覆盖全部SDK内部构建图。

现有JDK22用于本机实际构建，源码/字节码17；未另安装或升级JDK，不把当前组合称为长期支持承诺。iOS原生依赖及Xcode组合未验证，不生成假Podfile.lock或Package.resolved。模板最低OS、包名org.example和默认图标均为工程占位，APP-DEC-05及正式签名/渠道不由模板批准。Flutter模板许可随源文件保留于apps/mobile/FLUTTER_TEMPLATE_LICENSE。

Linux独立引擎29.9.1使用官方静态包，观察SHA已记录但无独立签名/厂商checksum验证声明。Python3.13.16和Redis8.2.10公开镜像逐层及config/manifest摘要校验后离线导入，并校验Linux平台。依赖从同一uv.lock导出，对Linux目标按hash及only-binary解析；没有运行Windows本机扩展冒充Linux。Redis仅临时合成探针，生产部署许可/最终资源决定仍待后续审查。原M0-04证据不改写。
