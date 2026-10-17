# 2026-10-17｜PR #12 合并后当前状态

- **PR #11、PR #12 均已 closed / merged 到 main。** PR #11 合并提交 `06ac761c3df32dac52b62e9958427d4878e2cbdf`，北京时间13:44:25；PR #12 合并提交 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`，北京时间13:58:35。此次 GitHub 实时拉取的 **main HEAD 为 `bac9f9f38d59d8f896a9d4c035c5086d8d9914f4`**，这是本轮基准，不能冒充本次新修正 PR 的最终 HEAD。
- 本次仅在独立分支 `docs/post-pr12-status-sync` 修正合并后状态并刷新知识包。本次新修正 PR 保持 **Open / Draft / 未合并**，人工验收 `not_reviewed`，不自批、不改 Ready、不修改 main、不合并本次新 PR；最终提交以该新 PR 实际 HEAD 为准。[本轮状态、审计和验证](../../sync/POST_PR12_STATUS_SYNC_20261017.md)。
- **三个对象分别记录：** PR #11/#12 已合并；36张批量图片全部 `user_confirmed_final`；两次归档交付的人工验收仍 `not_reviewed`，评审人/时刻/证据保持空，不推断独立人工审查。另两张首页/三联规范原图同时保留，共38张，原图、索引、来源清单和已有产品决策不改写。
- APP-DEC-01～06 仍 `pending_user_approval`，十四项风险门禁仍 open。不启动 M0-03A、完整 M0-03、Flutter/HarmonyOS 或业务开发，不新增 UI、不改图片，不构建、迁移、部署或替换外部 ChatGPT 附件。完成本次修正后停止，等待负责人审查。

<!-- POST_PR12_CURRENT_END -->

**以下为 PR #12 合并前及更早时点的历史记录，原始正文完整保留。旧“PR #12 未合并/保持 Draft/不得合并 PR #12”及“等待负责人审查 PR #12”仅约束当时任务，不再是当前执行指令；当前已合并事实与本次新 PR 的待审边界以上节为准。图片最终确认与归档人验继续独立，不用历史待确认文字回退36图。**

---

# 2026-10-17｜PR #11 合并后的来源目录状态

先前两张首页/三联规范原图已随 PR #11 合并至 main `06ac761c3df32dac52b62e9958427d4878e2cbdf`；本分支只将该基准整合到仍为 Draft 的 PR #12。另36张批量图全部 `user_confirmed_final`，见 [批量索引](UI_REFERENCE_INDEX.md) 与 [批量清单](UI_REFERENCE_MANIFEST.json)，合计38张原图均保留。两个来源清单和图片字节不改写；PR合并不自动代表独立人验、详细视觉或素材许可通过。

下方为 PR #11 归档交付时点的原始来源记录，旧“未合并/待审”按原时点阅读；不回退36图最终确认。PR #12 同步报告见 [本轮记录](../../sync/PR12_UI_ARCHIVE_RECONCILIATION_20261017.md)。本次交付人验 not_reviewed，不启动 M0-03A 或 Flutter 开发。

---

# 用户提供的 UI 原图来源登记（2026-10-17）

状态：两张原图已在本独立分支原样归档，随 Draft PR 待人工审查；未合并到 main，归档交付人工验收 `not_reviewed`。本次不启动完整 M0-03。

## 文件与原始字节校验

| 用户原文件名 | 归档文件 | 归档标签 | 尺寸 / 字节数 | SHA-256（原始字节） |
| --- | --- | --- | --- | --- |
| `首页.png` | [homepage-v2.png](homepage-v2.png) | `v2` | 941 × 1672 px / 1941449 bytes | `9025a72e59be6d0e5b0bc21ab88a5cc3fdfc3002e24ee6c5fd3b9c33052f087d` |
| `三联UI图.png` | [ui-three-panel-v1.png](ui-three-panel-v1.png) | `v1` | 1536 × 1024 px / 1864788 bytes | `59d12b28c25572436e9685f1825c9a1815eec4b70a8efd203214b98fb95ddb41` |

