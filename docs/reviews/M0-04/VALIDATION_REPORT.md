# M0-04｜实际验证与限制

本报告是本轮实际命令/探针结果，不复用旧阶段通过数字。[机器结果](evidence/probe_results.json)、[真实命令](evidence/command_runs.json)、[失败记录](evidence/operational_failures.json)、[原始锁/源码文本清单](evidence/probe_lock_manifest.json)。隔离目录在仓库外，不修改系统Python/Node/PATH，不创建业务工程或生产服务。

| 验证对象 | 本轮结果与实测边界 |
|---|---|
| Python精确运行时与依赖 | CPython3.13.16，最终50个已安装分发包均非预发布；uv稳定解析51包（含探针项目），lock --check实际exit0 |
| 最小HTTP兼容 | FastAPI/Pydantic/HTTPX内存echo，Unicode往返、额外字段422、OpenAPI生成通过；没有产品接口、认证或网络服务 |
| 配置schema | 1个有效样例；28/28缺安全参数/反转隐私/生产启用/未知字段/单位类型/跨字段冲突被拒绝；不代表真实后端权限测试 |
| PostgreSQL中文检索 | PostgreSQL17.11 UTF8、psycopg3.3.6、SQLAlchemy2.1.5真实临时库，8行合成文本；中文1/2/3字、百分号/下划线字面量、注入形状字符串，共6/6查询符合预期 |
| 中文检索优化候选 | 两种locale配置下show_trgm中文结果均空；扩展/索引能创建不等于有效中文加速。候选未选，最终基线不装该扩展；未做数据量/负载/召回能力承诺 |
| 异步驱动 | 默认Windows Proactor失败原样保留；显式SelectorEventLoop后Unicode查询通过。不是Uvicorn多进程/reload/Linux兼容验收 |
| 队列 | Celery仅JSON + memory/eager调用2+3=5通过；没有真实Redis broker、Linux worker、重投/调度或可靠性实测 |
| 后台工具 | Node24.22.0便携ZIP符合官方HTTPS SHA-256清单；npm11.19.1真实安装78包；Vue3.5.44/TypeScript5.9.3最小SFC/script/template编译通过，Vite8.3.4/Vitest5.0.5 CLI可启动；没有浏览器/DOM/产品构建/E2E |
| Unicode计数样例 | Python与JS各6例NFC标量计数一致；Dart未运行，不宣称完整输入内容策略或代理项业务校验通过 |
| 临时数据库清理 | 每次真实启动后pg_ctl fast stop实际成功，最终结果有停止记录；数据仅留本地合成夹具，没有系统服务注册 |

## 保留的失败与修正

原Git本地clone受MSYS命名对象权限限制，改用独立对象复制检出；原工作区及源资料不变。uv下载解释器后创建minor链接失败，改为直接指定目录内解释器。原后端最新redis客户端导致Kombu beta入锁，显式稳定约束报冲突后修正；不忽略失败。pnpm原生解析栈溢出，改用npm。全部与真实运行对应，不改旧冻结检查器。

PostgreSQL在沙箱里两次45秒有界初始化超时，之前两次管道等待被中断、无最终结果，不写passed。只在已授权隔离目录经执行权限复核运行后初始化成功，随机临时凭据、127.0.0.1监听、合成数据与停止记录齐全。内存/连接配置仅是夹具，不是生产预算。失败与后续成功分别封存，不将初始化超时称成SQL用例失败。

Starlette对httpx TestClient的弃用警告保留，不隐藏；当前探针通过不意味后续测试工具升级已解决。EDB ZIP有本地SHA-256/CRC和官方来源链，尚未核实独立厂商预期哈希；Node清单签名未验证。当前只称本轮记录的检查，不作完整供应链安全认证。

## 未运行与仍待决定

Flutter/Dart安装与pub锁、Android/iOS构建/真机、Linux Redis/Celery/beat、业务六层测试、设备/性能/容量/合规、数据库业务迁移和部署全部not_run。Flutter官方索引与中国镜像两次404；仅3.47.5标签可核验，Dart配对未知，不用文档示例冒充SDK已验证。

文档/来源/链接/知识包/范围/Git检查的最新结果另见[验证结果](evidence/validation_results.json)。该结果记录运行时HEAD；入库报告在提交前生成，最终提交后的只读复验保存在仓库外并在PR中报告实际SHA，避免伪造自引用HEAD。

首轮文档验证9/10：本轮报告引用的validation_results.json尚未落盘，原链接检查拒绝；真实初次结果封存为validation_initial_failed.json，补齐实际结果文件后复验通过，未修改旧链接检查器。源34件与原M0-03C工作区312件的内容/mtime保持，另见evidence/protected_workspaces.json。
