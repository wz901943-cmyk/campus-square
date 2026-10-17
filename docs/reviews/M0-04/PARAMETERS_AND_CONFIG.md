# M0-04｜基础参数与单校配置

全部数值性质、用途、来源、责任和下游依赖见[参数台账](evidence/parameter_register.json)。除明确标注的普通时区选择外，数值是工程候选，待相应业务/身份/数据合同审查；不是新产品批准，不从图片0/30、0/500等反推上限。UIC-P01～03已批准内容保留，不重新退回待批。

| 参数 | 候选值 | 单位 | 决策状态 | 定稿依赖 |
|---|---|---|---|---|
| PAR-TITLE / title_max | 80 | Unicode scalar values after NFC | engineering_candidate_pending_contract_review | M0-06, UIC-P01 |
| PAR-BODY / body_max | 5000 | Unicode scalar values after NFC | engineering_candidate_pending_contract_review | M0-06, UIC-P01 |
| PAR-INTENT / intent_max | 500 | Unicode scalar values after NFC | engineering_candidate_pending_contract_review | M0-06 |
| PAR-MESSAGE / message_text_max | 2000 | Unicode scalar values after NFC | engineering_candidate_pending_contract_review | M0-06, M3 |
| PAR-SEARCH / search_max | 64 | Unicode scalar values after NFC | engineering_candidate_pending_contract_review | M0-06, M2 |
| PAR-SEARCH-MIN / search_min | 1 | Unicode scalar value | engineering_candidate_pending_contract_review | M0-06, M0-10 |
| PAR-IMAGE-COUNT / post_image_count | 9 | files per post | engineering_candidate_pending_contract_review | M0-06, M0-07 |
| PAR-IMAGE-BYTES / image_max_bytes | 10485760 | bytes per file | engineering_candidate_pending_contract_review | M0-06, M0-07 |
| PAR-IMAGE-PIXELS / image_max_pixels | 24000000 | decoded pixels per file | engineering_candidate_pending_contract_review | M0-07 |
| PAR-IMAGE-EDGE / image_max_edge | 8192 | pixels per edge | engineering_candidate_pending_contract_review | M0-07 |
| PAR-IMAGE-TYPES / public_image_types | ["image/jpeg", "image/png", "image/webp"] | MIME allowlist | engineering_candidate_pending_contract_review | M0-06, M0-07 |
| PAR-UPLOAD-TOTAL / upload_request_bytes | 104857600 | bytes per request | engineering_candidate_pending_contract_review | M0-06, M0-07 |
| PAR-SESSION-ACCESS / access_token_ttl | 900 | seconds | engineering_candidate_pending_contract_review | APP-DEC-01, M0-05, M0-07 |
| PAR-SESSION-REFRESH / refresh_absolute_ttl | 2592000 | seconds | engineering_candidate_pending_contract_review | APP-DEC-01, M0-05, M0-07 |
| PAR-MFA / sensitive_reauth_window | 300 | seconds | engineering_candidate_pending_contract_review | M0-05 |
| PAR-CONNECT / http_connect_timeout | 5 | seconds | engineering_candidate_pending_contract_review | M0-06 |
| PAR-READ / http_read_timeout | 30 | seconds | engineering_candidate_pending_contract_review | M0-06 |
| PAR-DEADLINE / http_total_deadline | 45 | seconds | engineering_candidate_pending_contract_review | M0-06 |
| PAR-SERVER / server_request_deadline | 25 | seconds | engineering_candidate_pending_contract_review | M0-06 |
| PAR-RETRY / retry_delays | [1, 2, 4] | seconds before bounded jitter | engineering_candidate_pending_contract_review | M0-06, D088 |
| PAR-IDEMPOTENCY / idempotency_window | 86400 | seconds | engineering_candidate_pending_contract_review | M0-06, M0-07, M0-08 |
| PAR-DB-STATEMENT / statement_timeout | 5000 | milliseconds | engineering_candidate_pending_contract_review | M0-06, M0-08 |
| PAR-DB-LOCK / lock_timeout | 1000 | milliseconds | engineering_candidate_pending_contract_review | M0-06, M0-08 |
| PAR-DB-POOL / connection_pool_size | 5 | connections per API process | engineering_candidate_pending_contract_review | M0-09, M0-10 |
| PAR-DB-OVERFLOW / connection_pool_overflow | 5 | connections per API process | engineering_candidate_pending_contract_review | M0-09, M0-10 |
| PAR-PAGE / page_default | 20 | items per page | engineering_candidate_pending_contract_review | M0-06 |
| PAR-PAGE-MAX / page_max | 100 | items per page | engineering_candidate_pending_contract_review | M0-06 |
| PAR-WS-PING / ws_ping_interval | 25 | seconds | engineering_candidate_pending_contract_review | M0-06, M3 |
| PAR-WS-PONG / ws_pong_timeout | 10 | seconds | engineering_candidate_pending_contract_review | M0-06, M3 |
| PAR-QUEUE-SOFT / task_soft_limit | 60 | seconds | engineering_candidate_pending_contract_review | M0-06, M0-09 |
| PAR-QUEUE-HARD / task_hard_limit | 90 | seconds | engineering_candidate_pending_contract_review | M0-06, M0-09 |
| PAR-QUEUE-VISIBILITY / broker_visibility_timeout | 300 | seconds | engineering_candidate_pending_contract_review | M0-06, M0-09 |
| PAR-TIME / display_timezone | "Asia/Shanghai" | IANA timezone | noncritical_engineering_selection | M0-06 |
| PAR-MONEY / money_minor_unit | 1 | fen (CNY minor unit) | engineering_candidate_pending_contract_review | M0-06 |
| PAR-CAPACITY / capacity_limits | null | people; item quantities separately | pending_owner_or_contract_decision | UIC-P03, M0-05, M0-06, M0-08 |
| PAR-RATING / rating_display_precision | null | percentage display digits | pending_contract_decision | SC-01, SC-06, M0-06, M0-08 |
| PAR-ACCESS / device_and_accessibility_budget | null | logical units; device matrix | pending_owner_approval | M0-03, APP-DEC-05, M0-10 |

