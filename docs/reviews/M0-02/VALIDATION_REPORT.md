# M0-02 独立文档复核与真实本地验证

2026-10-16，Windows 11；基线 main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；既有分支 `docs/m0-02-v1-scope-closure`，续验检出 HEAD `a7c69f9cc56c6b6442c4fd31b584a5ed43a22c4d`；沿用 [Draft PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)。本节为当前本地续验，后附此前远端预检原文，按历史时点阅读。

本轮适用文档检查 **13/13组通过（exit0）**；**18/18项知识源正文与索引匹配**；**12/12类隔离文档负例通过**。旧M0-01脚本最终仍exit1，仅余其分支/任务白名单不适用组，其余10组通过；该整体失败原样保留，不宣称旧脚本通过。35条子REQ已逐条独立AI复核、7项文档发现已修复并回读；14条候选全部仍为pending。范围结论、任务人工验收和PR合并均未批准。本任务只检查文档和需求范围，没有业务功能测试通过结论。

## 环境、工作区与来源

- 工作目录 `D:\suyin\m0-02-scope-closure`；原件 `D:\suyin\campus_square_v1` 存在，34份来源与Git历史可实际核验。Python `3.12.3`，可执行文件 `D:\python\python.exe`；Git `2.55.0.windows.5`；工具PowerShell `7.6.5`，另执行Windows PowerShell版本探针为 `5.1.26100.9711`，不是同一shell。
- 从现有本地克隆以 `git clone --no-hardlinks --no-checkout D:\suyin\m0-01-baseline-trace D:\suyin\m0-02-scope-closure` 建立隔离副本，未切换其他任务分支；原工程分支确有未提交文件，前后状态证据独立保存。
- 默认 `git ls-remote` 真实exit128：schannel `SEC_E_NO_CREDENTIALS`；显式OpenSSL且禁凭据交互的探针也exit128：无法获取私库用户名。没有把失败写成成功。已连接GitHub API回读main、PR和Git数据；15个缺失blob、6个commit及各树按原Git SHA精确校验导入，本地 `git fsck --full --no-dangling` exit0。没有合成替代基线、强推或重写历史。
- API调用没有OS退出码，以工具 `isError=false` 和返回值确认；完整请求参数/返回的main与PR状态、对象校验见[传输证据](evidence/git_transport.json)。最终提交SHA由Git/PR回读，不由知识包生成HEAD推定。

## 真实命令与证据

每次命令的时间、cwd、参数、预期、stdout/stderr、退出码和环境分别保存在[根命令日志](evidence/command_runs.json)、[验证命令日志](evidence/command_runs_validation.json)与[旧脚本命令](evidence/legacy_command_run.json)。独立语义复核有自己的[命令及修复快照证据](evidence/independent_review.json)。不把外部API结果伪装成本地命令退出码。

```powershell
python -X utf8 scripts/build_chatgpt_pack.py
python -X utf8 scripts/check_knowledge.py
python -X utf8 scripts/check_m0_01.py --source-root D:\suyin\campus_square_v1 --output docs/reviews/M0-02/evidence/legacy_validation.json
python -X utf8 scripts/check_m0_02.py --source-root D:\suyin\campus_square_v1 --output docs/reviews/M0-02/evidence/validation_results.json
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --check origin/main
git diff --name-status origin/main
git fsck --full --no-dangling
```

实际Python绝对路径、额外参数和最终每次运行以日志为准。没有运行会改写历史M0-01登记/证据的生成器；旧检查器的输出显式写到M0-02目录。新脚本复用原检查器的适用来源/历史等函数，单独增加本任务main白名单及子REQ/状态校验，未放宽冻结原件保护。

## 检查范围与实际结果

