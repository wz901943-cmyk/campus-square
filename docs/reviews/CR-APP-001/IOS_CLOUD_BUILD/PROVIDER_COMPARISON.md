# 云端 iOS 构建候选比较

资料核验日2026-10-18（Asia/Shanghai）。能力来自公开官方文档；本库账号、权限、余额及真实构建未验证。报价为当日公开美元标价，地区税费另核，非预算批准或免费资格保证。[逐项来源](evidence/official_sources.json)。

| 维度 | Codemagic：优先无签名试验候选 | GitHub Actions标准macOS：并列备选 |
|---|---|---|
| Flutter iOS | Flutter工作流/YAML支持Monorepo路径和iOS macOS编译。[CM04](https://docs.codemagic.io/flutter-configuration/flutter-projects/) | 提供macOS/Xcode环境，按审查过的脚本安装锁定Flutter SDK并运行命令；Flutter兼容待实测。[GH03](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) |
| 私有GitHub | 库归属账户安装Codemagic GitHub App，可只选本库；供应商处理源码须另批。[CM03](https://docs.codemagic.io/getting-started/adding-apps/) | 本私有库Actions；workflow/运行另批，第三方Action先审查、固定完整提交SHA。本轮未配置 |
| 免费条件 | 个人单用户每月500个macOS M2分钟、1并发；团队/M4不混算。[CM01](https://codemagic.io/pricing/) | owner套餐共享额度；Free表列每月2000分钟及500MB制品，不能直接承诺剩余2000个macOS墙钟分钟；套餐/扣减/余额待核。[GH01](https://docs.github.com/en/billing/concepts/product-billing/github-actions) |
| 超额/付费 | M2超额0.095美元/分钟，M4为0.114美元/分钟；billing启用后按用量收费，团队属付费。[CM02](https://docs.codemagic.io/billing/billing/)、[CM12](https://docs.codemagic.io/getting-started/teams/) | 标准macOS当前0.062美元/分钟，作业向上整分钟计；larger不能用免费分钟。无付款方式超额阻断，已有付款方式可能继续计费。[GH02](https://docs.github.com/en/billing/reference/actions-runner-pricing) |
| macOS/Xcode | 默认资料列Xcode26.6(17F113)/macOS26.5.1，另有27.1/macOS27.0.1；只是候选。[CM05](https://docs.codemagic.io/specs-macos/xcode-26-6/)、[CM06](https://docs.codemagic.io/specs-macos/xcode-27-1/) | macos-26/15等标准标签可用，macos-26 arm64清单列默认26.6(17F113)及其他26.x；须保存实际image版本及xcodebuild输出。[GH04](https://github.com/actions/runner-images/blob/main/images/macos/macos-26-arm64-Readme.md) |
| 签名/密钥 | 证书/profile与Developer Portal/ASC集成；团队托管身份和个人免费功能分开，个人签名/CLI路径待核。[CM07](https://docs.codemagic.io/yaml-code-signing/signing-ios/) | 官方示例从Secrets取材料导入临时keychain，托管runner结束销毁；未审PR和不可信Action不得接触签名权限。[GH05](https://docs.github.com/en/actions/how-tos/deploy/deploy-to-third-party-platforms/sign-xcode-applications) |
| IPA/TestFlight | 支持签名IPA与ASC上传/TestFlight，需会员、分发证书和API角色。[CM08](https://docs.codemagic.io/yaml-publishing/app-store-connect/) | 通过Flutter/Xcode和受审上传工具完成，同样需签名；无免签名安装能力，上传/发布默认关闭。[FL01](https://docs.flutter.dev/deployment/ios) |
| 排错/留存 | 日志、短时SSH/VNC；个人记录/日志/制品30天，PAYG团队60天；不启公开分享。[CM09](https://docs.codemagic.io/billing/pricing/)、[CM10](https://docs.codemagic.io/troubleshooting/accessing-builder-machine-via-ssh/) | 步骤日志可查看搜索下载，Set up job列镜像；默认90天，私有库策略可设1至400天，本库实际值未知。[GH06](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs)、[GH07](https://docs.github.com/en/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization) |
| iPhone/iPad | 非TestFlight设备须登记并纳入profile；自动登记属团队，个人按Apple条件手动。[CM11](https://docs.codemagic.io/yaml-testing/ios-provisioning/) | 有效签名/安装渠道决定可用性；远程runner不能直接USB连接本地设备，云模拟器不证明现有iPhone通过 |
| 成本风险 | 误开billing/团队、M4、全量push构建、反复失败、调试占时和制品到期 | owner共享用量、失败重跑、并发矩阵、larger及制品存储，删除不冲销既有费用 |

建议排序为工程判断：先核Codemagic个人免费资格与最小仓库授权，再试一次无签名编译；若不愿接入额外GitHub App、免费条件不满足或镜像不兼容，评估GitHub Actions标准macOS。供应商最终批准、账户余额及付费上限仍空；本轮无App安装、workflow或外部源码处理。

不同耗时/计费/缓存尚未实测，单价不足以判断总成本。旧资料的macOS分钟倍率不作为本次预算常量；启用前核当期owner账单口径。免费额度耗尽先暂停，不能自动升级或绑卡。

## 其他方式与Apple约束

[Xcode Cloud](https://developer.apple.com/xcode-cloud/)为后续备选：会员含每月25计算小时，首次需要Xcode配置；Flutter依赖脚本、私有库访问、保留策略和项目组合仍待验证。本轮未核验会员状态、无Mac接入，不作为零投入首选，不为这25小时提前付费入会。必要时可另评估合法租用/借用Apple硬件的交互式Mac，先核授权、隔离、Xcode许可和费用；服务商及报价待定。

[Flutter部署](https://docs.flutter.dev/deployment/ios)要求macOS/Xcode；云端只改变编译位置。[Apple系统表](https://developer.apple.com/xcode/system-requirements)中的SDK、deployment target与设备调试支持分别核验，不将工具链下限变为最低OS。[上传要求](https://developer.apple.com/news/upcoming-requirements/?id=04282026a)自2026-04-28起至少Xcode26及相关26 SDK；未来正式上传前重查，本轮不锁版本、不上传。