## 字段计数与时间

提议统一NFC规范化后数Unicode scalar，拒绝未配对代理项；Python len、TypeScript Array.from、Dart runes须按同一规范实现。组合emoji不等于一个scalar，不能向用户承诺“一个图形永远算一个字”。不得按UTF-8字节或UTF-16 code units算同一字段；原文不做NFKC兼容折叠，不默认剥掉影响语言含义的字符。纯空白或只有不可见格式符不能满足有效正文，具体过滤/显示与错误码由M0-06核定，上传和安全审查独立。

校园生活标题选填，其他六类及子场景必填，所有类别需有效正文；五个固定生活话题可空或单选，字典按UIC-P02不扩展。人数按UIC-P03区分目标与正式占额，含发起人、整笔确认和取消释放规则保持；上限、同行者资格与重复参与不在本任务自定。

存UTC带时区时间，接口RFC3339显式偏移，显示Asia/Shanghai；不接受客户端时钟作为授权/到期依据。金额以CNY分精确表达的候选不引入支付；是否允许零、上下限、精度错误与舍入仍待业务合同。

## 配置结构与边界

[单校schema](config/single_school.schema.json)和[无凭据样例](config/single_school.example.json)只允许`m0_04_design_candidate`与`isolated_development`，deployment_allowed恒false。它们用于设计审查，不能作为生产配置加载。display_name文档默认“本校”；JSON Schema的default是注解，不会自动填值，缺必填项必须拒绝，不能偷偷读取历史校名。单校id为未配置占位，不创建租户或官方学校关系。

安全字段必须显式提供：默认拒绝、匿名不公开真实身份映射、认证文件私有、会话撤销、后台MFA、禁记私密正文、隔离审核与EXIF/GPS清理；常量禁止反转，未知键一律拒绝。没有真实密码/密钥；credential_source只声明外部引用机制。架构仍须服务端实现和越权测试，schema通过不证明实际权限保护。

`validate_config.py`另外检查页大小、客户端/服务器超时和访问/刷新生命周期关系，因为这些跨字段条件不能只靠本schema表达。缺安全参数、反转隐私开关、生产环境/启用部署、未知字段、错误单位类型、跨字段冲突均有负例；只验证文档配置，不运行业务接口。

传输超时、幂等重试不改变业务事实：结果未知查询同一操作，不生成新键重发；幂等缓存过期/Redis丢失不能取消数据库业务唯一约束。退避只用于允许重试的请求，不增加草稿、重新发布或复杂离线队列。验证码、登录提供方、推送及留存期限尚未决定；不补造配置数值。

admin_mfa_required仅指既定超级管理员/身份审核员等指定角色的强制MFA；不据此新增其他角色的认证要求，精确角色矩阵由M0-05细化。
