# 工程范围与职责

| 路径 | 本轮实际范围 | 后续边界 |
|---|---|---|
| apps/mobile | Android/iOS Flutter空壳；工程文字、渲染检查、pubspec.lock | 产品页面、登录/推送/分享SDK、正式包名、最低OS、iPad正式支持均不由模板批准 |
| apps/admin | Vue3/TypeScript/Vite工程占位与构建 | 不实现后台登录、权限或管理业务 |
| services/api | FastAPI进程存活200、外部未接入就绪503；未知profile拒绝；无业务路由 | M0-06的51业务操作未实现，未建库/连接真实服务 |
| services/worker | 包边界、依赖锁、未配置状态退出2；无默认broker或业务任务 | Linux真实broker探针与应用业务worker分别记录，探针不复制为M1业务 |
| packages/contracts | 引用M0-06/08权威设计，不复制合同 | 不生成假客户端或另立DTO真相 |
| config/ops/tests | skeleton配置样例、运维边界、6个后端工程用例及Flutter渲染检查 | 三正式profile仍待落实；六层业务测试及CI留后续 |

D001–D100、SC-01～06、P0/P1/P2、匿名/权限/用途期限保持。APP-DEC-05仅构建资源方向获批，其余子项与APP-DEC-01/02/03/04/06待定。20外部缺口、3合同缺口、14平台风险不批量关闭；241业务用例仍not_run。无真实学生、认证材料、私信、生产数据或生产凭据。

技术健康检查不展示服务端环境、令牌或账户信息。所有本机服务检查只绑定loopback，完成探针后关闭相应进程。业务DTO、数据库、队列业务、迁移、图片处理、登录提供方和产品UI均未实施。
