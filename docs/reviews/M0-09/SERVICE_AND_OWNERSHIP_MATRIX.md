# 2026-10-18｜APP-DEC-05 仅构建资源方向确认

SVC-18优先云端macOS/Xcode；Apple主体/账号/证书/签名/分发及供应商仍unconfigured_not_accessed，真实测试not_run，服务未变可用。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。** [当前登记](../CR-APP-001/IOS_CLOUD_BUILD/README.md)。本轮仅Draft文档PR待人工验收，不合并、不启动开发/云构建/签名或采购。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# M0-09｜服务、目标与所有权矩阵

依据：[机器清单](evidence/service_register.json)、[已核验GitHub观察与授权](evidence/github_authorization.json)。`unconfigured_not_accessed`表示未提供实际账户/资源证据且本轮没有访问，不表示服务故障或不存在。GitHub仅能确认接口报告的仓库归属字段、可见性与能力；不能扩大为法律/账单所有权、其他账户或生产权限。admin/push能力与本轮授权分开。

| ID/服务 | 须具备时点 | 用途/数据域 | 真实观察/模拟 | 拟责任角色/缺口 |
|---|---|---|---|---|
| SVC-01 GitHub私有仓库 | M0-09文档PR | 版本与PR审查证据； | connected_repository_metadata_verified；真实服务测试not_run；模拟未运行 | 仓库维护者；G09-18 |
| SVC-02 开发与测试Linux隔离运行目标 | M0-11/M0-14 | 独立VM或引擎与合成数据； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 平台工程；G09-01 |
| SVC-03 正式云计算与隔离网络 | M5正式预演前 | HTTPS入口、API与worker运行；DC-01,DC-02,DC-03,DC-04,DC-05,DC-06,DC-07,DC-08,DC-09,DC-10,DC-11,DC-12,DC-13,DC-14,DC-15,DC-16,DC-17,DC-18,DC-19,DC-20,DC-21,DC-22,DC-23,DC-24,DC-25 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 平台工程；G09-02,G09-19 |
| SVC-04 PostgreSQL | M0-14隔离迁移前 | 关系数据与最小角色；DC-01,DC-02,DC-03,DC-04,DC-05,DC-06,DC-07,DC-08,DC-09,DC-10,DC-11,DC-12,DC-13,DC-14,DC-15,DC-16,DC-17,DC-19,DC-21,DC-22,DC-23,DC-24,DC-25 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 数据库工程；G09-03 |
| SVC-05 Redis缓存与Celery broker | M0-11真实队列前 | 环境内缓存与队列事实引用；DC-05,DC-06,DC-16,DC-18,DC-22 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 平台工程；G09-04 |
| SVC-06 对象存储与分区访问 | M1真实私有上传前 | 隔离原件与按用途派生件；DC-02,DC-06,DC-08,DC-23,DC-24 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 文件工程；G09-05 |
| SVC-07 真实格式、恶意文件扫描与元数据清理 | M1真实上传前 | 隔离文件安全管线；DC-02,DC-23 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 安全与文件工程；G09-06 |
| SVC-08 内容审核与受派人工复核 | M2真实公开发布前 | 版本绑定审核；DC-05,DC-06,DC-13 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 内容安全；G09-07 |
| SVC-09 Secrets Manager与轮换 | M1真实凭据及正式运行前 | 环境/服务最小权限秘密引用； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 安全平台；G09-08 |
| SVC-10 KMS/加密密钥与签名用途 | M1真实敏感文件前 | 密文与用途分离密钥；DC-02,DC-08,DC-09 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 安全平台；G09-08 |
| SVC-11 域名与DNS | 公开网络接入前 | 独立环境名称与归属； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 域名维护；G09-09 |
| SVC-12 HTTPS证书与续期 | 公开网络接入前 | 可信HTTPS入口； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 平台工程；G09-09 |
| SVC-13 指标、日志与故障/费用告警 | M1敏感操作审计/M5完整监控 | 最小无正文观测；DC-16,DC-17,DC-18 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 运维与安全；G09-10 |
| SVC-14 隔离异地备份与恢复目标 | M0-14合成迁移/M5正式恢复前 | 有限快照与防复活账本；DC-21,DC-22 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 数据库与隐私工程；G09-11 |
| SVC-15 微信移动应用等主账号提供方 | M1真实登录前 | 主账号与资格分层；DC-01,DC-03 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 身份集成；G09-12 |
| SVC-16 设备推送与无GMS兜底 | M3真实外部推送前 | 泛化提醒与撤回解绑；DC-19 | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 消息工程；G09-15 |
| SVC-17 Android分发与签名 | 实际分发前 | 渠道、签名与审核； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 发布维护；G09-14,G09-16 |
| SVC-18 iOS主体、分发与macOS构建 | iOS真实构建/分发前 | Apple账户、证书与设备； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 发布维护；G09-14,G09-16,G09-17 |
| SVC-19 构建制品/容器镜像源 | M0-11依赖锁与拉取前 | 可核验来源与digest； | unconfigured_not_accessed；真实服务测试not_run；模拟未运行 | 供应链维护；G09-03,G09-04,G09-18 |

