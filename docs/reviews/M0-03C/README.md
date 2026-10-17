# M0-03C｜视觉参数、产品规则收敛与素材核对

本轮形成两主题各18个颜色角色、23项具体视觉参数候选，覆盖M0-03B的16组件/30状态，32组指定配色已真实计算。负责人另已明确批准UIC-P01～03三项产品规则。现有素材完成只读盘点，许可缺口及完整M0-03未退出状态明确保留。

## 授权与工程事实

- 用户“帮我继续做吧”授权本次M0-03C；延续“你要是审查完觉得没问题就替我合并了”的常规文档审查/合并授权。产品规则不从该泛化授权推断，另有本轮对具体三项方案的明确答复“批准上述三项方案”。
- GitHub实际main基准：`edff736d212379f7b393d31a4b228a8b593e408d`，即PR #15合并提交；分支`docs/m0-03c-ui-closure`。先Draft PR，文档审查和适用检查无阻断后转Ready并以预期HEAD普通Merge，不直接推送main/强推。
- 助手审查、三项产品批准、具体视觉验收、归档人验、阶段验收分别登记；不创建伪造独立APPROVE review。审查/合并后的实际HEAD以GitHub和最终交付为准，文档不预填未来SHA。

## 交付入口

1. [两主题视觉参数候选](../../design/M0_03C_VISUAL_PARAMETER_CANDIDATES.md)、[机器值](evidence/visual_parameters.json)、[真实配色计算](evidence/contrast_results.json)。数值可复核，仍为candidate_not_frozen；未获新视觉批准，不改原图。
2. [三项产品规则与影响分析](PRODUCT_DECISION_PROPOSALS.md)、[负责人批准](evidence/product_approval.json)、[原提案字节封存](evidence/product_proposal_before_approval.txt)。标题、固定话题、人数规则已approved；长度/资格/API/取消数据合同按后续任务细化。
3. [素材来源盘点](ASSET_SOURCE_AUDIT.md)、[台账](evidence/asset_inventory.json)：38原图保留，指定目录0/36/5文件核查；无独立可复用字体/图标/插画及许可凭据，不导入未匹配文件。
4. [阶段退出核对](STAGE_EXIT_REPORT.md)、[机器记录](evidence/stage_exit.json)：具体视觉验收和素材许可条件未满足，完整M0-03仍not_completed/not_accepted。
5. [实际验证报告](evidence/validation_results.json)、[助手审查记录](evidence/review_record.json)、[任务授权记录](evidence/task_record.json)。

## 保留与未运行

36图仍user_confirmed_final，另2原图及not_reviewed详细视觉验收保留；两个归档交付人工验收not_reviewed。旧图、索引/来源、原D/SC产品决定、M0-03A/B证据/规范不改写。本轮仅在DECISION_LOG新增明确获批的UIC-P01～03覆盖层，旧待决按历史保留。

APP-DEC-01～06仍pending_user_approval，14风险open；三项批准不包含APP选择/素材许可/视觉候选/完整阶段验收或开发。M0-04、Flutter/HarmonyOS、业务/安全/真机/性能、迁移/部署均未启动或未运行。候选纯色数学结果不证明渐变、真实字体/组件或无障碍合规。外部ChatGPT附件未替换。

## 复核

```powershell
python -X utf8 scripts/check_knowledge.py
python -X utf8 docs/reviews/M0-03C/evidence/validate.py --output "$env:TEMP/campus-square-m0-03c-check.json"
```

检查器仅写显式输出；缺源ZIP/指定本地原件时对应源一致性记not_run，不能宣称全项通过。适用原纯检查函数、18源快照、索引/哈希、原图/ZIP、产品批准/提案、候选参数/状态/组件、数学计算、素材真实扫描和阶段门禁分别核验。最终分支HEAD和合并main复验另存仓库外，历史报告不覆盖。

完成本轮文档审查和已授权合并后停止，不自动进入下一阶段。缺失许可不阻止如实提交盘点文档，但阻止把素材或完整M0-03标记已满足。
