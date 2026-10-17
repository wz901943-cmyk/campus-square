# PR #8 后全局状态一致性审查

日期：2026-10-17（Asia/Shanghai）；独立分支 `docs/post-pr8-state-consistency`。本次仅治理文档审查、必要修复、知识包生成和验证；新 Draft PR 待负责人审查，不批准/合并/改 Ready，不启动 M0-03。它不是新 CR、迁移重评或客户端开发。

## 核实的当前事实与来源

本轮 main HEAD：`16c060f7b626d6d8a78d030742943c9a9ed145a4`，与负责人给出的上轮交接预期一致，无偏差。

| PR | GitHub实际状态 | Merge commit |
|---|---|---|
| #5 | merged；M0-02 accepted | `428dd210df0db06ce7f272b3194b8dfb66925d88` |
| #6 | merged；迁移影响评估已获负责人接受 | `b11817290ed7d665cea0a676fcaca0a29582a9de` |
| #7 | merged | `7f732908a1e54cba6c7bb08c8bd803f2a672b2f3` |
| #8 | merged | `16c060f7b626d6d8a78d030742943c9a9ed145a4` |

真实回读来源见[GitHub起点](evidence/post_pr8_audit/github_start.json)及[当前状态](evidence/post_pr8_audit/current_state.json)。负责人本次目标文件明确确认评估 accepted/PR #6 合并授权，已合并的[PR #7状态记录](https://github.com/wz901943-cmyk/campus-square/blob/16c060f7b626d6d8a78d030742943c9a9ed145a4/docs/reviews/CR-APP-001/POST_MERGE_STATUS_SYNC.md)也有登记；原批准消息精确时刻和永久链接未知，不补造。PR #6 原生 reviews 回读为空；作者不能自批的 HTTP 422 为上述历史记录所载，本轮未重试 Approve，不声称独立 reviewer approval。

当前技术方向为 Flutter + Dart / Android 与 iOS 首期；HarmonyOS 为后续第三客户端适配目标，当前不开发。FastAPI/Vue 3/数据库、奶油手绘UI、黄色卫衣白兔局部插画、七分类/五栏、匿名P0和原产品边界不变，不把局部插画扩为专属吉祥物功能。

## 全仓逐条命中与处理

使用仓库真实 `rg --json` 扫描文本（包括知识包、原始需求、旧审计证据和脚本），每个匹配行均定位到基准main的文件/行号/整行SHA-256；同一行多个词合并成一条。二进制Word不作文本替换，原字节保护。[逐条分类](evidence/post_pr8_audit/search_hits.json)：最终共 **963** 条，A **148**、B **179**、C **527**、D **109**。初次845条发现清单保留在本地；后续在逐字节Git基准快照上补扫PR6_state/PR6_draft/PR6_merged等JSON字段，新增命中均逐条分类。本轮审查产物新增后不混入这份固定输入扫描；最终活动状态另单独核验。

| 分类 | 发现与处理 |
|---|---|
| A 当前权威状态 | 活动入口把已合并PR #7的后续同步任务写为待审；待决台账仍将PR #7 SHA称当前main；CR README/架构/矩阵/风险/性能/阶段/APP-DEC-07/合并后状态记录仍有未合并或评估未接受的当前措辞。逐文件追加真实当前层并划定旧状态，不改评估内容；两个Codex启动提示直接改正小程序实施基线；项目指令补全三PR事实。知识包实际重建 |
| B 历史时点记录 | 原Open/Draft/not_reviewed、旧main、旧PR #5输入、旧阶段进度和原矩阵的设计选择均按其原时点保留；当前层明确历史边界，不全仓替换 |
| C 受保护原件/冻结/审计 | D001–D100、SC与35REQ、旧机器JSON、来源清单、Word、M0历史记录、原技术/数据库设计及旧验证/整合/官方来源报告不改。原 `VALIDATION_REPORT.md`、`RECONCILE_REPORT.md`、`HARMONYOS_VALIDATION.md` 均为当时验证事件，不是当前接受/PR状态来源；其旧结论不回填 |
| D 无关或已正确 | 正确的合并事实、稳定约束、其他模板和原检查器中绑定旧版本的断言不修改；不把新PR的真实待审状态误当PR #6/#7/#8待审 |

## 修改范围与保护

八份根活动管理文件（AGENTS、PROJECT_CONTEXT、PROJECT_PROGRESS、HANDOFF、DECISION_LOG、CHANGELOG、README、SYNC_POLICY）仅追加当前事实/历史阅读规则；DECISION_LOG没有新产品决定。CR下九份活动文档同样只追加状态，原正文/矩阵/APP-DEC-07内容原字节保留。CHATGPT_PROJECT_INSTRUCTIONS只补全当前状态；两个Codex模板只纠正实施方向/授权边界。CHATGPT_KNOWLEDGE_PACK为原脚本派生输出；新审查报告与本轮独立证据提供可追踪依据。完整允许范围及205份基准文件SHA见[保护基线](evidence/post_pr8_audit/protection_baseline.json)。不改已有脚本、生成器或历史机器证据。