| 检查 | 已获真实证据 / 限定 |
|---|---|
| 子REQ真实性与来源 | 35个唯一稳定ID、11父D；各父D精确来源段/消息UUID、关联工程D来源、表与JSON一致；D024八项、D020三项；[逐条AI语义复核](INDEPENDENT_REVIEW.md)另外保留推断和修复，不把结构断言当语义蕴含 |
| 候选P、风险、依赖和状态 | 14个精确候选集合pending；原HEAD建议P未改；风险/SC/任务引用存在；D020/D058阶段候选单列pending，任务映射只是规划；人工验收/审批人空值 |
| 原件/历史/Git | 34原件历史哈希与34首次导入字节匹配；旧基线58对象、24输入、9输出、M0-00八文件与M0-01全部历史记录受保护；旧基线30同源+4活动管理差异按来源登记解释 |
| 五Word/来源限制 | 五原件字节、ZIP CRC/XML可读及原映射一致；未改Word、不将结构检查等同版式/语义等价；UI原图/许可缺口继续保留 |
| 链接与跨文档 | 实际本地Markdown路径/锚点、JSON路径/源行范围扫描；最终统计取validation_results；外部URL不作全量可达性宣称 |
| 知识包 | 原生成器18源正文与规范化文本哈希索引完整比对；先前过期失败保留，本轮原脚本生成后18源复验通过；规范化文本哈希和原始字节SHA256分开 |
| 差异/删除/敏感信息 | main基准白名单、无意外删除、受保护文件逐字节不变；文本与Word XML模式扫描；模式扫描不能证明没有任何秘密或隐私信息 |
| 隔离负例 | 内存deepcopy/只读路径分类等隔离验证；父D错误、邻段来源、自批范围、少评论项、自批阶段、假风险/任务/验收、缺链接、合成凭据、越界业务代码等12类；不是业务负例测试 |

完整适用检查13组的最终结果见[validation_results.json](evidence/validation_results.json)，负例见[negative_probes.json](evidence/negative_probes.json)。源文件和历史哈希未为迎合当前树而更新。

## 失败、修复与复验

1. Git TLS/凭据失败：exit128如上；通过连接GitHub读取并精确验证对象恢复本地真实检查。Git直连认证本身仍未修复；使用GitHub API提交既有PR分支。
2. [初测](evidence/validation_initial.json)真实exit1：13组中知识包过期与隔离负例失败。负例原拟邻段却硬编码了D014正确区间，未触发预期拒绝；修成从该源段end+5动态构造越界并复验，未修改原件。初次错误及输出保留；修复后12负例通过。
3. 原M0-01脚本[初次结果](evidence/legacy_validation.json)真实exit1：旧分支/白名单拒绝M0-02且快照过期。历史脚本不修改，不把其整体失败说成通过；新M0-02检查器专门验证本任务白名单并复用其仍适用的其余检查。知识包生成后已再次运行原脚本，[最终结果](evidence/legacy_validation_final.json)仍exit1且仅剩任务不适配组，其余10组实际通过。
4. 独立复核保留7项原发现并逐一回读修复；一次PowerShell向Python传递引号的命令exit1，改here-string实际重跑exit0，详见独立证据。语义复核通过不替代产品批准或人工验收。

5. 首次写出最终结果文件前，两处文档链接指向尚未生成的 `validation_results.json`，新版/旧版检查均真实exit1；保存[新版该次失败](evidence/validation_before_first_output_exists.json)及[旧版该次失败](evidence/legacy_before_first_output_exists.json)。结果文件实际落盘后原命令复验，链接检查通过，不改链接规避检查。
6. 最终差异复核的初次临时脚本未用NUL分隔，Git中文路径引号造成假Word新增/删除；进程exit0但该次判读无效。改 `git ls-tree -z` 后复验无删除/越界，真实记录见[最终差异复核](evidence/final_diff_review.json)。

## 交付状态

| 维度 | 状态 |
|---|---|
| 文档编制/独立AI复核 | completed，仅候选登记与文档修复交付 |
| 适用文档验证 | passed，13组/18知识源/12类隔离负例；所有失败历史保留 |
| 产品范围闭合 | pending，14候选与SC-01～SC-06仍需用户结论 |
| 人工验收 | not_reviewed，评审人/时间/证据null |
| 本任务操作授权 | approved，仅M0-02文档、检查、修复和既有PR交付 |
| 业务实现/测试/部署 | 任务实现not_applicable；子REQ实现not_started、业务测试not_run；部署not_run |
| PR/下游 | #5保持Draft；不合并、不启动M0-03 |

