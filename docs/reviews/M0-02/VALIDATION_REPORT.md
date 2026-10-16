# M0-02 人工验收后的证据范围（2026-10-16）

[用户最终验收记录](HUMAN_ACCEPTANCE_20261016.md)说明当前`human_acceptance_status=accepted`。以下14/14组适用文档验证、22/22组负例来自人验之前，本次远端登记不表示在原Windows本地环境重新运行；保留先前输出及失败。文档人验不等于业务、客户端性能、商店资格或上线验收；PR #5保持Draft、未合并，M0-03及后续不启动。

---

以下为原有验证报告（历史执行时点）。

# M0-02 本轮六组批准登记与真实文档验证（2026-10-16）

当前任务：登记已明确批准的SC-01～SC-06、同步受影响文档、执行适用验证并更新既有Draft PR #5；起点HEAD `06775ecc02c9fd3b8a26d3b8e6f1b9daa8eb52df`，启动main `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`，分支 `docs/m0-02-v1-scope-closure`。本轮不编写业务代码，不启动M0-03。

本轮适用文档验证 **14/14组通过（实际exit0）**，隔离文档负例 **22/22通过**，知识包 **18项正文及索引一致**；最终状态更新后再复验，机器结果以[evidence/scope_approval_validation.json](evidence/scope_approval_validation.json)及[新命令日志](evidence/scope_approval_command_runs.json)为准；下方此前13组结果属于旧HEAD，不冒充本轮结果。产品范围六组approved，原14候选14approved/0pending，M0-02最终人工验收仍not_reviewed。

## 当前来源与变更边界

- 批准依据为当前用户明确指令，对ChatGPT“前一助手完整六组方案，用户随后‘全部同意’”的报告及逐项完整重述/重申；保留当前指令准确六组摘录，未伪装成独立抓取外部原对话。未知原批准日期/时间/永久URL为null。见[批准记录](evidence/scope_approval_record.json)、[规则](evidence/scope_decisions.json)及[受控补充单](SCOPE_APPROVAL_CHANGE.md)。
- 35IDs/11父D不改；原14候选按原P批准，11P1/3P2。其余21条保留基线来源性质。评分5星、4/5好评、有效评价分母、零暂无评价、每人每合格完成记录最多一次有效对方评价、正式无效排除及匿名P0逐项检查。P2具体未定义设计未获自动批准。
- 分享M2为“实现主要能力”，不是旧“准备”；M3所需社交联动，M6实际平台验证。反馈M4实现基础闭环，M6真实运营。规则同步至矩阵/JSON/PRD/优先级/DECISION_LOG及[后续映射](APPROVED_TASK_MAPPING.md)。
- 原34份资料、五Word、原D矩阵/消息、M0-00/01及旧evidence不改；PRD/优先级/DECISION_LOG按06775ecc原字节前缀追加，原100D行号保留。旧Word不含本次新增补充层，不宣称已改版/渲染或语义同步。

## 本轮命令与适用检查

命令环境、时间、预期、实际stdout/stderr和退出码分别保存在[验证命令日志](evidence/scope_approval_command_runs.json)和[操作日志](evidence/scope_approval_operation_runs.json)。检查仅针对文档、来源、结构、批准规则/状态及隔离验证器负例，不是业务功能测试。

```powershell
python -X utf8 scripts/build_chatgpt_pack.py
python -X utf8 scripts/check_knowledge.py
python -X utf8 scripts/check_m0_02.py --source-root D:\suyin\campus_square_v1 --output docs/reviews/M0-02/evidence/scope_approval_validation.json
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --check
git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --cached --check
git fsck --full --no-dangling
```

实际参数（含单独负例/旧脚本输出路径）以日志为准。新版检查适配用户批准，并对14项、SC规则、评分分母/正样本/0样本/有效唯一性/无效排除/匿名、阶段与人验门禁增加结构断言；未运行任何业务评分函数或真实消息/微信接口。

## 失败、修复与复验（持续追加实际结果）

- 原06775ecc版M0-02脚本的pending假设现不适用，真实运行失败保存在新scope_approval前缀文件，不覆盖旧结果；原M0-01检查器旧白名单/保护假设也不适配本次授权追加层，不伪称整体通过。新检查器既检查批准来源，也逐字节保护旧evidence和原件，并独立核对授权追加层。
- 新版初测exit1：一处检查沿用自由文本必须含“M0-02”的旧假设，已改为结构task_id/approval_target及授权边界判断；知识包尚未刷新导致18源不一致，已用原脚本实际生成并通过18源正文/索引复验。其余真实结果以新证据为准。
- 一次PowerShell内联Python命令因中文弯引号被shell解析而SyntaxError、exit1；未写入文件。改为独立UTF-8 Python脚本后真实exit0，准确六组摘录与零样本显示已落盘。操作日志保留该失败/修复。

- 首次默认最终结果输出尚未生成时，报告一处链接目标不存在，真实exit1；保留[该次失败](evidence/scope_approval_validation_before_artifact.json)，产物真实落盘后原命令复验通过，不改链接规避检查。
- Git默认直连本轮实际exit128（schannel凭据错误），main/PR真实状态经已连接GitHub读取；提交将用同一分支的API fast-forward并核对本地/远端完整树SHA，不能把传输失败写成成功。

## 本轮交付状态

文档登记completed；适用文档验证passed；SC-01～SC-06产品scope approved；原14候选14approved/0pending；M0-02最终人工验收not_reviewed、验收人/时间/证据null。业务not_started/not_run，部署not_run；PR #5保持Draft，不合并、不启动M0-03。独立AI复核见[SCOPE_APPROVAL_REVIEW](SCOPE_APPROVAL_REVIEW.md)，它不替代用户验收。

- 原始工程目录D:\Projects\campus-square的本轮最终只读status回读实际exit128（this operation must be run in a work tree），与启动快照不能作成功的状态一致性比较；另两份旧任务目录status回读一致。本轮所有写入限定独立M0-02目录及证据工具目录，未修复、切换或覆盖原工程目录。该回读限制保留为未完成的外部工作区状态诊断，不冒称状态前后一致。
- 原M0-01脚本在当前文件实际落盘后的[最终复验](evidence/scope_approval_legacy_final.json)仍exit1，只有其旧任务分支/白名单组失败，其余10组通过；历史脚本/证据不修改，新版M0-02适用检查独立通过。

## 未执行与剩余风险

业务六层测试、业务构建、微信联调、数据库迁移、真机/UI预览及部署均未执行，不计通过；五旧Word未渲染，ChatGPT附件未替换，外部URL未全量探测。真实微信资格/可见性/匿名分享/素材与真机仍需后续真实检查。D045撤回/删除/搜索/图片预览、未读提醒、反馈截图等残余项不删除/重分P；争议处理、重评/修改/撤销工作流和生命周期后续细化，不擅改已批统计。全部业务实现not_started、业务验证not_run；人验not_reviewed，PR不合并、不启动M0-03。

## 以下为06775ecc及此前的历史验证报告

下方14pending、范围尚未批准及旧13组结果按其旧HEAD阅读；不覆盖本次六组产品批准和新验证证据，历史失败不擦除。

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