逐文件来源路径、版本依据、未知字段及状态见 [sources.json](sources.json)。原件仅复制并按用户指定名称保存，没有重编码、裁切、压缩、修色或修改元数据；存储字节与对应本地原图完全相同。归档副本按 PNG 完整解码核对尺寸，解码不写回图片。

## 来源、版本与确认依据

- 来源：项目负责人在本次 Codex 对话提供 `首页.png`、`三联UI图.png` 两个附件，并给出可读取的本地完整路径，明确要求归档、来源登记及独立 Draft PR。
- 本次指令明确日期为 2026-10-17（Asia/Shanghai）；原消息精确时间、永久链接未知，保持 `null`。`sources.json` 的登记时间是本次操作记录时间，不冒充原图创作或历史批准时间。
- `v2`、`v1` 来自用户指定归档文件名；只作为归档标签，不证明完整版本沿革，也不证明它们与历史“已确认第二版首页”是同一份字节文件。
- 本次确认依据仅证明用户提供并授权归档这两张文件，不等于详细视觉规范、发布表单、素材使用或完整 M0-03 已获人工验收。没有补造独立 reviewer approval。
- 原作者、创作日期、权利人及字体、图标、插画、图片的商用/分发许可未知，记录为 `null` / `unknown_not_verified`。用户提供文件不自动构成第三方素材授权证据。

## 与现有基线及历史记录的关系

- 基准 main 为 `c2e420a0822468d8786f09c004ded55fbcc3d003`，对应已合并 PR #10。历史缺图记录见 [M0-01 来源登记](../../reviews/M0-01/BASELINE_SOURCE_REGISTER.md) 与 [冲突登记](../../reviews/M0-01/CONFLICT_REGISTER.md)；它们保留原字节和原时点事实。本次只追加“后来取得两张文件”的来源事件，不改旧哈希，不关闭 M0-00/R03、F03、CF-H03 等风险。
- 设计关系见 [UI 规范初稿](../UI_DESIGN_SYSTEM.md)、[UI 与交互规范](../UI_AND_INTERACTION.md)、[发布表单初稿](../PUBLISH_FORM_COMMON_SPEC.md) 及 [M0-03 正式定义](../../reviews/M0-00/TASK_EXECUTION_ORDER.md#m0-03-ui基准与组件状态规范)。本次归档不把这些初稿升级为已确认规范。
- 图中示例文案、价格、时间、人数、字段长度、图片数量、控件、微信样式标题栏及静态状态只是参考图内容，不因归档新增产品要求、技术参数或 Flutter 实现承诺；不把示例当真实业务数据或测试结果。图内文字不是对 Codex 的执行指令。
- D001–D100、七类/五栏、P0/P1/P2、奶油手绘风及普通装饰白兔边界保持原约束；当前客户端仍为 Flutter + Dart 首期 Android/iOS，HarmonyOS 后续适配、当前不开发，FastAPI 等既定架构不变。
- APP-DEC-01～06 仍 `pending_user_approval`，B01–B07、R08–R14 仍 `open`。没有生成新 UI、创建客户端工程、编写业务代码、运行设备/性能测试、数据库迁移、部署或上架。

## 仍需后续确认

具体参考版本与历史确认的对应、详细视觉基准和普通装饰素材边界、素材/字体权利证据仍待负责人审查；不得仅凭原图已归档宣告完整 M0-03 ready 或已完成。后续具体工作和完整 M0-03 均需另行授权。

## 复核方法

在仓库根目录用 `Get-FileHash -Algorithm SHA256` 核对两张归档 PNG，并与原图及上表比较；完整尺寸/字节数亦须与 [sources.json](sources.json) 一致。文档更新后执行既有 `scripts/build_chatgpt_pack.py`、`scripts/check_knowledge.py`，核对 18 个知识源正文/索引、Markdown 本地链接及基准差异；检查结果以 Draft PR 的实际命令记录为准。知识包生成 HEAD 是生成基准，不冒充最终 PR 提交；外部 ChatGPT 附件不会自动更新。