## 未执行检查与剩余门禁

- 业务六层测试、业务构建、数据库迁移、设备/UI预览均不适用于此次文档范围；微信真实接口/小程序码联调、部署、发布未执行，缺相应实现和授权/平台条件。不计为业务通过。
- 未进行五份未改历史Word的渲染/版式复核；没有生成新Word或布局变更，字节/CRC/XML核验结果仅覆盖其实际范围。未全量探测外部URL、未上传/替换ChatGPT附件。
- SC-01～SC-06、14条P级候选及未完全拆解的D045/未读提醒/反馈截图等原子项需要用户明确范围结论，原能力继续保留；M0-02尚未正式范围闭合。F01/F02/F07/F08/F09、R01/R02/R16等不因文档修复自动关闭。
- 人工验收 `not_reviewed`，评审人/时间/证据null；仅本次文档工作授权approved；产品范围pending；部署not_run。PR #5保持Draft，不合并、不执行M0-03及后续任务。

## 以下保留先前远端预检记录（历史时点）

下文的“未执行本地”只描述原远端会话，不能覆盖上方当前本地续验及新增机器证据。

# M0-02 文档预检与验证限制

日期 2026-10-16；来源 main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；分支 `docs/m0-02-v1-scope-closure`。本轮通过已连接 GitHub 的只读读取核实合并基线和来源，再以当前聊天授权建立独立分支。实际 Codex 本地工作树、Python版本、Git diff、知识包脚本及CI环境**未被此远端接口会话执行或验证**，不得将以下预检冒充这些检查。

## 实际执行的结构预检（GitHub文档生成调用内的JavaScript断言）

- unique_subreq_ids：passed
- valid_parent_d：passed
- source_defined：passed
- comment_eight：passed
- sharing_three：passed
- pending_has_no_approval：passed
- all_not_implemented：passed
- safety_preserved：passed
- all_five_topics：passed

实际统计：35条子REQ；候选待用户批准 14；D024为8条、D020为3条；均未实现/未运行业务测试。生成内容还需在有完整本地仓库的Codex环境重跑规范要求的链接、校验、来源哈希、知识包和秘密扫描；以上预检不是集成/业务测试。

## 未执行或待后续处理

- 没有在本会话运行 `python scripts/build_chatgpt_pack.py` / `python scripts/check_knowledge.py` / `python scripts/check_m0_01.py`；不能宣称知识包已刷新或原始字节完整性已复验。需要在同一分支克隆/隔离工作区完成这项工作并更新报告。
- 未执行本地Git diff --check、完整库链接检查、历史Word/来源哈希复核、秘密检查、业务六层测试、数据库迁移、微信联调、真实设备预览和部署。
- 未来PR合并前必须完成适用检查，保留真实输出及失败/复验记录；不能将本报告作为已达到M0-02完整验收的证明。
- M0-02产品取舍SC-01～SC-06尚待用户批准；按需部分关闭，不得擅自修改冻结P级/DECISION_LOG。

状态：文档候选草案已编制；结构预检通过，但**完整文档验证尚未完成**；`human_acceptance_status=not_reviewed`、`deployment_status=not_run`。

## 追加：GitHub远端回读预检

完成首次候选提交后，通过 GitHub 读取本分支9个文件（五份M0-02文档、子REQ JSON、三份活动文档），实际执行并通过13项有限断言：远端文件可读、JSON可解析、ID唯一、35条ID均在矩阵、D024八项、D020三项、D045证据行2031–2078已修正、14项待批准没有被标已批准、受保护历史文件不在本次变更清单、简单明文密钥模式未命中、CHANGELOG/HANDOFF/PROJECT_PROGRESS均含任务记录。该模式扫描不是完整秘密审计。

GitHub compare回读显示相对main基准 ahead 1（在D045修正和交接补交之前），首次提交仅改九个预定路径，没有删除；后续提交需再次回读真实HEAD/文件列表。这里没有声称运行本地diff、18项知识包检查、完整来源语义对照或业务测试，全部仍待Codex本地续验。续验步骤见 [CODEX_HANDOFF](CODEX_HANDOFF.md)。
