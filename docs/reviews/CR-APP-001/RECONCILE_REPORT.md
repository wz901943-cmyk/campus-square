# CR-APP-001-RECONCILE 文档整合与真实验证报告

本轮将已合并M0-02的main整合到既有PR #6分支，更新当前事实、来源与检查器。**结论：ready_for_human_review。** 本次首次及最终暂存适用检查均真实exit0、27/27组通过，43/43个隔离负例通过，18/18知识源一致；最终提交再按相同口径完整复验并另留证。不是Flutter工程开发、产品取舍、PR #6合并或上线任务；旧16/16不代表整合后通过。

执行跨越2026-10-16晚间至2026-10-17（Asia/Shanghai）；官方资料实际联网核验发生在2026-10-16，未将它改填成后续文档提交日期。

## 基准、隔离与合并

- 私有仓库 `wz901943-cmyk/campus-square`；既有[PR #6](https://github.com/wz901943-cmyk/campus-square/pull/6)，分支 `docs/cr-app-001-flutter-impact`。
- 执行前GitHub实时回读：main=`428dd210df0db06ce7f272b3194b8dfb66925d88`；PR #6 HEAD=`09f32148f396d763fb0762848127c94164709c23`，Open/Draft/未合并。与交接预期一致；[PR #5](https://github.com/wz901943-cmyk/campus-square/pull/5)实际merged，合并提交即当前main，时间2026-10-16T14:09:56Z。[起点证据](evidence/reconcile/github_start.json)。
- 原PR #6分支已在旧目录检出。为不改动该工作区/refs，使用新独立目录 `D:\suyin\cr-app-001-reconcile`；本地clone实际exit128，Git shell NtCreateDirectoryObject访问被拒。未修改凭据或全局设置；新目录git init，复制本地可读Git对象，精确重建并校验GitHub签名main提交SHA，git fsck实际exit0，初始status干净。`core.autocrlf=false`。
- 普通命令 `git -c user.name=Codex -c user.email=codex@local.invalid merge --no-ff --no-commit origin/main` 实际exit1，准确产生五个预期冲突。HEAD仍为PR #6旧HEAD，MERGE_HEAD为最新main；不使用rebase、squash或强推，不修改main。
- 最终整合提交须保留有序双父：第一父 `09f32148f396d763fb0762848127c94164709c23`，第二父 `428dd210df0db06ce7f272b3194b8dfb66925d88`。普通Git Merge计算并解决索引；最终API提交沿用该结果树与双父（命令行传输有已记录限制），按expected old SHA安全快进原分支。最终SHA与完整树在提交后回读，不嵌入自身文件伪造自指SHA。

## 五个文件逐项处理

| 冲突文件 | 双方内容及处理 |
|---|---|
| CHANGELOG.md | 保留main全部M0-02批准、人验、复验记录；保留PR #6相对共同基线新增的评估日志；置顶本轮当前事实，旧日志按原时点阅读 |
| DECISION_LOG.md | 保留main的SC-01～SC-06批准追加层，同时保留PR #6的Flutter方向登记；不改原100D，不把小程序码候选替代视为批准；新当前层区分已批准方向与六APP待决 |
| PROJECT_PROGRESS.md | 保留main的M0-02交付历史及PR #6评估进度；置顶accepted/merged当前事实，旧16/16和not_reviewed明确标为原时点；CR评估自身仍待人工验收 |
| HANDOFF.md | 保留main验收/复验交接和PR #6平台评估交接；新入口指定当前任务、main/起点、待决与停止点，旧“未导入/未最终验收”不能成为当前结论 |
| CHATGPT_KNOWLEDGE_PACK.md | 冲突时仅临时保留main派生副本；不将任一分支知识包直接作为整合结果。先整合18源，再用未修改的原生成器重建UTF-8/Windows CRLF快照，核对正文、顺序及规范化SHA-256 |

[机器冲突记录](evidence/reconcile/conflict_resolution.json)保留三方SHA-256、冲突文件哈希、双父、main全字节及PR #6独有前后追加层的保留证明。四个活动文件按共同基线提取PR #6独有段，再组合main全内容与这些独有段，并附当前/历史标签；没有整份选择ours/theirs而丢弃另一方。

## 当前事实、旧记录与保护

M0-02当前accepted来自原用户明确人验事件；GitHub PR #5 merged来自本次实际API。两者不同事件，原用户确认精确时刻/永久聊天URL未知仍null；不从合并自动推断人验。SC-01～06均approved，35ID和来源、原14候选11 P1 / 3 P2 / 0 pending全部保留。业务实现not_started、业务验证not_run；M0整体未验收。

初始CR的authorization_record、repository_snapshot、source_manifest、task_record等20份证据JSON保留原字节。它们的旧not_reviewed/open值仍是真实历史，不修改成新事实；当前权威转为[evidence/reconcile/context.json](evidence/reconcile/context.json)及[本轮task_record](evidence/reconcile/task_record.json)。所有七份旧评估主文档保留原文，置顶当前整合说明并明确下方原时点范围。

[保护基准](evidence/reconcile/protection_baseline.json)覆盖最新main150文件、PR #6旧110文件、34原件及三个其他可访问工作区。main中非活动文件必须原字节保留，尤其全部M0-02、M0-00/01、五Word、原D矩阵/S来源、PRD/优先级批准层及检查脚本。旧CR20证据及逐D JSON保持原字节；Word只做字节/CRC/XML核验，不改版或渲染。活动入口有意整合，另核保留层，不用历史哈希逼迫回退当前事实。

## APP待决与新增官方依据

[当前待决台账](PENDING_DECISIONS.md)保持APP-DEC-01～06全部pending_user_approval，批准人/时间/证据null。Flutter + Dart / Android+iOS方向已确认，FastAPI、Vue 3、原业务/P级、奶油手绘UI及黄卫衣白兔保留；方向确认不批准具体登录、推送、分享替代或上线渠道。

[本次官方补充](OFFICIAL_SOURCE_UPDATE.md)记录Apple中国大陆ICP号码/元数据匹配资料，以及Google Play普通移动新应用/更新target API 36的有条件门禁；targetSdk不等于minSdk，不选择渠道、不假定延期或本产品资质满足。原15来源和失败记录保持历史，新增三项另有本轮定位/日期/适用范围。B01～B07/R08～R14及M0-00原17风险不批量关闭。

## 本次检查、失败与适配

环境：Windows / Python 3.12.3（D:\python\python.exe）/ Git 2.55.0.windows.5 / PowerShell 7.6.5。实际argv、cwd、UTC起止、stdout/stderr及退出码由本轮命令日志记录；API无OS退出码，按工具结果和原SHA核对。

- 原检查器在旧PR #6精确文件状态，本次实际16/16、exit0，见[本次旧基线复测](evidence/reconcile/legacy_premerge_validation.json)，不是复制历史结果。
- 整合后须原样再运行旧检查器并另存失败；其固定旧main、白名单和只承认初始评估状态不能替代本轮当前事实检查。旧历史输入仍须按原固定Git版本核验，不能把它们的基准常量全换成新main制造通过。
- 必要适配限于当前scope/合并谱系及新当前状态：旧15官方来源、原输入哈希、100D影响、人工未验收及性能/阶段约束继续执行；增加最新main/原CR证据保护、M0-02范围/验收、当前APP待决、官方补充及针对性负例。完整具体差异与本轮真实结果在后续结果段登记。
- 不删保护断言、不改原件、旧输出或批准范围；不把文档结构检查当业务、法律或平台实际验收。

## 本轮真实结果及检查器适配对照

[首次27组适用结果](evidence/reconcile/validation_initial.json)、[43负例](evidence/reconcile/negative_initial.json)、[旧检查器整合后失败](evidence/reconcile/legacy_after_merge_validation.json)和[本轮命令日志](evidence/reconcile/command_runs.json)均为此次真实运行，未复制历史成功结果。新旧结果分别保存；失败没有覆盖。

最终暂存文件复验在2026-10-16T16:09:56Z～16:10:39Z实际exit0，[27组结果](evidence/reconcile/validation_final_staged.json)及[43负例](evidence/reconcile/negative_final_staged.json)全部通过；随后工作区/cached/相对最新main的CRLF感知diff检查和git fsck均exit0。完整路径和原字节哈希见[变更清单](evidence/reconcile/file_changes.json)，该清单不自造自身哈希；最后提交完整树/双父与最终HEAD复验结果由PR回读交付说明和本地工具收据记录。

| 命令/对象 | 本次实际结果 |
|---|---|
| 本地`git clone --no-hardlinks --no-checkout ...` | exit128，Git shell权限错误；以隔离git init/复制对象、原SHA/fsck校验恢复，不改其他工作区 |
| 原`check_cr_app_001.py`在09f32148旧基线 | exit0，16/16；仅证明旧精确文件状态 |
| `git merge --no-ff --no-commit origin/main` | exit1，五个预期内容冲突；HEAD/MERGE_HEAD精确对应两个预定父 |
| 原检查器在整合后文件（知识已重建） | exit1，15/16；唯一失败组为旧main基准保护/白名单。它仍接受历史快照，却没有验证新当前状态，不能拿它作为本轮完整检查 |
| 原`build_chatgpt_pack.py` | exit0，未改生成器；整合18源后重建，UTF-8/Windows CRLF，原来源文本不随意裁剪尾空格 |
| 适配后的`check_cr_app_001.py --source-root D:\suyin\campus_square_v1 --output docs/reviews/CR-APP-001/evidence/reconcile/validation_initial.json --negative-output docs/reviews/CR-APP-001/evidence/reconcile/negative_initial.json` | 实际exit0，27/27组、43/43负例；后续最终轮使用不同新文件名，不覆盖此结果 |
| 100D/原S/PRD、100行迁移矩阵与200来源区间 | 通过，原选择/原P/M和来源不改，不能等同语义或业务验收 |
| 最新main及原件保护 | 141项main非活动文件、20份旧CR证据、34原件、五Word及旧审查保持字节；三个可访问其他工作区HEAD/status/逐文件哈希不变 |
| 当前状态/范围 | M0-02 accepted、PR #5 merged、六SC approved、35ID、原14候选11P1/3P2/0pending；CR人验not_reviewed、两项新授权null |
| 知识、Markdown/JSON、敏感模式、Git谱系 | 18源正文/索引/哈希通过，本地目标/锚点与来源引用通过，无敏感模式命中；合并中的双父门禁通过，最终提交还须精确双父回读 |

检查器适配限于：当前scope基准切到428dd210；旧输入清单、初始PR #5副本、旧授权/任务快照继续固定9d58836f/a6f191f6，保留原断言并标为historical；scope允许本轮新增验证辅助脚本；原“main已是HEAD祖先”在未提交Merge阶段改为精确HEAD/MERGE_HEAD双父验证，提交后必须恢复两祖先及有序双父验证。原检查16组继续执行，另加11组当前事实/保护/来源/负例检查，不以删断言取得绿色。

43负例包括原M0-02的22项，另21项覆盖人验/merged/SC/REQ/P级回退、APP和SC-04自批、擅选渠道、伪造人验人/合并或后续授权、伪造业务测试、PR改Ready、风险被关闭、旧历史覆盖当前入口、把官方要求误作项目资格、混淆Play新/旧应用门槛、target/minSdk混淆，以及内存模拟受保护main文件和原件字节变化。全部在深拷贝或特定Path读取的内存替身中进行，没有写坏真实来源或制造真实业务数据。

本轮完整文件变化、导入main的文件与CR独有/本轮新增文件分开登记；本报告/活动状态更新后重新生成知识与18源清单，再执行最终暂存复验。提交后用精确最终HEAD再执行同一27组/43负例，将新输出保存在本地工具目录并在PR说明记录，避免改写已提交证据或伪造自指SHA。远端完整树须与本地验证暂存树相等，完整PR路径清单须与本地相对当前main的diff相同。

## 未执行与停止点

未创建Flutter工程/业务代码，未安装SDK、运行Flutter/原生构建、真机/Profile、登录/推送/分享联调、业务六层测试、数据库迁移、云资源/采购、签名/提审/备案提交、部署或发布。未替换ChatGPT附件，外链不是全量联网探测。原D:/Projects/campus-square历史访问限制保留，本轮不扩展诊断或宣称其前后一致。

本轮只允许将main整合进PR #6原分支；PR #6自身人工验收not_reviewed，保持Open/Draft/未合并。完成真实报告和分支交付后立即停止，由用户最终人工审查；不启动M0-03或M1及以后。