除SVC-01的已授权仓库标识外，供应商、账户ID、地域、资源ID、所有权证据均未知；人员全部null。明细中的data_classes是拟处理范围，不是已经采集数据。PostgreSQL数据域与M0-08模型对应；Redis只考虑最小安全投影/事件引用，不携带证明、私信正文或匿名真实映射，TTL不得扩展M0-07期限。

## SVC-01 GitHub私有仓库

只核验已授权目标的仓库/分支/PR；不访问秘密、账单或其他账户。

## SVC-02 开发与测试Linux隔离运行目标

Windows资料工作区已存在；未建立Linux运行环境，不把M0-04便携探针当已配置三环境。

## SVC-03 正式云计算与隔离网络

主体、地域、账户、资源与预算均待明确；本轮不登录云控制台或采购。

## SVC-04 PostgreSQL

沿用M0-04的17.11选择和M0-08模型；无镜像digest、Linux目标、真实角色或业务迁移证据。

## SVC-05 Redis缓存与Celery broker

服务端8.2.10仍候选；许可、目标架构镜像digest、Linux投递/重投/持久性未核验。仅最小安全投影/事件引用，队列不得夹带证明/私信正文/匿名真实映射；TTL不得扩大M0-07期限。缓存/broker不复用实例或凭据，不能用Redis DB编号充当三环境隔离。

## SVC-06 对象存储与分区访问

先有私有files再做认证；proof绝不进入公开CDN或常规备份，公开派生件也须当前可见性与删除回执。

## SVC-07 真实格式、恶意文件扫描与元数据清理

供应商/本地方式未选；故障隔离拒绝，不把可读文件或模拟clean当真扫描。外发原件须另核用途与处理方。

## SVC-08 内容审核与受派人工复核

供应商与数据流待选，默认无外发；私信全量正文不自动接入遥测或外审。

## SVC-09 Secrets Manager与轮换

正式必须专业密钥管理；开发测试也独立秘密，运行时不拿迁移/备份恢复/根权限。

## SVC-10 KMS/加密密钥与签名用途

实际key标识、可解密主体、轮换重加密与应急恢复未配置；不填造真实密钥。

## SVC-11 域名与DNS

学校名称未配置；独立非官方运营，不注册域名或更改DNS。

## SVC-12 HTTPS证书与续期

域名验证与证书均未发生；未来测试不关闭TLS校验，DB/Redis不发布公网端口。

## SVC-13 指标、日志与故障/费用告警

不得记录私信/证明/匿名映射/密钥；收件人及渠道未指定，未发送消息。RT-06/07沿用批准政策并保留专业核验。

## SVC-14 隔离异地备份与恢复目标

常规备份原始生成起30天，证明/隔离区/导出排除；恢复前重放可信已提交删除水位；RPO/RTO仍待批准与实测。

## SVC-15 微信移动应用等主账号提供方

APP-DEC-01未批；APP-DEC-07仅确认Flutter Android/iOS，旧小程序appid及认证状态不可迁移套用。

## SVC-16 设备推送与无GMS兜底

APP-DEC-04未批；不选择SDK/供应商，不以推送送达替代站内存储和补拉。

## SVC-17 Android分发与签名

APP-DEC-03/05未批；未建立签名账户、最低OS/真机预算或渠道承诺。

## SVC-18 iOS主体、分发与macOS构建

不访问Apple账户，不申请证书或采购Mac；匿名/删除/登录平台风险保持。

## SVC-19 构建制品/容器镜像源

供应商、架构及实际digest待核；不填假sha256，不拉latest冒充锁定，未新增版本或镜像。

接入前逐项核验：具体主体及目标归属、实际操作范围、最小权限、处理目的/地域/第三方数据流、费用及撤销办法，然后在授权目标上验证。没有这些前置时保留缺口，不访问未知账户，不索取聊天明文密钥。
