# M0-06｜实际验证范围与限制

结果写入[evidence/validation_results.json](evidence/validation_results.json)，委托验收另绑定实际完成的预验收报告。检查不能提前标通过。

本轮使用Windows现有Python/jsonschema，未安装应用依赖。官方OpenAPI 3.1结构schema已从官方URL实际读取并保留原始字节/哈希；web文本读取器因octet-stream拒绝，Python urllib读取同URL成功，该差异保留。结构schema校验与内嵌68个Draft2020-12 schema/格式、合成正负样例、引用/操作/PM/状态/需求映射、来源/门禁与历史保护、18知识源、Markdown/JSON/秘密模式/Git检查分别记录。

没有安装或声称运行专用OpenAPI semantic linter；本轮补充本地$ref、operationId、参数与路径一致性等适用检查。没有真实API/WS、权限服务、MFA、数据库/事务并发、扫描/下载、外部适配器、设备/性能、迁移或部署；所有书面场景runtime_test=not_run。外链未全量HTTP探测，模式扫描不证明绝无所有类型私密数据。

Git传输在此前任务出现Windows凭据进程失败；本轮使用已核验现有对象建立独立仓库，并通过GitHub原生工具发布/合并。没有在本轮伪造一次新的clone/push成功，未修改全局凭据。

首次16/16组结构/合成样例检查通过，报告保留为[初次结果](evidence/validation_initial_shapes_passed.json)。随后助手语义审查发现：PostView缺少分类details投影、If-Match缺少可读取的强校验值、创建前文件上传绑定存在前向依赖。已补齐封闭details、resource_etag/ETag与临时用途scope，并增加对应正负样例；不把首次结构通过冒称没有语义缺口。后续实际复验另记。

## 完成的验证与计数

- `python scripts/build_chatgpt_pack.py`、`python scripts/check_knowledge.py`实际执行；原函数另核对18源正文/哈希。
- `python docs/reviews/M0-06/evidence/validate.py --output docs/reviews/M0-06/evidence/validation_preacceptance.json`实际17/17组通过，68个schema正例及2个创建前上传scope正例共70通过；47个合成负例全部拒绝；官方OpenAPI结构schema及本地引用/路径/权限/版本元数据核对通过。
- 23条状态事件与40条场景为书面合同走查，不宣称真实数据库并发/越权测试。75项来源、35稳定子REQ映射、8类实施门禁、原6APP/14风险和独立验收状态核对。
- 15工作区3964跟踪文件+34原始来源内容/mtime/本地HEAD/状态未改。当前父提交494文件中488份字节不变，5份活动文档旧正文原字节后缀保留；知识包按原生成器刷新。
- 委托验收登记后再运行最终适用检查；最终提交和GitHub精确HEAD的只读复验放在仓库外，避免报告自身提交SHA自引用。本地检查不称GitHub CI成功。
