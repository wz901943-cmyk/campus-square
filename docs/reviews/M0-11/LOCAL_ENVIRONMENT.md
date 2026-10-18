# 本机隔离目标与实际限制

负责人已明确选择本机隔离搭建。工具/缓存/离线材料放D:/suyin/m0-11-tools-20261018，两个独立WSL2发行版CampusSquare-M011-Dev/Test的虚拟磁盘分别放D:/suyin/m0-11-runtime/linux-dev与linux-test。Ubuntu24.04.5镜像经官方SHA256核对。没有改Windows组件、DNS、系统代理或重启。

两发行版共享WSL内核及网络命名空间，不能称为两个完全隔离的VM。实际分别建立Docker独立引擎、Unix socket、镜像/容器/卷数据库和虚拟磁盘；引擎ID分别3099a231-7be5-471e-a8ed-952a6e94425c与eeda81d1-357e-488b-8913-af27047c0261，数据根设备号2096/2080不同。无Docker TCP入口、无宿主端口发布；宿主特权管理者仍可读取底层，不宣称抵御恶意宿主。

运行探针使用各自internal bridge，IPv4转发保持0，未启NAT/转发/iptables管理。内网服务以固定内部IP及每容器hosts映射解析；内置DNS失败保留，不称DNS链已就绪。双向实测本目标Redis可达、对方不可达；两引擎看不到对方容器，同名canary卷读各自值。此证据限当前配置；后续任何端口发布、转发、代理、路由或网络变更须重新验证。

Redis和Celery使用各目标独立临时凭据，仅RAM合成数据。容器非privileged、drop全部capabilities、只读根及源文件、no-new-privileges、CPU/内存/PID限制；实际Linux prefork、非eager echo收发通过。应用worker包仍无业务任务/默认broker，退出2；探针不能当队列持久可靠性、beat、重投、业务清理或DB集成通过。

WSL自动回退VirtioProxy、localhost代理不能镜像、apt DNS/连接超时及Docker cgroup/blkio/fsverity/转发告警保留；采用离线校验镜像及hash锁定依赖完成本轮检查。没有更改系统网络来掩盖问题，不声称WSL常规外网/完整资源隔离已认证。

探针完成后临时容器、canary卷、internal网络和Linux临时凭据已清理，两个任务引擎已停止；发行版、镜像和工具保留供后续受控启动。M0-09的20缺口不整批关闭；仅本轮dev/test局部前置有实际证据，正式三环境、真实服务/身份/存储/密钥、生产隔离仍未建立。后续Linux恢复步骤及精确命令见evidence探针脚本与执行日志；这些是本机专用证据，不是自动生产部署入口。
