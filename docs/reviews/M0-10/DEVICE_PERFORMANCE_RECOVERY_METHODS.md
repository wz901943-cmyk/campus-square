# 2026-10-18｜APP-DEC-05 仅构建资源方向确认

现有iPhone优先未来真机功能，iPad适用兼容；云端macOS/Xcode方向已确认。最低OS/正式矩阵/阈值/预算待批，241用例not_run；原device_plan及证据原字节保留。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。** [当前登记](../CR-APP-001/IOS_CLOUD_BUILD/LOW_COST_PLAN.md)。本轮仅Draft文档PR待人工验收，不合并、不启动开发/云构建/签名或采购。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# M0-10｜设备、性能、容量与恢复测法

沿用M0-04/CR候选，不批准新阈值。500ms只读API、1s持久确认、60Hz约16.67ms帧预算均为历史候选/参考；批准值、批准人/证据、测量结果仍空。并发/QPS、设备型号/最低OS、内存/启动、RPO/RTO都未批准。50–100试用人数不是并发数，原300条/0–9图/3×60秒也是待确认测试输入，不是实际规模。

| 指标 | 定义 | 分母/样本 | 候选与批准状态 |
|---|---|---|---|
| MET-READ 只读API延迟 | completed response receive - client send; server receive/finish measured separately | all completed attempts including error responses; timeout attempts separately censored and included in timeout/error rate | 500 ms；批准null，not_run |
| MET-ACK 消息持久确认 | client stored ACK receive - client send; DB committed timestamp separately | all submitted logical message operations; retries/transport attempts separately; timeouts not zero | 1000 ms；批准null，not_run |
| MET-FRAME Flutter帧耗时 | UI and raster durations separately; budget depends on actual refresh rate | all sampled frames in predeclared interval; warmup excluded only by predeclared rule, cold start separately | 16.67 ms at 60Hz reference only；批准null，not_run |
| MET-ERROR 错误/超时率 | failed or timeout attempts / total attempted requests; separate logical-operation failure | all attempted requests; retry count and duplicate operations separately | None ratio；批准null，not_run |
| MET-LOAD 并发/QPS/数据规模 | record concurrent clients/connections/rows/image bytes/queue state/host/network/warmup/repeats | declared workload and attempted operations; pilot headcount is not concurrency | None workload vector；批准null，not_run |
| MET-MEMORY 内存/安装/启动 | peak memory, package bytes, cold/warm start per actual device/config/build | all declared runs per device, crashes and low-memory exits retained | None bytes and ms separately；批准null，not_run |
| MET-RPO 可恢复数据点差 | incident/reference timestamp minus latest verified recoverable committed data point; missing transaction count separately | declared fault and independent expected committed transaction ledger; deletion compliance is a separate invariant | None seconds + lost committed records；批准null，not_run |
| MET-RTO 恢复不可用时长 | incident/unavailable start to authorized compatible usable recovery after deletion replay and current authorization checks | one predeclared incident window; all failed recovery attempts and approval delays separately recorded | None seconds；批准null，not_run |

分位数采用预声明nearest-rank：排序后索引ceil(p×N)-1，报告p50/p95/p99和N；完成样本包括错误响应，超时作为右删失单列并进入全请求错误/超时分母，不能删失败或填0。请求尝试、逻辑操作与重试分别计数；服务端耗时、客户端端到端、DB提交、stored ACK、推送接受/实际取到分开，不把不受控推送送达写成服务端延迟承诺。

按[Flutter官方性能方法](https://docs.flutter.dev/perf/ui-performance)在实际Android/iOS真机Profile分别保存UI/raster原始trace；Release另测启动/权限/签名/崩溃。刷新率按设备记录，不把两条流水线简单相加，也不事后删慢帧；Debug/模拟器只是功能补充。低RAM/慢存储、主流与无GMS限制、最低批准iPhone档、深浅主题/字体/读屏/减少动效、前后台/弱网/进程重建分开取证。具体机型、OS和macOS/Xcode资源仍待APP-DEC-05/G09-16，无采购。

恢复用合成快照和独立可信已提交删除/撤回/冻结账本，在独立目标按原始备份年龄、合法恢复点和切流前竞态测试；缺水位/账本不可达/未知或超期副本不切流。RPO记录参考故障点到可恢复已提交数据点的时间差及丢失记录；RTO从预声明不可用起点到通过隐私/兼容/当前授权检查并获准恢复使用。失败恢复与批准等待单列，不以应用启动当服务恢复。目标未批准时只能记录实测，不称达标；防复活/越权拒绝等正确性条件始终独立。
