# M0-02 / PR #5 合并前最终复验

任务：`M0-02-PREMERGE-VERIFY`；执行日期：2026-10-16（Asia/Shanghai）。结论：**`ready_for_merge_review`**。这表示本次文档交付具备交给用户决定是否合并的条件，不是合并授权、GitHub Approve Review、业务测试或上线批准。

## 核验基准与环境

| 项目 | 本次真实核验 |
|---|---|
| 仓库 / PR | 私有仓库 `wz901943-cmyk/campus-square` / [PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5) |
| 目标 / 工作分支 | `main` / `docs/m0-02-v1-scope-closure` |
| 当前 main | `9d58836f5fc08e9040b6cb9fa86cccec72de55bc`；通过 GitHub main ref 重新读取 |
| 本次远端起点 | `deedf8c99bb943a0c80f9933ca85d4249c6ed307`，树 `6f420abb49fbdd56157f1e6520674d110431de01` |
| 初始本地 | `D:\suyin\m0-02-scope-closure`，`a6f191f6d7f752a6fdca531bd63e4c36f305d6fd`，干净；安全快进到最新起点 |
| 修复提交 | `532067612c5c586c22baa0e22efafe7d367d74e2`，树 `c479b5754cbfcbc6006eb49e8313a4a705b0b54a`；只恢复派生知识包序列化 |
| 原件目录 | `D:\suyin\campus_square_v1`，可访问，34份原件 |
| 环境 | Windows 11；PowerShell 7.6.5；Python 3.12.3，`D:\python\python.exe`；Git 2.55.0.windows.5；`core.autocrlf=false` |
| PR #5 状态 | 开始回读 open / Draft / merged=false；提交后再次回读，禁止在本任务改为Ready或合并 |
| PR #6 | [独立 CR-APP-001](https://github.com/wz901943-cmyk/campus-square/pull/6)，open / Draft / merged=false，HEAD `09f32148f396d763fb0762848127c94164709c23` |

最终证据提交的SHA在提交后由GitHub/本地Git回读，不能填入其自身文件制造自指哈希。准备提交的文件状态进行完整适用检查，交付时核对远端完整树与本地暂存树相等；最终HEAD再运行同一完整检查，新输出另留本地工具目录并在PR交付说明中记录。知识包内HEAD仅为生成基准。

## 人工验收及范围登记

