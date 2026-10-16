# M0-01 验证与人工验收交接

交付日期：2026-10-16（Asia/Shanghai）。V1.0；起点为最新origin/main `ddd80c01f4442d820593e961e6999f77894e0aad`；分支 `docs/m0-01-baseline-trace`，独立克隆 `D:\suyin\m0-01-baseline-trace`。文档已交付、适用验证通过；M0-01自身人工验收仍为 `not_reviewed`。

M0-00于2026-10-15获用户明确验收；M0-01执行授权依据为[批准评论](https://github.com/wz901943-cmyk/campus-square/pull/3#issuecomment-6194460372)。[批准快照](evidence/approval_record.json)保存作者、原文和留存时间，区分用户确认日期与评论时间。M0整体、M0-02以后、候选产品范围及部署未获本轮批准。

## 交付与版本

- [来源登记](BASELINE_SOURCE_REGISTER.md)：126条分层记录（34原件、34首次导入、58个main输入），原始字节SHA-256与Git blob分开。
- [需求追踪](REQUIREMENT_TRACEABILITY.md)：100项D的来源消息/行、原P/M和真实文档任务映射；仅定义稳定子REQ规则，无新增子需求批准。
- [冲突登记](CONFLICT_REGISTER.md)：13F、17R及7项差异，共37项（33 open、3 registered、1 current_status_corrected）；17项历史风险全open。
- [状态规则](STATUS_RECORD_RULES.md)、[任务记录](evidence/task_record.json)及同目录来源、历史、Word、命令、失败/复验JSON；两个M0-01登记/检查脚本。
- 同步AGENTS、README、PROJECT_PROGRESS、HANDOFF、CHANGELOG、SYNC_POLICY及现有派生知识包；无业务或CI建设。

原样导入 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`；PR #3整合 `feb70a715e8e96cc6c8d00cc8760306b0fde5a5c`；本任务起点为上述合并提交。知识包HEAD只代表生成时检出基准，其正文可含未提交修改，不是最终SHA。最终HEAD/PR由交付时Git/GitHub回读，不伪造自引用。

## 实际命令和结果

[command_runs.json](evidence/command_runs.json)记录每次命令、UTC起止、cwd、预期、stdout/stderr及退出码。环境：Windows 11、Python 3.12.3、Git 2.55.0.windows.5。[validation_results.json](evidence/validation_results.json)最新11个检查组全部通过。所有数量由读取计算，未以旧清单数字直接充作通过。

```powershell
python -X utf8 scripts/build_m0_01_register.py --source-root D:\suyin\campus_square_v1
python scripts/build_chatgpt_pack.py
python scripts/check_knowledge.py
python -X utf8 scripts/check_m0_01.py --source-root D:\suyin\campus_square_v1
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --check
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --cached --check
```

登记脚本、原知识生成和结构检查均实际执行成功。统一检查器重读Git对象、原件、工作树和登记，不信任已有passed布尔；暂存前后检查白名单及diff。结果和追加命令日志不包含自身最终哈希，最终由真实Git提交保护；链接/扫描精确计数见对应次JSON，交接链接增加可使计数变化。

| 用户要求 | 实际检查及结论 | 主要证据/检查组 |
| --- | --- | --- |
| 100项编号连续唯一 | 来源、矩阵、PRD恰D001–D100，唯一连续 | requirement_traceability.json；组1 |
| 原选择逐项一致 | 100/100字母一致；D001自然语言、D028/D029歧义及D097上下文保留 | 逐项choice_comparison、UUID/行；组1 |
| 子REQ无失联 | 当前实例0、各child_req_ids为空；未来必须绑定D和真实来源 | 追踪规则；组1 |
| 原件与历史未误改 | 34/34原件匹配历史，34/34首次导入一致；24/24输入副本、9/9导入输出、8/8历史文件核验 | source_comparison、historical_integrity；组2–3 |
| 有意差异可解释 | main与来源30同+4异；本轮7活动文件当前原始字节哈希/理由另列；51受保护输入与Git字节一致、无删除 | 组2–4 |
| Word/Markdown/UI真实版本 | 五对V1.0、原始哈希、ZIP CRC和段落/媒体核验；Git、原包及Word均无参考图片 | word_markdown_mapping；组5 |
| F/R保留及后续归属 | 13F、17R在37项登记中全部覆盖，后续任务及所需批准明确；17风险未关闭 | conflicts.json；组6 |
| 本地链接及交叉引用 | 全仓Markdown本地目标/锚点、JSON路径/源行通过；知识包内链接按原源目录解释 | 组7–8 |
| 知识包真实生成/检查 | 原脚本成功，18项源正文及统一换行UTF-8索引哈希匹配 | command_runs；组9 |
| diff/删除/敏感信息 | 白名单、三种diff空白检查通过；含五Word XML凭据模式无匹配；独立状态/真实批准核验通过 | 组4、10–11 |

## 失败、修复与复验

1. 独立审阅发现初版生成器对旧24输入的AGENTS/README误取后来main层。已改为真实原件层，进度/日志取M0-00输入副本，重新生成24/24匹配，旧哈希未修改。Word元数据改从同一固定Git字节读取；原件漂移/导入不符先停止。审阅发现不冒称实际命令失败。
2. 默认 `git diff --check` 把既有CRLF的CR识别为尾随空白而退出2。按仓库原有 `cr-at-eol` 口径复验成功，仍检查真实尾随空格/制表符。新增文件进入暂存后又发现STATUS_RECORD_RULES末尾多余空行，暂存检查真实退出2；已仅删除该新增文档的多余EOF空行，再暂存并复验。两次失败均在命令日志保留。
3. [首次统一检查](evidence/validation_attempt_01.json)退出1、4组失败：本克隆22文件被系统 `core.autocrlf=true` 自动从LF检出为CRLF；外部URL误按本地路径；旧相对manifest误按新Git根目录。逐项证实只有换行后，仅为本独立克隆设置 `core.autocrlf=false`，从同一固定blob重检出精确字节，见[字节保真记录](evidence/checkout_byte_fidelity.json)。历史Git对象、真实原件、旧哈希均未变，保护标准未放宽。URL/历史路径解析修正后11/11复验通过。
4. [真实负例](evidence/negative_probes.json)在临时原包副本改README字节，生成器按预期退出1，真实原件及既有登记未变。此通过表示成功拒绝篡改，不是将普通失败标成功。

[独立技术复核](evidence/independent_document_review.json)未发现提交阻断项，不替代用户验收或GitHub PR Review。

## 遗留事项与限制

TASK_BACKLOG显式映射76/100；合并M0-00建议后仍无显式任务关联的9项为D001、D003、D021、D022、D045、D055、D056、D057、D090。空字段及CF-H07保留，交后续获准M0-02/10/13闭合；不虚构Issue或提前建立外部体系。本任务尚无专属Issue，字段null，不错误关联或关闭另一分支的工程骨架Issue。

Word与Markdown同属V1.0文档族，未证明逐字语义等同；原Word未修改，未重验旧版式。UI详细规范/发布表单仍为初稿，参考图版本、确认、许可缺口交M0-03。评价、完整评论、私信图片等子范围交M0-02；匿名、隐私、安全和权限保持原优先级。结构、字母、哈希及模式检查不证明业务正确、语义无冲突、绝对无私密信息或法律合规。

## 未运行及人工验收

业务六层测试、业务构建、UI设备预览、数据库迁移、微信/第三方真实联调和生产部署均未执行；对文档范围为 `not_applicable`，部署单列 `not_run`。未安装依赖、连接生产、生成UI、改产品决定、创建批量Issues/Projects或替换ChatGPT附件。外部URL不批量探测；批准和PR状态由GitHub接口单独回读。

M0-01机器/文档条件已满足：来源分层/哈希可核验；100项原选择保留；无失联子REQ；D003本校及D028/D029历史不覆盖；Word/UI缺口和13F/17R有归属；适用检查成功、失败和局限可追溯。当前文档范围无执行阻断，具备申请人工审查和验收的条件。

人工待办：用户或真实指定评审确认来源索引、追踪规则、冲突归属及验证证据，明确给出M0-01结论。`human_acceptance_status=not_reviewed`，验收人/时间/证据为空，M0整体未通过。独立[PR #4](https://github.com/wz901943-cmyk/campus-square/pull/4)已创建并回读，状态open、未合并；交接元数据记录了实际内容提交及回读时HEAD，最终提交不自引用。完成本轮交接复验后立即停止，不自行合并，不启动M0-02。