SC-01～06 approved、35稳定REQ和原14候选11P1/3P2/0pending保留；APP-DEC-01～06全部pending_user_approval，批准字段null；SC-04替代未批准、未选渠道，14门禁全部open。原17项M0-00风险也不关闭。客户/业务/设备/性能/上线测试均未运行，本次文档质量不代表这些通过。

## 知识包与验证

初测实际调用现有 `check_m0_01.check_knowledge_pack`，因6个活动源的正文/哈希过期而失败，12条差异保留在[初测失败](evidence/post_pr8_audit/initial_knowledge_failure.json)。本轮已使用原 `python scripts/build_chatgpt_pack.py` 成功重建，并运行 `python scripts/check_knowledge.py` 及18源正文/索引/哈希校验；旧覆盖层未被当作重建。生成HEAD只表示生成时检出基准，不冒充本PR最终提交；冻结源/旧记录仍按原始角色内嵌，历史知识包保留在Git历史。

最终实际命令、退出码、失败、未执行/不适用项见[命令记录](evidence/post_pr8_audit/command_runs.json)和[检查结果](evidence/post_pr8_audit/validation_results.json)。适用验证实际25/25组通过；补全JSON字段搜索范围后执行最终同口径复验，最终状态以机器结果为准。命令包括 python docs/reviews/CR-APP-001/evidence/post_pr8_audit/validation_driver.py、原知识生成/结构脚本、Git空白检查和fsck，实际退出码逐项保留。9组来源/历史/知识/敏感检查、6组现有CR检查函数、3组M0-02范围门禁、7组本轮全文件/状态/分类/元数据/JSON/谱系检查分别记录，不能把25组文档验证称作业务测试。

原CR整合检查器的精确分支、HEAD双父、旧当前状态和源哈希索引是原reconcile交付语境；本轮不重做该任务、不改检查器或旧结果。复用其不依赖旧当前状态的真实文档检查函数，另核验本轮main/PR状态与全文件保护；不把旧not_reviewed断言当现在未接受的证据。相关数据和来源检查仍执行，不降低原有保护标准。

提交后可用 `python docs/reviews/CR-APP-001/evidence/post_pr8_audit/validation_driver.py --verify-only` 在相同Windows/原始来源环境复核已记录的版本；该模式不重建已提交快照、不覆盖已提交证据，结果另写仓库外本地目录。它是固定基准的离线复验，最新GitHub状态仍须单独回读。普通生成模式拒绝覆盖已经提交的本轮证据。

环境准备复用了只读本地Git对象并从已连接GitHub导入5个新提交/3棵树/12个文本blob，每项按Git SHA校验，保留完整历史，独立目录git fsck通过。一次工具blob响应被误当JSON解析失败（响应实际已解码为文本），修正读取方式后12/12对象原SHA匹配；一次PowerShell对rg路径通配符的调用失败，改用rg的 `-g '*.md'` 后完成全仓扫描。补扫时另有一次默认rg引擎不支持前瞻正则而失败（收集脚本exit1），改为等价的受支持字符匹配后在同一固定Git快照上完整成功。三项为工具/检索调用失败，不是业务测试或本项目文件修复，原始工作区未写入。

## 未解决事项与停止点

首次创建远端提交被自动审批拒绝，理由是它仍按上一轮“仅PR #6最小澄清、禁止新PR”的限制判断，未将目标文件视作远端写入授权。项目负责人随后在当前聊天的明确授权问题中回复“授权提交并创建新 Draft PR”，授权本轮30文件提交至独立分支并创建一个以main为目标的新Draft PR，替代该旧范围限制。原拒绝和授权范围另记入本轮命令/状态证据；没有绕过拒绝。此授权不包括合并、Ready、人工验收、M0-03或客户端开发。

全部六项APP待决、SC-04替代、主体/渠道/备案/匿名审查/删除留存/推送SDK/预算设备与Mac资源等继承风险继续保留；本次不研究或批准实施选择。旧检查器的版本局限保留，不为绿色改写；旧知识快照只在Git中保留，不重写已冻结证据。ChatGPT附件不自动上传。

新PR只承载本轮治理修复，未获合并或Ready授权，当前任务人工验收not_reviewed（评审人/时刻/证据null）；完成Draft PR与远端main/HEAD/文件清单复验后立即停止，等待负责人审查。后续任务必须另行明确授权。
