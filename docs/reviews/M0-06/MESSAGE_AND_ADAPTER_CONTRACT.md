# M0-06｜消息、WebSocket与外部适配器

## 协议与权限

业务帧protocol_version=1，传输参考[RFC6455](https://www.rfc-editor.org/rfc/rfc6455.html)；stored确认、会话内顺序及去重是项目业务合同，RFC本身不保证本项目消息持久化。`/api/v1/ws`只登记设计入口，生产host、原生/浏览器凭据绑定与握手方式仍依APP-DEC-01/M0-09；不使用URL查询参数携带原始token，也不据此新增公开登录/凭据发行端点。

| 帧/schema | 方向及语义 |
|---|---|
| message.send / WsSend | 客户端提交conversation_ref和MessageInput，发送者从当前身份/成员关系确定；与HTTP共用client_operation_ref |
| message.stored / WsStored | 服务端仅在持久化成功后返回同一message_ref/sequence；receipt恒为stored，不是送达或已读 |
| message.event / WsMessage | 当前获准订阅者接收最小MessageView；可能重复或乱序，按同会话message_ref/sequence去重补拉 |
| conversation.subscribe / WsSubscribe | 每次核对当前成员/请求/联系/账号权限；after_sequence仅该conversation有效 |
| sync.required / WsSyncRequired | 提示从获准序号重新同步，不声明缺口内容或全局顺序 |
| session.revoked / WsRevoked | 会话撤销时停止受保护订阅/收发；通知帧本身不泄漏处罚内因 |
| error / WsError | 仅Error白名单，无正文、证明、原始凭据或真实匿名映射 |

文本和图片均须持久化、幂等、离线同步；图片先通过授权用途/真实格式/隔离扫描/EXIF/审核，不能因发送重试转成公开链接。ACK丢失时用同一operation_ref重试，同一个真实发送者/会话/载荷不能因HTTP与WS两通道变成两条。

只有transport收到帧不算业务成功；事务失败、依赖超时或未知结果时不能提前stored。事件可至少一次投递，客户端按事实去重，不宣称网络exactly-once；数据库唯一与幂等保证同一操作不会产生两个已确认业务事实。读回ACK缓存前也重新鉴权，不用历史成功绕过冻结/注销或私密权限撤销。

## 补拉与撤权

会话内sequence由服务端产生，after_sequence是严格之后的获准事实；游标绑定conversation/过滤与授权范围。当前权限/可见性可导致被过滤项，不能从序号缺口得出“必有一条可读消息”。收到更大序号或断线后通过API-028补拉并按message_ref/sequence去重，不能用另一会话的序号/游标跨读。

请求pending不开放普通聊天/图片或完整历史；本批创建请求不携带首条正文，预览/次数仍门禁。拉黑后拒绝新发送，解除、旧历史可读性和安全恢复入口未定时不自动开放；不从active=false推断全部旧消息恢复可读。账号冻结/注销、任务/会话撤销后，旧WS/刷新/文件授权不能继续生效；具体传播机制/延迟和设备行为必须在后续真实实现中验证。

## 外部适配器分界

| 适配器 | 本轮可定义 | 仍未具备/本轮未做 |
|---|---|---|
| 登录/会话发行 | current session与provider subject内部隔离要求 | APP-DEC-01未批，未选提供方/SDK/JWT、未登录真实账号 |
| 安全检测/审核 | 内部ModerationEvent版本/指纹/来源认证/去重要求 | 未签公网回调路由、供应商凭据、复核人员或审核成功承诺 |
| 对象存储/文件 | 授权用途、quarantined元数据、私密访问继承 | 未选真实传输签名URL策略、bucket/密钥、扫描/清理/期限，无实际上传下载 |
| 推送 | 站内事实与外部投递状态分开；匿名最小字段 | APP-DEC-04未批，未送真实推送，不以服务商ACK代替站内/对方已读 |
| 分享/深链/物料 | 资源可见性与匿名白名单要求 | APP-DEC-02未批，不冻结QR/码/海报替代路由；三物料P1和原阶段保留 |
| 队列/调度 | 事件与事实一致、去重/有限重试、失败可追踪 | 未运行Redis/Celery/Linux队列、调度、真实后台任务 |

JSON合成样例仅用于schema验证。没有mock server、真实HTTP/WS消息、真实平台调用、并发数据库或设备测试，不能写成“联调通过”。
