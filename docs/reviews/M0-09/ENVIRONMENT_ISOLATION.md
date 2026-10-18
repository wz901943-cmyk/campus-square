# M0-09｜开发、测试、正式隔离设计

本文件和 [environment_plan.json](evidence/environment_plan.json)、[非运行配置合同](evidence/config_contract.json) 是待实施的目标设计。三个profile均 `enabled=false`、`deployment_allowed=false`，actual_host、domain、region、account均为null；不能被应用当成可运行配置。当前资料工作区只生成文档和静态检查结果。

| 维度 | 开发 dev | 测试 test | 正式 prod |
|---|---|---|---|
| 计算目标 | 独立本地Linux VM/engine，未创建 | 另一独立Linux VM/engine，未创建 | 独立正式账户/项目及宿主，未知且不访问 |
| 数据 | 仅隔离合成数据 | 仅隔离合成数据，固定用例可版本化 | 真实数据门禁未满足，禁止收集 |
| 数据库/队列/缓存 | 各自独立目标、角色与卷 | 不借用dev目标或凭据 | 不与dev/test同daemon、凭据、卷或数据 |
| 网络 | campus_dev_network_plan | campus_test_network_plan | campus_prod_network_plan，仅设计名称 |
| 入口 | 未来授权后仅loopback应用入口 | 未来授权后仅loopback应用入口 | 仅经批准的HTTPS入口，未配置 |
| 外部API | 默认关闭/无模拟服务运行 | 默认关闭/无模拟服务运行 | 供应商与用途/数据流批准前关闭 |

不同Compose项目名、数据库名或Redis DB编号不能替代完整隔离。当前设计要求独立VM/engine目标；宿主/平台特权管理员仍有能力访问底层，不能据此宣称恶意宿主隔离。正式不放在资料工作区或开发测试引擎。按 [Docker bridge](https://docs.docker.com/engine/network/drivers/bridge/) 和 [端口发布](https://docs.docker.com/engine/network/port-publishing/) 文档，同bridge可互通，发布端口会改变宿主可达性；这些设置尚未实际部署与验证。

```mermaid
flowchart LR
  D[开发 Linux VM或engine 未创建] --> DD[开发 DB 队列 存储 合成数据]
  T[测试 Linux VM或engine 未创建] --> TD[测试 DB 队列 存储 合成数据]
  P[正式独立账户及宿主 未授权] --> PD[正式隔离数据域 门禁未满足]
  R[已授权私有GitHub 文档PR] --> V[静态配置审计及文档证据]
```

箭头表示目标设计，不表示真实连接。dev/test/prod之间默认无路由，无生产数据复制或生产凭据fallback。先显式选环境，再加载该环境的已批准引用；缺失、重复、未知或混用配置必须拒绝。开发测试数据库/Redis不发布宿主端口；实际宿主、IPv4/IPv6、防火墙与出站验证留M0-11/14，不能用静态字符串检查代替。

每环境分离隔离上传、公开安全派生件、私信、认证证明、临时导出五类逻辑存储区；这些是逻辑引用，不是实际桶。proof不得进公开CDN、公开URL或常规备份。常规备份vault与服务运行身份分离，恢复身份不得作为应用身份。具体云/本地产品、账户、region、TLS/密钥和真实对象策略待核，详见缺口G09-01～11。
