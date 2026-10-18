# 最低成本实施建议与回退

状态proposed / not_run。除构建资源方向外，执行步骤、供应商接入、账号及费用均未批准。本轮不创建Flutter工程、workflow或云任务。优先现有Windows、iPhone/iPad，无当前购Mac计划。

## 未来首次无签名构建

1. 等负责人另行启动M0-11并完成真实Flutter骨架和锁定后，以审查过的commit SHA为输入。记录Flutter/framework/engine/Dart、pubspec.lock、插件原生锁、Xcode/macOS及CocoaPods/SwiftPM实配。M0-04的Flutter3.47.5只是旧候选，不由本评估升级或改锁。
2. 独立获准云接入任务先核免费资格/余额、目标仓库内容处理、项目路径与权限。只选本库，不开放全部仓库，不读取生产配置。Actions先核owner套餐、macOS扣减规则、分钟/存储余量和阻断超额能力；未知先不触发。
3. 首次只手动、单job、无签名：保存sw_vers、xcodebuild -version、flutter --version及doctor结果，锁有效后安装依赖并编译模拟器。候选命令 flutter build ios --simulator --debug；如需设备架构编译，可另验 flutter build ios --release --no-codesign。须按届时锁定SDK帮助复核命令，本轮均未执行。
4. 成功仅证明相应编译目标。模拟器.app或无签名设备.app不能装到iPhone，不能登记为可安装IPA、真机或签名通过。保存构建URL、退出码、输入SHA、实际镜像与制品SHA。失败保存首个错误，不无限重跑或提高付费规格绕过。
5. 首次可复现后，再提议手动按需验证原生依赖/平台改动和阶段候选版本；日常编辑、分析及适用测试优先Windows。单并发、取消旧任务、明确超时/路径过滤和短期受控制品是待审配置，当前未部署，不把建议超时当预算批准。

## iPhone安装和测试

[Apple账户说明](https://developer.apple.com/help/account/basics/about-your-developer-account)允许免费Personal Team通过Xcode测试个人设备，但profile有7天等限制，并需可用Xcode与设备连接流程。Windows+无人值守云runner不直接具备这条USB调试链，不能承诺当前条件下免费云签名安装已可行。

未来确需稳定iPhone安装、原生能力或TestFlight前，再由负责人明确主体/地域、会员/费用与签名授权，按[Apple入会](https://developer.apple.com/programs/enroll/)核验。公开会员99美元/年，地区币种/税费另核，本轮不注册/付款/登录Apple。

- 稳定测试首选候选：获准会员/签名后云端生成匹配bundle/team/profile的分发签名IPA并上传ASC，再在现有iPhone的TestFlight安装。上传、Apple处理、测试组与安装成功分别留证；外部测试按届时beta审核条件，App Store正式审核/发布另批。路线建议不选定APP-DEC-03最终渠道。
- 备选：获准development/ad-hoc签名，设备UDID需在profile内，安装工具/OTA可用性及权限另测。个人免费Codemagic不假定拥有团队自动登记能力。本轮不采集UDID。
- 真机记录型号/OS、提交/构建SHA与签名类型，测启动、权限拒绝/撤销、照片相机、前后台/杀进程/弱网、字体布局及匿名授权。性能后续用真机Profile保存原始trace；Release另验安装/启动/崩溃。TestFlight功能测试不替代Profile性能测量；尚无实测结果。

## iPad边界

现有iPad只做适用兼容性验证，iPhone兼容运行与未来获准平板目标分别记录；屏幕/方向/安全区、字体键盘、照片、前后台和弱网按实际模式测试。先核签名包设备族与OS适用性，不保证任意iPad能安装。Flutter模板默认含iPad也不自动批准平板布局、横屏/分屏或完整矩阵；V1.0正式支持/型号/最低iPadOS仍待决，本轮不改设备族。

## 免费耗尽、付费触发与回退

不启Codemagic billing/团队、不绑卡、不启Actions超额或larger。未来已有卡的账户先确认可审查的硬预算/超额阻断；余额或控制能力未知不启动。额度耗尽暂停新构建，等周期重置，或另批后改用另一候选的真实免费余量；不跨账户绕额度，不改库公开。

后续实测总计费分钟、冷暖缓存、失败重跑、制品字节和保留时间后再估算：可计费超额用量×对应单价＋适用存储/其他费用；年度会员另计，税费/汇率未知，月/年上限null。500分钟不是已验证可用余额，也不保证可构建多少次。

云不可用或镜像移除时保存最后成功工具链/锁/日志，暂停iOS通过声明；Windows只继续已获准工作。另一候选须验证同一输入提交，产物不同需说明工具链差异，不承诺跨供应商二进制相同。两边都不可用再申请合法远程/借用Mac评估；购机仅必要时重新提出。

仅免费额度不足、必要镜像/安全控制收费、确需交互Mac/额外设备或准备会员/TestFlight时，才另提供应商、用途/处理范围、金额币种、期限、上限、超额行为和撤销方案供负责人批准。报价不授权付款。

## 后续证据

源码/锁/镜像、无签名编译、签名校验、IPA完整性、ASC处理、TestFlight组、iPhone安装功能、iPad兼容、Profile原始trace、计费用量与脱敏日志分别记录。未执行保持not_run；工程、云CI、会员签名、设备验收、正式发布各自需要授权。
