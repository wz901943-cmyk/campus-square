# M0-11 云端 iOS 模拟器构建补证

当前结论：engineering_scope_accepted_ios_simulator_build_verified。此前“iOS原生构建未验证”为原本机交付时点；现在已有一次模拟器目标的原生编译成功和下载产物检查。工程范围通过不替代M0整体、真机或上线验收。

## 构建输入与实际结果

- [Codemagic构建1](https://codemagic.io/app/6ad4a9255c3d51067b662376/build/6ad4abdb7550aed8108fcf12)，Mac mini M2。来源为负责人提供的截图与本地ZIP，助手没有认证访问供应商API或读取账户余额。
- 结果截图提交前缀f76f30f与已核对的PR #26原HEAD f76f30f0ebe374545dbfde3ef8c22a3c219f3241匹配；没有产物签名溯源证明完整提交。此次仅文档补证，工程代码及锁保持，不把旧构建称为本次文档HEAD重新编译。
- 实际Flutter3.47.5、Dart3.13.4；Xcode26.6（17F113）、CocoaPods1.16.2。命令`flutter build ios --debug --simulator`，输出`Built build/ios/iphonesimulator/Runner.app`。Xcode35.3秒、iOS步骤49秒、总耗时170秒；这些是墙钟耗时，不当作已核定计费分钟。
- ZIP 42,299,437字节/54文件，全部CRC通过。SHA-256为ba997b71fe2541e44188384842cbabb85146feab5c951899f142e25d77ffbbdc。Mach-O均含x86_64和arm64的iOSSimulator切片；arm64在此不代表设备目标编译通过。

## 来源与可复核记录

[构建记录](evidence/cloud_ios_build_record.json)、[来源哈希](evidence/cloud_ios_source_register.json)、[产物检查](evidence/cloud_ios_artifact_inspection.json)、[54文件清单](evidence/cloud_ios_artifact_file_manifest.json)、[受托验收](evidence/cloud_ios_review_record.json)、[补证校验结果](evidence/cloud_ios_validation_results.json)。inspect_ios_artifact.py提供只读本地复核入口；validate_cloud_supplement.py检查范围、原件/代码/锁保护、元数据和验收限制。

原始4张截图和Runner.app.zip仅保存在本地m0-11-tools-20261018/ios-cloud-build-1，不进入GitHub。仓库包含按可见内容转录的结构化记录与哈希，不假称远端读者仅凭哈希便可取得/独立认证未上传的原件。ZIP为用户提供文件，未认证核供应商侧checksum或签名来源。原始日志文本未归档。

## 工具链及结论边界

云端framework/engine精确提交、SDK下载包SHA、macOS完整运行版本、云端锁前后相等性均未知。Runner的SDK为26.5，预编译Flutter.framework元数据为26.2；BuildMachineOSBuild为25F80，仅作产物观察。不凭候选供应商文档补造运行结果；CocoaPods工具存在不证明执行了pod install或取得新原生锁。

没有第二次干净云复现，也没有模拟器启动、设备目标构建、iPhone安装/功能、分发签名或TestFlight验证。二进制存在代码签名加载命令，未执行codesign核验；“未配置分发签名”不等于绝对没有临时/ad-hoc签名。最低OS15.0、默认设备族[1,2]及org.example为模板实测，不批准产品最低OS/iPad支持。

此次用户授权是当前M0-11补证同步与复验，继续Draft、不合并、不改Ready，不进入M0-12～15/M1，不再触发云构建，不新增付费/Apple/签名/生产操作。独立人工review仍not_reviewed。241业务用例not_run、20外部缺口/3合同缺口/14风险与原APP门禁保留。
