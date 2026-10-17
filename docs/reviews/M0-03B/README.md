# M0-03B｜页面、字段、组件与异常状态文字规范

本轮补齐35个文档页/页面族（含11个表单变体）、16个组件、17个动作、30个通用状态、8类角色的文字规范。38张原图和M0-03A的19组状态全部有对应；13项原发现逐项说明已补文字及剩余边界，未擅自关闭。

## 当前事实与授权

- 用户先要求“你能不能帮我补齐”，再明确“你要是审查完觉得没问题就替我合并了”。授权限本次M0-03B文档、常规助手审查及审查/检查通过后的PR合并；不扩展为产品决策、完整M0-03完成或后续开发授权。
- PR #14已由助手复验13/13并在新增明确授权下合并；合并提交暨本轮实际main基准：`41a9c6fec5ac2f050f4a5779e4da5557c0ccc05c`。本分支`docs/m0-03b-ui-state-spec`从该main创建当前工作，不再依赖未合并分支。
- 本轮先创建Draft PR；检查和助手文档审查通过后，按授权转Ready并以预期HEAD执行普通Merge。只通过GitHub PR合并更新main，不直接推送main、不强推。最终合并事实以GitHub回读为准；下述记录的基准不能冒充未来合并提交。
- 助手审查与独立人工验收分开：不创建伪造APPROVE review、不冒充独立reviewer，原两次归档及人工验收保持not_reviewed。本轮机器/人工状态见[任务记录](evidence/task_record.json)和[助手审查记录](evidence/review_record.json)。

## 规范入口

1. [页面、组件与动作](../../design/M0_03B_PAGE_AND_COMPONENT_SPEC.md)：入口/返回、逐页内容/角色、组件输入和状态、动作前置及成功/失败事实。
2. [七类及子场景字段表](../../design/M0_03B_FORM_FIELD_SPEC.md)：公共字段、11个表单变体、校验/提交/编辑与10项未冻结参数交接。
3. [状态与角色](../../design/M0_03B_STATE_AND_ROLE_SPEC.md)：30个状态、8类角色、隐私/重试/审核/生命周期与关键场景走查步骤。
4. [主题、布局与可访问性](../../design/M0_03B_THEME_ACCESSIBILITY_SPEC.md)：语义token、浅深主题、真实尺寸/字体/安全区/读屏/动效规则、旧候选色数学对比度及素材/平台边界。
5. [原13项发现的本轮处置](FINDING_DISPOSITIONS.md)、[机器规范台账](evidence/spec_register.json)、[真实验证结果](evidence/validation_results.json)。

## 保留与限制

36张批量图仍全部user_confirmed_final；原首页/三联图2张及其not_reviewed详细视觉验收保持，共38张。图片、原索引/来源清单、产品决策、旧UI三规范和M0-03A历史证据不改写。合并文档不批准新标题规则/标签字典/多人容量/数值参数/平台方案或素材许可，也不代表Flutter实现、安全/业务/真机验收或上架资格。

APP-DEC-01～06仍pending_user_approval，14项风险仍open，SC-04替代未批。P0/P1和P2及残余项保留；35个既有子REQ不是V1全部功能分母。完整M0-03尚未完成，M0-04、Flutter/HarmonyOS、迁移/部署均未启动。

## 复核

```powershell
python -X utf8 scripts/check_knowledge.py
python -X utf8 docs/reviews/M0-03B/evidence/validate.py --output "$env:TEMP/campus-square-m0-03b-check.json"
```

检查器只向指定输出写报告；不覆盖旧M0结果。图片与源ZIP、原文/范围、18源知识包、Markdown/JSON/来源片段、页面/字段/组件/状态/角色/图片双向索引、旧配色计算和待决门禁分别核验。没有源ZIP时明确not_run，不能宣称全项通过。最终提交和合并提交复验报告单独保存在仓库外，避免将未来SHA倒写到提交中。

本次授权合并完成后停止，不自动开始M0-04或开发。合并后的最新HEAD以本任务最终交付报告/GitHub为准，文档内“待检查/待合并”只描述生成时点。
