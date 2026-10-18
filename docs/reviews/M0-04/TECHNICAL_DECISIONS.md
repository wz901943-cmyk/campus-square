# 2026-10-18｜APP-DEC-05 仅构建资源方向确认

云端macOS/Xcode优先已确认；供应商和Flutter/Xcode组合尚未最终锁定或构建验证。旧版本/探针为历史证据不改写，不安装SDK或改锁。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。** [当前登记](../CR-APP-001/IOS_CLOUD_BUILD/README.md)。本轮仅Draft文档PR待人工验收，不合并、不启动开发/云构建/签名或采购。

<!-- IOS_CLOUD_BUILD_20261018_CURRENT_END -->

以下为本轮前历史正文，原始字节保留。旧 main、待决范围及授权按原时点阅读；本次仅构建资源方向确认生效，其余约束继续。

---

# M0-04｜技术版本、依赖与锁定决策

状态：已授权的技术准备；普通技术选择由D100授权范围内的助手登记，平台/安全/业务规则另审；不是生产兼容认证。基准main：`c6b03d4a213ec7a994672ce668189a6510178e47`（PR #16已合并）。

依据：[D061/D062/D067/D068/D077/D087–089/D100](../../requirements/DECISION_MATRIX.md)、[原任务](../M0-00/TASK_EXECUTION_ORDER.md#L55)、[当前平台规划](../CR-APP-001/HARMONYOS_DECISION.md)。Flutter + Dart首期Android/iOS、FastAPI、Vue3、PostgreSQL、Redis、对象存储保留；HarmonyOS当前不开发。

## 版本与选择状态

以下为2026-10-17官方发布元数据和必要探针的有日期选择；不把所有最新版自动当可组合版本。[完整版本台账](evidence/version_decisions.json)、[官方来源与响应哈希](evidence/official_sources.json)、[真实探针](evidence/probe_results.json)。Python3.13选择正常GIL构建，避开实验性free-threaded/JIT；3.12.3只用于本次治理脚本，不是新项目运行基线。

| 工具/库 | 精确版本 | 性质 |
|---|---|---|
| fastapi | 0.143.3 | engineering_selection_for_isolated_probe |
| pydantic | 2.14.1 | engineering_selection_for_isolated_probe |
| SQLAlchemy | 2.1.5 | engineering_selection_for_isolated_probe |
| alembic | 1.20.0 | engineering_selection_for_isolated_probe |
| psycopg | 3.3.6 | engineering_selection_for_isolated_probe |
| celery | 5.6.3 | engineering_selection_for_isolated_probe |
| redis | 6.4.0 | engineering_selection_for_isolated_probe |
| pytest | 9.1.1 | engineering_selection_for_isolated_probe |
| httpx | 0.28.1 | engineering_selection_for_isolated_probe |
| jsonschema | 4.26.0 | engineering_selection_for_isolated_probe |
| uv | 0.13.1 | engineering_selection_for_isolated_probe |
| ruff | 0.17.1 | engineering_selection_for_isolated_probe |
| mypy | 2.4.0 | engineering_selection_for_isolated_probe |
| uvicorn | 0.54.0 | engineering_selection_for_isolated_probe |
| vue | 3.5.44 | engineering_selection_for_isolated_probe |
| vite | 8.3.4 | engineering_selection_for_isolated_probe |
| @vitejs/plugin-vue | 6.0.10 | engineering_selection_for_isolated_probe |
| typescript | 5.9.3 | engineering_selection_for_isolated_probe |
| vitest | 5.0.5 | engineering_selection_for_isolated_probe |
| @vue/test-utils | 2.5.1 | engineering_selection_for_isolated_probe |
| @playwright/test | 1.64.1 | engineering_selection_for_isolated_probe |
| pnpm | 12.14.0 | rejected_for_current_baseline |
| CPython | 3.13.16 | engineering_selection_for_isolated_probe |
| Node.js | 24.22.0 | engineering_selection_for_isolated_probe |
| PostgreSQL | 17.11 | engineering_selection_for_isolated_probe |
| Redis server | 8.2.10 | candidate_pending_Linux_broker_probe_and_license_review |
| Flutter | 3.47.5 | candidate_tag_verified_sdk_not_installed |
| kombu | 5.6.2 | engineering_selection_for_isolated_probe |
| npm | 11.19.1 | engineering_selection_for_isolated_probe |

## 选择理由与替代

- Python使用uv管理隔离环境，Pydantic2校验、FastAPI最小HTTP契约探针；不用standard/all附加包自动引入云CLI或不需要的遥测集成。遥测采集/外发默认不接入；供应商决定仍未发生。
- SQLAlchemy2.1 + psycopg3统一同步/异步驱动，Alembic保留版本化迁移职责；每请求/任务独立会话，禁止跨并发任务共享AsyncSession。与asyncpg相比减少双驱动组合；此为工程取舍，不表示已有业务模型或迁移。
- PostgreSQL17保持受支持稳定系列；补丁为本次实际观察17.11，不选RC。Redis服务端8.2.10与redis-py客户端6.4.0分别记录，不能混写成同一版本；Redis部署许可/镜像摘要和真实服务兼容留M0-09/11核验。
- 队列选择Celery + Redis作为Linux后续实施方向，beat单实例扫描数据库到期事实。比较：FastAPI进程内BackgroundTasks不适合不可丢的到期/审核任务；独立APScheduler不能替代持久队列且本轮不另加常驻调度框架。Celery不官方支持Windows；本轮导入/内存eager探针若运行，只证明序列化/调用，不证明真实broker投递、重投或调度。
- 中文检索选择参数化ILIKE连续子串作为本轮实际核验基线；pg_trgm中文加速候选在本机未满足字符分类前提，本轮不选为有效优化；一/二字仍允许且明确可能退化扫描。暂不引入Elasticsearch/分词插件/语义检索。先按类别/地点/可见性/状态过滤；实际鉴权DTO仍依赖M0-05/06。不将simple全文检索自动当中文分词，不承诺拼音/同义词/错别字召回。
- Vue3 + TypeScript + Vite；Node24 LTS替代本机20.18的版本缺口，使用目录内便携版本，不改系统PATH。Vitest、Vue Test Utils、Playwright分别保留单元/组件/E2E职责；本轮只有最小编译/非业务探针，不启动产品后台或下载浏览器冒充E2E。
- Flutter3.47.5标签可核验；SDK索引请求失败和Dart配对缺口如实登记。Flutter/Dart不拆开任意配对，M0-11安装SDK后记录完整framework/engine/Dart/平台构建组合再锁。最低Android/iOS、Xcode/JDK/Gradle及真实设备预算仍依赖APP-DEC-05，不把框架支持下限当用户支持承诺。

## 本轮真实依赖冲突与修正

初始最新redis-py8.1.0使解析器选入Kombu5.7.0b1预发布版；发现后显式固定Kombu5.6.2并禁止预发布，解析器真实报不兼容（其Redis依赖要求<6.5）。改选redis-py6.4.0与Kombu5.6.2，完整重解析/探针结果另留。未允许beta、未忽略依赖冲突。Redis服务端8.2.10候选不因客户端降版本而被替换；真实服务组合仍待Linux broker验证。

后台初始pnpm12.14.0在本次Windows真实解析中栈溢出，保留退出1日志；改选Node24.22.0自带npm11.19.1。TypeScript采用5.9.3的已知JS编译器API系列，原7.0.2最新值保留在来源快照；不将原生大版本默认当Vue工具链已兼容。

数据库探针另发现：libc/C与builtin/C.UTF-8两种配置下中文show_trgm均为空，原候选不能据“建索引成功”宣称有效中文加速。本轮改选已通过6个查询案例的参数化ILIKE基线，不默认创建中文trgm索引；语料/负载与目标Linux locale下的容量优化留M0-10/11。本轮拒绝候选及失败断言原样封存。

Windows默认ProactorEventLoop与psycopg异步连接真实不兼容；本轮仅为技术探针显式使用SelectorEventLoop后复验。后续Uvicorn运行模式、重载/子进程及Linux默认事件循环仍须M0-11验证，不能把此小探针写为应用服务器兼容通过。

## 锁定与升级

1. Python实际工程在M0-11建立pyproject、`.python-version`、uv.lock；依赖更新由单独PR生成锁并复验，CI用`uv sync --locked`拒绝过期锁。当前仅有隔离探针锁，保留在本任务证据文本中，不是应用根锁文件。
2. Node精确运行时、npm精确packageManager，package-lock.json由真实解析器生成；CI `npm ci`，严格engine/peer检查。不能用强制忽略版本或改锁哈希绕过失败。Windows探针不宣称Linux原生依赖已验证。
3. Flutter保存SDK版本/提交/engine/Dart及下载哈希；应用提交pubspec.lock，后续`flutter pub get --enforce-lockfile`；插件的Android/iOS权限、原生依赖与许可单独核查，不提前选登录/推送SDK。
4. PostgreSQL/Redis镜像按版本+实际digest锁定，M0-09/11获取可核验digest后记录；本轮没有生成假digest。安全补丁与依赖漏洞扫描留相应工程任务执行，不把能安装当无漏洞。
5. 失败/缺工具/供应商元数据冲突逐项保留，升级不得重写历史锁或旧证据；改变核心需求/安全/费用须另行批准。