- [人工验收文件](HUMAN_ACCEPTANCE_20261016.md)、[结构化事件](evidence/human_acceptance_20261016.json)、[任务记录](evidence/task_record.json)及[验收矩阵](ACCEPTANCE_MATRIX.md)一致：当前M0-02任务 `human_acceptance_status=accepted`。已实时回读[评论6215375249](https://github.com/wz901943-cmyk/campus-square/pull/5#issuecomment-6215375249)，原话与本次用户给出的确认一致。
- 来源是用户明确确认；评论是助手依用户原话登记，不能称为GitHub原生Approve Review。评论留存时间 `2026-10-16T12:20:41Z` 与用户原确认时刻分开；原消息精确时间/永久URL未知，仍null。
- SC-01～SC-06全部approved；原14候选仍11 P1、3 P2、0 pending；35个子REQ唯一且来源、原优先级及11个父D不变；全部业务实现not_started、业务验证not_run。P2不加入首版分母，匿名、权限和隐私P0不下调。
- [旧产品范围批准事件](evidence/scope_approval_record.json)中的历史 `not_reviewed` 与当前任务验收事件的 `accepted` 分开校验。六组规则/子REQ的业务人验仍未执行，不因文档人验变为业务已验收。
- `pr_merge_authorization=null`、`next_task_authorization=null`；没有替用户批准合并、M0整体或后续任务。
- 当前检查脚本未改动。已有22个负例保留，另在内存深拷贝上真实验证[9个当前人验门禁负例](evidence/premerge_acceptance_gate_probes_20261016.json)：验收回退、伪造合并/后续授权、范围回退、编造时刻、缺原话、验收推导合并、错误验收人、缺证据指针，全部按预期拒绝。这些不是业务测试。

## 真实命令和结果

每次命令的argv、cwd、实际UTC起止时间、退出码与stdout/stderr摘要见[本次命令记录](evidence/premerge_command_runs_20261016.json)。超长输出保存摘要、字符数及SHA-256，完整原始捕获在 `D:\suyin\m0-02-premerge-tools\command_runs.json`。API调用没有OS退出码，以工具返回和对象SHA校验记录，不能伪装成shell exit0。

| 实际命令 / 检查 | 实际结果 |
|---|---|
| `git status`、`git branch --show-current`、`git rev-parse HEAD` | exit0；分支正确；起点及每轮HEAD如命令日志 |
| `python -X utf8 scripts/check_knowledge.py` | 各轮exit0；这是旧结构检查；18源完整正文/索引另由M0-02检查器核验 |
| `python -X utf8 scripts/check_m0_02.py --source-root D:\suyin\campus_square_v1 --output docs/reviews/M0-02/evidence/premerge_validation_20261016.json --negative-output docs/reviews/M0-02/evidence/premerge_negative_probes_20261016.json` | 初测exit1；13/14组，唯一失败为全PR知识包空白差异；22/22负例、18/18知识源本轮实际通过 |
| 同上，另存 `premerge_validation_20261016_repaired.json` / 对应negative文件 | 生成器恢复CRLF后的中间复验exit1；仅工作区相对旧LF HEAD的空白检查失败；main整体diff已exit0 |
| `python -X utf8 scripts/build_chatgpt_pack.py` | exit0；使用原生成器，不改18份来源或生成脚本；最终活动入口更新后再次执行 |
| 同一M0-02检查，另存 `premerge_validation_20261016_after_snapshot_commit.json` / 对应negative文件 | 修复提交后的真实exit0，14/14组、22/22负例、18/18知识源；准备交付文件另完整复验 |
| `python -X utf8 scripts/check_m0_01.py --source-root D:\suyin\campus_square_v1 --output docs/reviews/M0-02/evidence/premerge_legacy_validation_20261016.json` | 真实exit1；10/11组通过；唯一旧任务分支/白名单组不适配本次M0-02。旧脚本未改，整体不登记为passed |
| `git -c core.whitespace=blank-at-eol,space-before-tab,cr-at-eol diff --check` | 初测exit0；序列化修复的中间差异exit2；修复提交后及最终准备文件exit0；cached与main整体diff同样核验 |
| `git fsck --full --no-dangling` | 每次实际exit0，包括导入最新对象后和最终准备阶段 |
| `git fetch origin main docs/m0-02-v1-scope-closure` | 真实exit128：凭据进程/终端认证失败；改用已连接GitHub，未伪报成功 |
| `git merge-base --is-ancestor`、`git merge --ff-only` | 最新起点同步真实exit0；精确对象和清洁工作区校验后快进，无历史重写 |
| `git merge-file -p`（5个临时文本探针） | 各exit1，均有冲突；这是预期冲突发现，不是检查通过或实际分支合并 |
| 当前任务人验内存负例辅助脚本 | exit0，9/9按预期拒绝；原件和仓库输入未被负例修改 |

## 十四组适用检查

报告与三个活动入口已落盘、知识包已再次生成后的真实结果见[最终准备文件14组结果](evidence/premerge_validation_20261016_final.json)及[22组负例](evidence/premerge_negative_probes_20261016_final.json)，实际exit0，全部通过。本次产物均使用新premerge前缀，历史14/14、22/22结果没有覆盖。提交前会对完整暂存文件再执行相同检查；最终HEAD回读验证另存工具目录，不把旧HEAD结果冒充新HEAD结果。

| 组 | 本次检查 | 结果 |
|---|---|---|
| 1 | D001–D100原选择、来源矩阵、PRD追踪 | 100/100一致 |
| 2 | 34原件、首次导入和历史58对象基准 | 34/34原件哈希及34/34首次导入一致 |
| 3 | 历史24输入、9输出及8份历史记录 | 通过，历史有意管理差异保持原说明 |
| 4 | main的82文件基准保护、M0-02白名单及空白 | 通过，无越界文件/删除；批准追加层保留旧字节前缀 |
| 5 | 五Word字节、ZIP CRC/XML与UI来源缺口 | 通过，Word未改未渲染；不是排版/视觉验收 |
| 6 | 13历史发现及17风险 | 保留，未批量关闭 |
| 7 | 35子REQ、原来源、P、依赖、风险、矩阵 | 全部一致，原14候选11 P1/3 P2/0pending |
| 8 | 六组批准、评分统计及隐私规则 | 通过，旧范围事件仍历史not_reviewed |
| 9 | 当前任务启动、产品批准、人验及授权门禁 | 通过，任务accepted、两项后续授权null |
| 10 | 全仓Markdown本地目标与锚点 | 通过；不是全量外链联网探测 |
| 11 | JSON本地引用及原来源行区间 | 通过；声明字段与原始来源路径分别解析 |
| 12 | 18源正文、顺序与SHA-256索引 | 18/18一致；正文换行规范化UTF-8哈希与原始字节哈希分开 |
| 13 | 全仓敏感模式与Word XML | 无模式命中；模式扫描不保证发现所有私密事实 |
| 14 | 隔离文档验证器负例 | 22/22；只检验文档验证器，不是业务用例 |

## 初测失败、最小修复及交付范围

初测快照是LF，而main历史知识包是CRLF。全PR diff把已有来源正文中的四个Markdown双空格换行当成新增尾随空白，真实exit2；18源正文和哈希当时已经一致。原生成器在Windows写出CRLF，保留全部来源文本；修复在原分支形成单独知识包提交，随后不放宽空白规则、不修改原始正文或任何检查脚本，重新取得14/14通过。中间工作区/cached相对旧LF提交的真实失败也保留。

必要修改限于派生 `CHATGPT_KNOWLEDGE_PACK.md`、三个活动入口 `PROJECT_PROGRESS.md` / `HANDOFF.md` / `CHANGELOG.md` 的本次复验前缀，以及本报告/新premerge证据。原34份资料、D矩阵/消息来源、五Word、M0-00/01、既有M0-02证据与验收记录、PRD/优先级/决策日志已批准补充层保持字节不变。没有业务代码、Flutter工程/依赖或CR-APP-001文件夹混入。

来源前快照见[保护基准](evidence/premerge_protection_before_20261016.json)。该基准逐文件登记92项当前受保护文件，并包含34原件和PR #6工作区哈希。准备文件状态再次比较，任何差异均应阻断；最终源码/范围diff和保护结果另存本次机器证据，不修改旧manifest。

Git命令行传输失败后，连接GitHub精确导入10个提交、10份递归树和10个缺失blob，全部按Git原SHA校验；本地fsck通过，原有提交保留。一次创建远端修复提交被自动审查拒绝（误认为缺少精确内容/目的地授权），展示本任务第13行和步骤7的明确授权、原分支及完整diff后，同一操作重试获准；未通过其他渠道绕过拒绝。[GitHub起点与传输记录](evidence/premerge_github_start_20261016.json)保留该事件和工具参数/临时审计探针错误的纠正；没有把API错误写成命令成功。

## PR #6依赖与残余风险

[只读重叠证据](evidence/premerge_pr6_overlap_20261016.json)显示五个共享文件：`CHANGELOG.md`、`CHATGPT_KNOWLEDGE_PACK.md`、`DECISION_LOG.md`、`HANDOFF.md`、`PROJECT_PROGRESS.md`。从同一main精确blob建立临时文本探针，五个均exit1/有冲突；未执行任何PR分支合并，未改动PR #6。PR #5对当前main的可合并状态与两PR之间的冲突是不同问题。

后续若先合并PR #5，再处理PR #6，应保留六组已批准范围和后来accepted事件，避免PR #6旧not_reviewed快照回退；若顺序相反，同样须整合两套有效记录。两种顺序都要重新验证、保留批准来源，并从整合后的18源重新生成知识包，不能整份择一覆盖。SC-04小程序码与Flutter替代的APP-DEC-02仍待单独决定；本次不替换它，不评估或实现Flutter迁移。

D045等原能力、未读提醒、反馈截图、争议/无效后重评工作流、文件生命周期、真实平台资格与隐私安全合同等仍保留后续受控细化要求。17项历史风险未关闭。这些属于后续实施门禁，不能因文档复验通过被解释为已实现或上线可行。

## 未执行、限制和停止点

未执行业务六层测试、业务构建、Flutter SDK安装/编译、真机或微信登录/推送/分享联调、数据库迁移、部署、云资源操作、商店提交或正式发布；五Word未改版/渲染；ChatGPT项目附件未替换；外链未全量联网检查。结构与敏感模式检查不证明完整语义、真实业务正确性或所有隐私风险已消除。

本次没有操作其他工程工作区；只对PR #6隔离目录做只读HEAD/树/逐文件哈希/status前后比较。原先 `D:\Projects\campus-square` 的历史诊断限制继续保留，本次不扩展排障，也不宣称其当前可访问或状态前后一致。

**最终建议：`ready_for_merge_review`。** 已有明确用户人验；当前文档、来源、范围、知识、链接、负例和Git适用检查具备真实一致证据。仅更新既有PR #5原分支，保持Draft；合并、main修改、PR #6处理、M0-03及后续任务、业务实施和发布均未授权。完成本次报告和分支交付后停止，由用户另作合并决定。
