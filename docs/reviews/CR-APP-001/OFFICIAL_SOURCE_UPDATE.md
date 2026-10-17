# CR-APP-001 官方资料补充：Apple ICP 与条件性 Google Play 目标 API

本次实际联网核验：2026-10-16（Asia/Shanghai），来源均为官方。以下为转述和适用边界，机器记录见[本轮来源台账](evidence/reconcile/official_sources.json)。旧[15项来源/失败记录](evidence/official_sources.json)保持原字节；不冒称已重新核验全部旧来源或本项目已满足资质。

| 来源 | 本次核实内容 | 项目适用范围及仍缺证据 |
|---|---|---|
| OFF-R01：[Apple App information](https://developer.apple.com/help/app-store-connect/reference/app-information/app-information/)，Availability in China mainland | 页面说明，部分在中国大陆App Store提供的应用需要有效ICP备案号；App Information中的号码及元数据应与工信部已备案信息匹配，简体中文本地化（未设置则主要语言）须匹配，核验保存后在产品页展示。另有特定内容许可要求 | 若最终在中国大陆App Store提供本产品，须按主体、功能、类目核实适用字段、号码、元数据及证明；不能把网站备案、ICP许可证和APP备案混作同一满足状态。不推定本校园产品属于新闻/出版/宗教/游戏许可类别，也不推定这些许可均无需。APP-DEC-03仍待批、B01仍open |
| OFF-R02：[Google Play目标API要求](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en)，页面起始及App update requirements | 自2026-08-31，普通移动新应用及更新提交Google Play须target Android 16 / API 36或更高；既有应用对较新OS新用户的可发现性门槛为Android 15 / API 35。平台特例另列；延期须实际申请，不能自动视为获批 | **仅当选择Google Play渠道时**进入本产品提交门禁；本项目未发布，不借用既有应用门槛替代新应用要求。不选择Google Play，不把该条外推为所有国内Android商店统一规则；当前无包/target配置、账号或提交结果 |
| OFF-R03：[Android官方目标SDK说明](https://developer.android.com/google/play/requirements/target-sdk)，页面2026-10-01 UTC更新 | 官方技术页与上述API 36新应用/更新要求相互印证；明确targetSdkVersion与最低运行版本minSdkVersion不同，面向新API仍可按minSdk支持旧设备 | 不据API 36擅自把最低Android版本锁为16，不选择Flutter/Gradle/JDK版本；APP-DEC-05及M0-04后续按实际设备和兼容性单独确认 |

本产品目标Android/iOS手机，不将Wear OS、Android TV、Automotive或XR例外套用到普通手机应用。官方提到可请求延至2026-11-01；本轮未请求、未获准，不将延期当可用资格。组织内永久私有应用例外也不能由“校园/内测”自行推定。

Apple页面的“部分应用”表述与原OFF-01工信部备案义务需按实际主体、服务、发行范围共同核对；此处不作新的法律适用裁定或实施合同。Google Play目标API只是其一项政策门槛，账号资格、其他政策及真实测试仍未核实。提审前必须按当时官方规则重新核验。

本次没有选择发行地域/主体/渠道、申请备案、开通账号、生成包、修改SDK依赖、签名或提审。APP-DEC-01～06均待用户批准；核心匿名、SC-04范围和原P级不改变。
