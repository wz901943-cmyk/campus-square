# 2026-10-18｜APP-DEC-05 仅构建资源方向确认

build_distribution方向为云端macOS；公开候选报价/免费条件见链接。实际账户/余额/用量/税费/上限未知，原费用模型不回填，无采购，G09-19仍open。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。** [当前登记](../CR-APP-001/IOS_CLOUD_BUILD/PROVIDER_COMPARISON.md)。本轮仅Draft文档PR待人工验收，不合并、不启动开发/云构建/签名或采购。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# M0-09｜费用和资源准备

D061允许按需要评估合理费用，不是固定预算、无限消费、账户访问或采购授权。当前供应商、地域、用量、价格、币种、月度上限与告警阈值未知；本轮不报虚构费用、不假定免费、不购买资源。50–100自愿试运行用户为D096规划，不能直接当活跃、并发、流量或容量实测。

| 类别 | 匹配单位 | 估算项 | 当前 |
|---|---|---|---|
| compute | instance-hours | 实例数×小时×单价 | 数量/单价/小计均null，无报价 |
| database | instance-hours + GB-month + I/O | 基础实例+存储+IO+备份 | 数量/单价/小计均null，无报价 |
| redis | instance-hours + GB-month | 缓存/broker独立实例及持久性 | 数量/单价/小计均null，无报价 |
| object | GB-month + requests + egress-GB | 存储+请求+下载流量+复制 | 数量/单价/小计均null，无报价 |
| scan_review | files or calls | 必要文件/文本审核次数×单价 | 数量/单价/小计均null，无报价 |
| secrets_kms | keys + operations | 密钥/秘密数+操作调用 | 数量/单价/小计均null，无报价 |
| domain_tls | domain-year + certificate plan | 域名注册续费+选定证书方案 | 数量/单价/小计均null，无报价 |
| observability | events + GB + notifications | 脱敏事件/指标与告警 | 数量/单价/小计均null，无报价 |
| backup | GB-month + transfer-GB + restore | 副本+异地传输+恢复演练 | 数量/单价/小计均null，无报价 |
| build_distribution | runner-minutes + devices + membership | Linux/Mac构建、设备与平台主体费用 | 数量/单价/小计均null，无报价 |

按实际目标收集可核验报价、有效期、币种/税费、计费单位、基础费、存储/请求/出入流量、备份复制恢复、日志、构建与平台主体费用；用量区间分别给低/高情形，单位匹配后相加。未知输入保持unknown而不是0，不把免费额度当永久无成本。明确资源清单、预算上限、告警接收人与批准后，才能执行对应采购或非生产调整；云账户计费权限也须明确目标才访问。

成本告警只产生核查与建议；没有预授权的规则、对象和阈值，不自动缩容、删资源或停服。正式资源缩减/删除、付费升级、构建资源/Mac/设备、域名和主体注册均另批。复杂AI成本优化及自动化运营仍属后续P2，本轮不设置定时任务或开通计费服务。

容量/性能阈值、RPO/RTO、最低OS、设备矩阵与构建预算继续待M0-10/11及M5实际方案/批准/验证，不能把M0-04候选或框架支持下限变成产品承诺。Redis许可与镜像digest、PostgreSQL目标架构digest尚未核验，不因资源计划而静默升级或选替代服务。
