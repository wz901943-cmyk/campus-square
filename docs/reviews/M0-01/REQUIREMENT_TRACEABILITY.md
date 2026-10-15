# M0-01 需求与证据追踪登记

设计基线：V1.0；Git输入提交：`ddd80c01f4442d820593e961e6999f77894e0aad`。本文件及[机器可读登记](evidence/requirement_traceability.json)属于本次M0-01文档交付，人工验收为`not_reviewed`。原D001–D100设计决定的`design_confirmed`状态与本次登记验收分开记录。

## 1. 范围与来源

本次完整核对决策矩阵100行、来源证据100个D段及PRD末尾100行索引；直接读取TASK_BACKLOG、PRIORITY_SCOPE和M0-00任务顺序。矩阵、SOURCE_EVIDENCE、PRD与此前完整阅读版本的SHA-256一致。原始消息、历史校名和编号歧义均保留。逐项选择结果100/100一致；这只证明来源记录、矩阵与PRD索引字母及已记录编号语境的对应，不证明需求没有语义冲突、首版子范围已批准或业务已实现。

- [DECISION_MATRIX](../../requirements/DECISION_MATRIX.md)：优先级、阶段与首版边界照录，不把混合P级拆成新承诺。
- [SOURCE_EVIDENCE](../../requirements/SOURCE_EVIDENCE.md)：登记各段行范围及问/答/助手确认消息ID；助手确认不替代用户决定。
- [PRD](../../PRD.md)：`prd_line`指100项决定索引的对应行，不能据此推断全文语义已无冲突。
- [TASK_BACKLOG](../../tasks/TASK_BACKLOG.md)、[PRIORITY_SCOPE](../../requirements/PRIORITY_SCOPE.md)：现有粗任务和首版/后续规则。
- [M0-00任务顺序](../M0-00/TASK_EXECUTION_ORDER.md)：细化任务的历史建议来源；M0-01本次授权不等于其余任务获准启动。
- [冲突登记](CONFLICT_REGISTER.md)、[状态字段规则](STATUS_RECORD_RULES.md)记录未决与状态；来源版本/哈希另见本次输入索引及证据文件。

## 2. 稳定子REQ命名与追踪链

采用`REQ-Dxxx-nn`：Dxxx须为既有D001–D100，nn在该D下从01起分配；ID不随排序重编号，撤回后保留原记录且不复用。每个实际子REQ必须有父D、来源、范围状态、P/M、任务、交付物、实现/验证证据及人工验收字段。一个D可有多个子REQ；跨D约束可记录关联D，但须有明确主父D及依据。

仓库现有文档未发现已实例化的子REQ。本次不创建子需求，JSON顶层`child_requirements: []`且100项`child_req_ids: []`。命名规则不批准M0-02首版细粒度取舍；评价信用、完整评论、私信图片、分享产物和主页/反馈子范围继续保留待核对状态。

追踪链为：原始消息及版本/哈希 → D → 子REQ（实际建立后）→ 任务 → 交付物 → 实现证据 → 验证证据 → 人工验收。未来增加子REQ必须能回溯现有D；不能用新编号引入第101项设计，也不能以文档、PR合并、结构检查代替业务或阶段人工验收。

## 3. 字段与映射性质

`source_evidence`的`message_ids`依次区分问题、用户回答、助手确认；`matrix_line`、`prd_line`均为本输入提交的1基行号。`priority`和`milestone`逐字复制矩阵，P1/P2、P0实施等原文保持不变。`deliverables`仅把矩阵的文档简称映射到真实现有文档路径，明确标注为设计文档；它们不是代码交付或验证证据。

`related_tasks`只收录源文件显式D引用：`existing_backlog_explicit_design_reference`为TASK_BACKLOG设计列已有引用；`m0_00_review_task_design_reference_not_implementation_authorization`为M0-00任务“依据/性质”中的引用。二者都不是外部Issue、子范围批准或实现完成。P2路线名虽存在，没有逐D绑定时不伪造已有映射。表中“原”与“审”分别表示上述两种性质。

100项实现与业务验证证据均为空，实现`not_started`、业务验证`not_run`；Issue/PR/负责人及未提供的验收人/时间为null。`human_acceptance.product_design`只标明原产品设计选择已记录，并保留未知批准身份/时间；`human_acceptance.m0_01`全部`not_reviewed`。本次选择对照结果单独放在`choice_comparison`，不填进业务验证证据。

上述逐D的Issue/PR字段属于未来实现证据，当前保持空；本次登记自身的真实[PR #4](https://github.com/wz901943-cmyk/campus-square/pull/4)另见[任务记录](evidence/task_record.json)及[创建后回读](evidence/pr_handoff.json)，不把文档PR记为100项业务实现。

## 4. 原选择逐项对照与任务登记

下表每行“对照”按矩阵/来源所记选择/PRD索引排列。D001的A是原自然语言与所选方案的已记录语义映射；D029原题号误写但选择C，D028仍A；D097以上下文归题号；D100重复确认仍是一个决定。完整用户回答与消息UUID见JSON。

| 决策 | 对照 | 来源段/矩阵/PRD | 原优先级 | 原阶段 | 真实文档任务引用 |
| --- | --- | --- | --- | --- | --- |
| D001 | A/A/A | [来源L12–36](../../requirements/SOURCE_EVIDENCE.md#L12) / [矩阵L11](../../requirements/DECISION_MATRIX.md#L11) / [PRD L136](../../PRD.md#L136) | P1 | M0/M2 | 空；未有显式引用 |
| D002 | C/C/C | [来源L40–65](../../requirements/SOURCE_EVIDENCE.md#L40) / [矩阵L12](../../requirements/DECISION_MATRIX.md#L12) / [PRD L137](../../PRD.md#L137) | P1 | M3 | M3-CHAT(原) |
| D003 | A/A/A | [来源L69–104](../../requirements/SOURCE_EVIDENCE.md#L69) / [矩阵L13](../../requirements/DECISION_MATRIX.md#L13) / [PRD L138](../../PRD.md#L138) | P1 | M0/M1 | 空；未有显式引用 |
| D004 | B/B/B | [来源L108–141](../../requirements/SOURCE_EVIDENCE.md#L108) / [矩阵L14](../../requirements/DECISION_MATRIX.md#L14) / [PRD L139](../../PRD.md#L139) | P0/P1 | M1 | M1-SESSION(原)、M0-05(审) |
| D005 | A/A/A | [来源L145–183](../../requirements/SOURCE_EVIDENCE.md#L145) / [矩阵L15](../../requirements/DECISION_MATRIX.md#L15) / [PRD L140](../../PRD.md#L140) | P1 | M2 | M2-FEED(原) |
| D006 | C/C/C | [来源L187–228](../../requirements/SOURCE_EVIDENCE.md#L187) / [矩阵L16](../../requirements/DECISION_MATRIX.md#L16) / [PRD L141](../../PRD.md#L141) | P1 | M2 | M2-FEED(原) |
| D007 | C/C/C | [来源L232–270](../../requirements/SOURCE_EVIDENCE.md#L232) / [矩阵L17](../../requirements/DECISION_MATRIX.md#L17) / [PRD L142](../../PRD.md#L142) | P1 | M2 | M2-POST(原)、M0-06(审) |
| D008 | C/C/C | [来源L274–311](../../requirements/SOURCE_EVIDENCE.md#L274) / [矩阵L18](../../requirements/DECISION_MATRIX.md#L18) / [PRD L143](../../PRD.md#L143) | P1 | M2 | M2-FEED(原) |
| D009 | C/C/C | [来源L315–348](../../requirements/SOURCE_EVIDENCE.md#L315) / [矩阵L19](../../requirements/DECISION_MATRIX.md#L19) / [PRD L144](../../PRD.md#L144) | P0/P1 | M3 | M3-NOTIFY(原) |
| D010 | D/D/D | [来源L352–385](../../requirements/SOURCE_EVIDENCE.md#L352) / [矩阵L20](../../requirements/DECISION_MATRIX.md#L20) / [PRD L145](../../PRD.md#L145) | P0/P1 | M1 | M1-VERIFY(原)、M0-05(审) |
| D011 | B/B/B | [来源L389–431](../../requirements/SOURCE_EVIDENCE.md#L389) / [矩阵L21](../../requirements/DECISION_MATRIX.md#L21) / [PRD L146](../../PRD.md#L146) | P0/P1 | M1–M3 | M0-CONTRACT(原)、M2-POST(原)、M0-05(审)、M0-06(审) |
| D012 | C/C/C | [来源L435–495](../../requirements/SOURCE_EVIDENCE.md#L435) / [矩阵L22](../../requirements/DECISION_MATRIX.md#L22) / [PRD L147](../../PRD.md#L147) | P0 | M2/M4 | M2-MOD(原)、M0-06(审)、M0-10(审) |
| D013 | B/B/B | [来源L499–537](../../requirements/SOURCE_EVIDENCE.md#L499) / [矩阵L23](../../requirements/DECISION_MATRIX.md#L23) / [PRD L148](../../PRD.md#L148) | P0/P1 | M2/M4 | M2-RESPONSE(原)、M0-06(审)、M0-08(审) |
| D014 | C/C/C | [来源L541–599](../../requirements/SOURCE_EVIDENCE.md#L541) / [矩阵L24](../../requirements/DECISION_MATRIX.md#L24) / [PRD L149](../../PRD.md#L149) | P1/P2 | M0/M4/后续 | M0-02(审)、M0-08(审) |
| D015 | D/D/D | [来源L603–648](../../requirements/SOURCE_EVIDENCE.md#L603) / [矩阵L25](../../requirements/DECISION_MATRIX.md#L25) / [PRD L150](../../PRD.md#L150) | P1 | M3 | M3-SOCIAL(原) |
| D016 | D/D/D | [来源L652–698](../../requirements/SOURCE_EVIDENCE.md#L652) / [矩阵L26](../../requirements/DECISION_MATRIX.md#L26) / [PRD L151](../../PRD.md#L151) | P1/P2 | M3/后续 | M3-SOCIAL(原) |
| D017 | D/D/D | [来源L702–745](../../requirements/SOURCE_EVIDENCE.md#L702) / [矩阵L27](../../requirements/DECISION_MATRIX.md#L27) / [PRD L152](../../PRD.md#L152) | P0/P1/P2 | M3/后续 | M0-CONTRACT(原)、M3-CHAT(原)、M0-02(审)、M0-05(审)、M0-06(审) |
| D018 | C/C/C | [来源L749–790](../../requirements/SOURCE_EVIDENCE.md#L749) / [矩阵L28](../../requirements/DECISION_MATRIX.md#L28) / [PRD L153](../../PRD.md#L153) | P1 | M2 | M2-FEED(原) |
| D019 | C/C/C | [来源L794–838](../../requirements/SOURCE_EVIDENCE.md#L794) / [矩阵L29](../../requirements/DECISION_MATRIX.md#L29) / [PRD L154](../../PRD.md#L154) | P0/P1/P2 | M1/M4/后续 | M1-ADMIN(原)、M4-GOV(原) |
| D020 | B/B/B | [来源L842–886](../../requirements/SOURCE_EVIDENCE.md#L842) / [矩阵L30](../../requirements/DECISION_MATRIX.md#L30) / [PRD L155](../../PRD.md#L155) | P1 | M2/M6 | M0-02(审)、M0-10(审) |
| D021 | A/A/A | [来源L890–931](../../requirements/SOURCE_EVIDENCE.md#L890) / [矩阵L31](../../requirements/DECISION_MATRIX.md#L31) / [PRD L156](../../PRD.md#L156) | P1 | M0/M6 | 空；未有显式引用 |
| D022 | B/B/B | [来源L935–981](../../requirements/SOURCE_EVIDENCE.md#L935) / [矩阵L32](../../requirements/DECISION_MATRIX.md#L32) / [PRD L157](../../PRD.md#L157) | P1 | M2 | 空；未有显式引用 |
| D023 | D/D/D | [来源L985–1023](../../requirements/SOURCE_EVIDENCE.md#L985) / [矩阵L33](../../requirements/DECISION_MATRIX.md#L33) / [PRD L158](../../PRD.md#L158) | P1/P2 | M2/后续 | M2-POST(原) |
| D024 | C/C/C | [来源L1027–1070](../../requirements/SOURCE_EVIDENCE.md#L1027) / [矩阵L34](../../requirements/DECISION_MATRIX.md#L34) / [PRD L159](../../PRD.md#L159) | P1/P2 | M0/M3/后续 | M3-SOCIAL(原)、M0-02(审)、M0-06(审)、M0-08(审) |
| D025 | B/B/B | [来源L1074–1117](../../requirements/SOURCE_EVIDENCE.md#L1074) / [矩阵L35](../../requirements/DECISION_MATRIX.md#L35) / [PRD L160](../../PRD.md#L160) | P1 | M2 | M2-FEED(原)、M0-06(审) |
| D026 | C/C/C | [来源L1121–1161](../../requirements/SOURCE_EVIDENCE.md#L1121) / [矩阵L36](../../requirements/DECISION_MATRIX.md#L36) / [PRD L161](../../PRD.md#L161) | P0/P1 | M2 | M2-MOD(原)、M0-06(审) |
| D027 | A/A/A | [来源L1165–1202](../../requirements/SOURCE_EVIDENCE.md#L1165) / [矩阵L37](../../requirements/DECISION_MATRIX.md#L37) / [PRD L162](../../PRD.md#L162) | P1 | M2 | M0-06(审) |
| D028 | A/A/A | [来源L1206–1250](../../requirements/SOURCE_EVIDENCE.md#L1206) / [矩阵L38](../../requirements/DECISION_MATRIX.md#L38) / [PRD L163](../../PRD.md#L163) | P1 | M2 | M2-POST(原)、M0-06(审) |
| D029 | C/C/C | [来源L1254–1326](../../requirements/SOURCE_EVIDENCE.md#L1254) / [矩阵L39](../../requirements/DECISION_MATRIX.md#L39) / [PRD L164](../../PRD.md#L164) | P1 | M0–M4 | M0-03(审) |
| D030 | C/C/C | [来源L1330–1370](../../requirements/SOURCE_EVIDENCE.md#L1330) / [矩阵L40](../../requirements/DECISION_MATRIX.md#L40) / [PRD L165](../../PRD.md#L165) | P1 | M2–M3 | M0-03(审) |
| D031 | C/C/C | [来源L1374–1417](../../requirements/SOURCE_EVIDENCE.md#L1374) / [矩阵L41](../../requirements/DECISION_MATRIX.md#L41) / [PRD L166](../../PRD.md#L166) | P1 | M2 | M2-FEED(原)、M0-03(审) |
| D032 | C/C/C | [来源L1421–1456](../../requirements/SOURCE_EVIDENCE.md#L1421) / [矩阵L42](../../requirements/DECISION_MATRIX.md#L42) / [PRD L167](../../PRD.md#L167) | P1 | M2 | M2-FEED(原)、M0-03(审) |
| D033 | B/B/B | [来源L1460–1519](../../requirements/SOURCE_EVIDENCE.md#L1460) / [矩阵L43](../../requirements/DECISION_MATRIX.md#L43) / [PRD L168](../../PRD.md#L168) | P1 | M2/M4 | M2-FEED(原)、M4-GOV(原)、M0-03(审) |
| D034 | C/C/C | [来源L1523–1556](../../requirements/SOURCE_EVIDENCE.md#L1523) / [矩阵L44](../../requirements/DECISION_MATRIX.md#L44) / [PRD L169](../../PRD.md#L169) | P1 | M3 | M3-NOTIFY(原)、M0-03(审) |
| D035 | C/C/C | [来源L1560–1620](../../requirements/SOURCE_EVIDENCE.md#L1560) / [矩阵L45](../../requirements/DECISION_MATRIX.md#L45) / [PRD L170](../../PRD.md#L170) | P1/P2 | M3/后续 | M3-SOCIAL(原)、M0-02(审)、M0-03(审) |
| D036 | B/B/B | [来源L1624–1676](../../requirements/SOURCE_EVIDENCE.md#L1624) / [矩阵L46](../../requirements/DECISION_MATRIX.md#L46) / [PRD L171](../../PRD.md#L171) | P1 | M3 | M3-SOCIAL(原)、M0-03(审) |
| D037 | C/C/C | [来源L1680–1719](../../requirements/SOURCE_EVIDENCE.md#L1680) / [矩阵L47](../../requirements/DECISION_MATRIX.md#L47) / [PRD L172](../../PRD.md#L172) | P1 | M2 | M0-03(审) |
| D038 | C/C/C | [来源L1723–1770](../../requirements/SOURCE_EVIDENCE.md#L1723) / [矩阵L48](../../requirements/DECISION_MATRIX.md#L48) / [PRD L173](../../PRD.md#L173) | P1 | M2 | M0-03(审) |
| D039 | C/C/C | [来源L1774–1808](../../requirements/SOURCE_EVIDENCE.md#L1774) / [矩阵L49](../../requirements/DECISION_MATRIX.md#L49) / [PRD L174](../../PRD.md#L174) | P1 | M1–M3 | M0-03(审) |
| D040 | A/A/A | [来源L1812–1845](../../requirements/SOURCE_EVIDENCE.md#L1812) / [矩阵L50](../../requirements/DECISION_MATRIX.md#L50) / [PRD L175](../../PRD.md#L175) | P1约束 | M0–M4 | M0-03(审) |
| D041 | C/C/C | [来源L1849–1890](../../requirements/SOURCE_EVIDENCE.md#L1849) / [矩阵L51](../../requirements/DECISION_MATRIX.md#L51) / [PRD L176](../../PRD.md#L176) | P1 | M2–M4 | M0-03(审) |
| D042 | C/C/C | [来源L1894–1927](../../requirements/SOURCE_EVIDENCE.md#L1894) / [矩阵L52](../../requirements/DECISION_MATRIX.md#L52) / [PRD L177](../../PRD.md#L177) | P1 | M2–M4 | M0-03(审) |
| D043 | C/C/C | [来源L1931–1978](../../requirements/SOURCE_EVIDENCE.md#L1931) / [矩阵L53](../../requirements/DECISION_MATRIX.md#L53) / [PRD L178](../../PRD.md#L178) | P0/P1 | M1/M3 | M1-PRIVACY(原)、M3-CHAT(原)、M0-05(审) |
| D044 | C/C/C | [来源L1982–2027](../../requirements/SOURCE_EVIDENCE.md#L1982) / [矩阵L54](../../requirements/DECISION_MATRIX.md#L54) / [PRD L179](../../PRD.md#L179) | P0/P1 | M1/M5 | M5-DATA(原)、M0-07(审) |
| D045 | D/D/D | [来源L2031–2078](../../requirements/SOURCE_EVIDENCE.md#L2031) / [矩阵L55](../../requirements/DECISION_MATRIX.md#L55) / [PRD L180](../../PRD.md#L180) | P1/P2 | M3/后续 | 空；未有显式引用 |
| D046 | C/C/C | [来源L2082–2124](../../requirements/SOURCE_EVIDENCE.md#L2082) / [矩阵L56](../../requirements/DECISION_MATRIX.md#L56) / [PRD L181](../../PRD.md#L181) | P0/P1 | M4 | M4-GOV(原)、M0-10(审) |
| D047 | C/C/C | [来源L2128–2171](../../requirements/SOURCE_EVIDENCE.md#L2128) / [矩阵L57](../../requirements/DECISION_MATRIX.md#L57) / [PRD L182](../../PRD.md#L182) | P0/P1 | M2/M4 | M2-RESPONSE(原)、M4-GOV(原) |
| D048 | D/D/D | [来源L2175–2214](../../requirements/SOURCE_EVIDENCE.md#L2175) / [矩阵L58](../../requirements/DECISION_MATRIX.md#L58) / [PRD L183](../../PRD.md#L183) | P1 | M1/M4 | M1-VERIFY(原)、M0-05(审) |
| D049 | C/C/C | [来源L2218–2263](../../requirements/SOURCE_EVIDENCE.md#L2218) / [矩阵L59](../../requirements/DECISION_MATRIX.md#L59) / [PRD L184](../../PRD.md#L184) | P1 | M4 | M4-LOST(原)、M0-08(审) |
| D050 | B/B/B | [来源L2267–2307](../../requirements/SOURCE_EVIDENCE.md#L2267) / [矩阵L60](../../requirements/DECISION_MATRIX.md#L60) / [PRD L185](../../PRD.md#L185) | P1 | M4 | M4-EVENT(原)、M0-08(审) |
| D051 | C/C/C | [来源L2311–2352](../../requirements/SOURCE_EVIDENCE.md#L2311) / [矩阵L61](../../requirements/DECISION_MATRIX.md#L61) / [PRD L186](../../PRD.md#L186) | P0/P1 | M4 | M4-EVENT(原)、M0-06(审)、M0-08(审) |
| D052 | C/C/C | [来源L2356–2386](../../requirements/SOURCE_EVIDENCE.md#L2356) / [矩阵L62](../../requirements/DECISION_MATRIX.md#L62) / [PRD L187](../../PRD.md#L187) | P1 | M1/M4 | M1-VERIFY(原)、M4-EVENT(原)、M0-05(审) |
| D053 | C/C/C | [来源L2390–2420](../../requirements/SOURCE_EVIDENCE.md#L2390) / [矩阵L63](../../requirements/DECISION_MATRIX.md#L63) / [PRD L188](../../PRD.md#L188) | P1 | M1 | M1-VERIFY(原)、M0-05(审) |
| D054 | C/C/C | [来源L2424–2460](../../requirements/SOURCE_EVIDENCE.md#L2424) / [矩阵L64](../../requirements/DECISION_MATRIX.md#L64) / [PRD L189](../../PRD.md#L189) | P1 | M1 | M1-VERIFY(原)、M0-05(审) |
| D055 | C/C/C | [来源L2464–2510](../../requirements/SOURCE_EVIDENCE.md#L2464) / [矩阵L65](../../requirements/DECISION_MATRIX.md#L65) / [PRD L190](../../PRD.md#L190) | P2 | 后续 | 空；未有显式引用 |
| D056 | B/B/B | [来源L2514–2557](../../requirements/SOURCE_EVIDENCE.md#L2514) / [矩阵L66](../../requirements/DECISION_MATRIX.md#L66) / [PRD L191](../../PRD.md#L191) | P2 | 后续 | 空；未有显式引用 |
| D057 | C/C/C | [来源L2561–2611](../../requirements/SOURCE_EVIDENCE.md#L2561) / [矩阵L67](../../requirements/DECISION_MATRIX.md#L67) / [PRD L192](../../PRD.md#L192) | P2 | 后续 | 空；未有显式引用 |
| D058 | C/C/C | [来源L2615–2663](../../requirements/SOURCE_EVIDENCE.md#L2615) / [矩阵L68](../../requirements/DECISION_MATRIX.md#L68) / [PRD L193](../../PRD.md#L193) | P1/P2 | M6/后续 | M4-GOV(原)、M0-10(审) |
| D059 | B/B/B | [来源L2667–2710](../../requirements/SOURCE_EVIDENCE.md#L2667) / [矩阵L69](../../requirements/DECISION_MATRIX.md#L69) / [PRD L194](../../PRD.md#L194) | P0/P1/P2 | M0–M6 | M0-DOC(原)、M0-00(审)、M0-02(审) |
| D060 | C/C/C | [来源L2714–2755](../../requirements/SOURCE_EVIDENCE.md#L2714) / [矩阵L70](../../requirements/DECISION_MATRIX.md#L70) / [PRD L195](../../PRD.md#L195) | P0/P1 | M5/M6 | M6-PILOT(原) |
| D061 | D/D/D | [来源L2759–2789](../../requirements/SOURCE_EVIDENCE.md#L2759) / [矩阵L71](../../requirements/DECISION_MATRIX.md#L71) / [PRD L196](../../PRD.md#L196) | P0实施 | M0/M5/M6 | M0-04(审)、M0-09(审) |
| D062 | B/B/B | [来源L2793–2859](../../requirements/SOURCE_EVIDENCE.md#L2793) / [矩阵L72](../../requirements/DECISION_MATRIX.md#L72) / [PRD L197](../../PRD.md#L197) | P0/P1 | M0–M4 | M0-REPO(原)、M0-04(审)、M0-11(审) |
| D063 | D/D/D | [来源L2863–2903](../../requirements/SOURCE_EVIDENCE.md#L2863) / [矩阵L73](../../requirements/DECISION_MATRIX.md#L73) / [PRD L198](../../PRD.md#L198) | P0/P1 | M3 | M3-RELIABLE(原)、M0-06(审)、M0-08(审) |
| D064 | C/C/C | [来源L2907–2947](../../requirements/SOURCE_EVIDENCE.md#L2907) / [矩阵L74](../../requirements/DECISION_MATRIX.md#L74) / [PRD L199](../../PRD.md#L199) | P0 | M0/M5 | M5-RELEASE(原)、M0-09(审)、M0-14(审) |
| D065 | C/C/C | [来源L2951–2991](../../requirements/SOURCE_EVIDENCE.md#L2951) / [矩阵L75](../../requirements/DECISION_MATRIX.md#L75) / [PRD L200](../../PRD.md#L200) | P0 | M5 | M5-DATA(原)、M0-07(审)、M0-09(审) |
| D066 | C/C/C | [来源L2995–3040](../../requirements/SOURCE_EVIDENCE.md#L2995) / [矩阵L76](../../requirements/DECISION_MATRIX.md#L76) / [PRD L201](../../PRD.md#L201) | P0 | M5/M6 | M5-RELEASE(原)、M0-09(审) |
| D067 | C/C/C | [来源L3044–3090](../../requirements/SOURCE_EVIDENCE.md#L3044) / [矩阵L77](../../requirements/DECISION_MATRIX.md#L77) / [PRD L202](../../PRD.md#L202) | P0 | M0–M5 | M5-QUALITY(原)、M0-10(审)、M0-12(审)、M0-14(审) |
| D068 | D/D/D | [来源L3094–3136](../../requirements/SOURCE_EVIDENCE.md#L3094) / [矩阵L78](../../requirements/DECISION_MATRIX.md#L78) / [PRD L203](../../PRD.md#L203) | P0实施 | M0–M5 | M0-REPO(原)、M0-00(审)、M0-04(审)、M0-11(审)、M0-12(审) |
| D069 | C/C/C | [来源L3140–3174](../../requirements/SOURCE_EVIDENCE.md#L3140) / [矩阵L79](../../requirements/DECISION_MATRIX.md#L79) / [PRD L204](../../PRD.md#L204) | P0实施 | M0–M5 | M0-REPO(原)、M0-11(审)、M0-12(审)、M0-13(审) |
| D070 | D/D/D | [来源L3178–3224](../../requirements/SOURCE_EVIDENCE.md#L3178) / [矩阵L80](../../requirements/DECISION_MATRIX.md#L80) / [PRD L205](../../PRD.md#L205) | P0实施 | M0–M6 | M0-TRACK(原)、M0-13(审) |
| D071 | D/D/D | [来源L3228–3272](../../requirements/SOURCE_EVIDENCE.md#L3228) / [矩阵L81](../../requirements/DECISION_MATRIX.md#L81) / [PRD L206](../../PRD.md#L206) | P0实施 | M0–M6 | M0-DOC(原)、M0-TRACK(原)、M0-00(审)、M0-01(审)、M0-13(审) |
| D072 | C/C/C | [来源L3276–3319](../../requirements/SOURCE_EVIDENCE.md#L3276) / [矩阵L82](../../requirements/DECISION_MATRIX.md#L82) / [PRD L207](../../PRD.md#L207) | P0 | M0–M6 | M0-00(审)、M0-05(审)、M0-09(审)、M0-15(审) |
| D073 | C/C/C | [来源L3323–3363](../../requirements/SOURCE_EVIDENCE.md#L3323) / [矩阵L83](../../requirements/DECISION_MATRIX.md#L83) / [PRD L208](../../PRD.md#L208) | P0 | M0/M5 | M5-RELEASE(原)、M0-07(审)、M0-09(审)、M0-11(审)、M0-12(审) |
| D074 | D/D/D | [来源L3367–3411](../../requirements/SOURCE_EVIDENCE.md#L3367) / [矩阵L84](../../requirements/DECISION_MATRIX.md#L84) / [PRD L209](../../PRD.md#L209) | P0/P2 | M5/后续 | M5-QUALITY(原)、M0-09(审)、M0-12(审) |
| D075 | D/D/D | [来源L3415–3459](../../requirements/SOURCE_EVIDENCE.md#L3415) / [矩阵L85](../../requirements/DECISION_MATRIX.md#L85) / [PRD L210](../../PRD.md#L210) | P0/P2 | M5/M6/后续 | M0-09(审) |
| D076 | D/D/D | [来源L3463–3505](../../requirements/SOURCE_EVIDENCE.md#L3463) / [矩阵L86](../../requirements/DECISION_MATRIX.md#L86) / [PRD L211](../../PRD.md#L211) | P0/P2 | M5/M6/后续 | M5-RELEASE(原)、M0-09(审) |
| D077 | C/C/C | [来源L3509–3552](../../requirements/SOURCE_EVIDENCE.md#L3509) / [矩阵L87](../../requirements/DECISION_MATRIX.md#L87) / [PRD L212](../../PRD.md#L212) | P0 | M5 | M5-QUALITY(原)、M0-04(审)、M0-09(审)、M0-10(审) |
| D078 | C/C/C | [来源L3556–3598](../../requirements/SOURCE_EVIDENCE.md#L3556) / [矩阵L88](../../requirements/DECISION_MATRIX.md#L88) / [PRD L213](../../PRD.md#L213) | P0 | M0/M5 | M5-RELEASE(原)、M0-09(审)、M0-11(审) |
| D079 | C/C/C | [来源L3602–3643](../../requirements/SOURCE_EVIDENCE.md#L3602) / [矩阵L89](../../requirements/DECISION_MATRIX.md#L89) / [PRD L214](../../PRD.md#L214) | P0/P1 | M2–M5 | M2-MOD(原)、M3-RELIABLE(原)、M0-06(审) |
| D080 | C/C/C | [来源L3647–3688](../../requirements/SOURCE_EVIDENCE.md#L3647) / [矩阵L90](../../requirements/DECISION_MATRIX.md#L90) / [PRD L215](../../PRD.md#L215) | P0 | M0/M5 | M5-DATA(原)、M0-07(审)、M0-08(审)、M0-14(审) |
| D081 | C/C/C | [来源L3692–3733](../../requirements/SOURCE_EVIDENCE.md#L3692) / [矩阵L91](../../requirements/DECISION_MATRIX.md#L91) / [PRD L216](../../PRD.md#L216) | P0 | M1–M5 | M2-MOD(原)、M0-07(审)、M0-08(审)、M0-10(审) |
| D082 | C/C/C | [来源L3737–3781](../../requirements/SOURCE_EVIDENCE.md#L3737) / [矩阵L92](../../requirements/DECISION_MATRIX.md#L92) / [PRD L217](../../PRD.md#L217) | P0 | M1/M5 | M5-DATA(原)、M0-07(审)、M0-08(审)、M0-14(审) |
| D083 | C/C/C | [来源L3785–3826](../../requirements/SOURCE_EVIDENCE.md#L3785) / [矩阵L93](../../requirements/DECISION_MATRIX.md#L93) / [PRD L218](../../PRD.md#L218) | P0/P1 | M1/M5 | M1-PRIVACY(原)、M0-07(审)、M0-08(审) |
| D084 | C/C/C | [来源L3830–3871](../../requirements/SOURCE_EVIDENCE.md#L3830) / [矩阵L94](../../requirements/DECISION_MATRIX.md#L94) / [PRD L219](../../PRD.md#L219) | P0 | M1/M4 | M0-CONTRACT(原)、M1-ADMIN(原)、M0-05(审)、M0-07(审)、M0-08(审) |
| D085 | C/C/C | [来源L3875–3916](../../requirements/SOURCE_EVIDENCE.md#L3875) / [矩阵L95](../../requirements/DECISION_MATRIX.md#L95) / [PRD L220](../../PRD.md#L220) | P0 | M1/M5 | M1-ADMIN(原)、M0-05(审)、M0-09(审) |
| D086 | C/C/C | [来源L3920–3961](../../requirements/SOURCE_EVIDENCE.md#L3920) / [矩阵L96](../../requirements/DECISION_MATRIX.md#L96) / [PRD L221](../../PRD.md#L221) | P0 | M1/M5 | M1-SESSION(原)、M1-PRIVACY(原)、M0-05(审) |
| D087 | C/C/C | [来源L3965–4008](../../requirements/SOURCE_EVIDENCE.md#L3965) / [矩阵L97](../../requirements/DECISION_MATRIX.md#L97) / [PRD L222](../../PRD.md#L222) | P0 | M0–M5 | M0-CONTRACT(原)、M0-04(审)、M0-06(审)、M0-12(审) |
| D088 | C/C/C | [来源L4012–4054](../../requirements/SOURCE_EVIDENCE.md#L4012) / [矩阵L98](../../requirements/DECISION_MATRIX.md#L98) / [PRD L223](../../PRD.md#L223) | P0/P1 | M2–M5 | M3-RELIABLE(原)、M5-QUALITY(原)、M0-04(审)、M0-06(审)、M0-10(审) |
| D089 | C/C/C | [来源L4058–4099](../../requirements/SOURCE_EVIDENCE.md#L4058) / [矩阵L99](../../requirements/DECISION_MATRIX.md#L99) / [PRD L224](../../PRD.md#L224) | P0/P1 | M2–M5 | M5-QUALITY(原)、M0-03(审)、M0-04(审)、M0-10(审) |
| D090 | D/D/D | [来源L4103–4146](../../requirements/SOURCE_EVIDENCE.md#L4103) / [矩阵L100](../../requirements/DECISION_MATRIX.md#L100) / [PRD L225](../../PRD.md#L225) | P2 | 后续 | 空；未有显式引用 |
| D091 | D/D/D | [来源L4150–4192](../../requirements/SOURCE_EVIDENCE.md#L4150) / [矩阵L101](../../requirements/DECISION_MATRIX.md#L101) / [PRD L226](../../PRD.md#L226) | P0/P2 | M5/M6/后续 | M0-09(审) |
| D092 | D/D/D | [来源L4196–4239](../../requirements/SOURCE_EVIDENCE.md#L4196) / [矩阵L102](../../requirements/DECISION_MATRIX.md#L102) / [PRD L227](../../PRD.md#L227) | P0实施 | M0–M6 | M0-TRACK(原)、M0-00(审)、M0-01(审)、M0-10(审)、M0-12(审)、M0-13(审)、M0-15(审) |
| D093 | D/D/D | [来源L4243–4283](../../requirements/SOURCE_EVIDENCE.md#L4243) / [矩阵L103](../../requirements/DECISION_MATRIX.md#L103) / [PRD L228](../../PRD.md#L228) | P0 | M5 | M5-RELEASE(原)、M0-10(审)、M0-12(审)、M0-15(审) |
| D094 | D/D/D | [来源L4287–4328](../../requirements/SOURCE_EVIDENCE.md#L4287) / [矩阵L104](../../requirements/DECISION_MATRIX.md#L104) / [PRD L229](../../PRD.md#L229) | P0/P2 | M5/M6/后续 | M5-RELEASE(原)、M0-09(审)、M0-15(审) |
| D095 | C/C/C | [来源L4332–4372](../../requirements/SOURCE_EVIDENCE.md#L4332) / [矩阵L105](../../requirements/DECISION_MATRIX.md#L105) / [PRD L230](../../PRD.md#L230) | P0/P1 | M5/M6 | M6-PILOT(原)、M0-09(审) |
| D096 | C/C/C | [来源L4376–4417](../../requirements/SOURCE_EVIDENCE.md#L4376) / [矩阵L106](../../requirements/DECISION_MATRIX.md#L106) / [PRD L231](../../PRD.md#L231) | P1运营 | M6 | M6-PILOT(原) |
| D097 | C/C/C | [来源L4421–4502](../../requirements/SOURCE_EVIDENCE.md#L4421) / [矩阵L107](../../requirements/DECISION_MATRIX.md#L107) / [PRD L232](../../PRD.md#L232) | P0/P1 | M5/M6 | M6-PILOT(原) |
| D098 | C/C/C | [来源L4506–4561](../../requirements/SOURCE_EVIDENCE.md#L4506) / [矩阵L108](../../requirements/DECISION_MATRIX.md#L108) / [PRD L233](../../PRD.md#L233) | P0/P1/P2 | M0–M6 | M0-DOC(原)、M0-00(审)、M0-01(审)、M0-02(审) |
| D099 | C/C/C | [来源L4565–4615](../../requirements/SOURCE_EVIDENCE.md#L4565) / [矩阵L109](../../requirements/DECISION_MATRIX.md#L109) / [PRD L234](../../PRD.md#L234) | P0/P1 | M0–M6 | M0-DOC(原)、M6-PILOT(原)、M0-00(审)、M0-10(审)、M0-13(审)、M0-15(审) |
| D100 | C/C/C | [来源L4619–4639](../../requirements/SOURCE_EVIDENCE.md#L4619) / [矩阵L110](../../requirements/DECISION_MATRIX.md#L110) / [PRD L235](../../PRD.md#L235) | P0实施 | M0–M6 | M0-DOC(原)、M0-00(审)、M0-01(审)、M0-02(审)、M0-15(审) |

## 5. 已知缺口与后续门禁

TASK_BACKLOG设计列显式覆盖76项；下列24项没有显式D引用：D001、D003、D014、D020、D021、D022、D027、D029、D030、D037、D038、D039、D040、D041、D042、D045、D055、D056、D057、D061、D072、D075、D090、D091。其中M0-00细化任务可为部分提供设计/审查关联；两处都没有显式D引用的有9项：D001、D003、D021、D022、D045、D055、D056、D057、D090。空字段是实际缺口，不能因完成100条登记写成每项已有正式执行任务。

P2-CHAT/ORG/PROFILE/VOTE/ANALYTICS/COST是既有路线入口，不是已经创建的外部任务；D055–D057等未有显式D绑定，本次留缺口，不借此增加首版实现任务。M0-02负责获准后的子范围与逐子REQ验收清单，M0-13负责另行授权后的外部Issues/Projects及真实URL；本次均未实施。

D003的历史具体校名与“本校、校名待配置”指示分别保留；D028/D029和D097按原证据解释，不静默修写用户原回答。D100登记的三UUID对应S300/S301/S302；S306/S311重复确认只据来源备注保留，不补造缺失UUID。UI新增来源/参考原图缺口、Word/Markdown版本同步及真正语义冲突统一见冲突登记，不用本表的字母一致结论关闭。

## 6. 本次检查与局限

已执行本地Python逐项核对：100个唯一连续D编号、100段来源、100行PRD索引、逐项选择一致、每段三条消息UUID及真实文档路径存在；未发现冻结选择字母冲突。任务范围表达按原文的单个/连续D编号展开，保留各自1基来源行。JSON记录数100，child_requirements为空；没有创建Issue/PR、业务代码或子REQ。

建议汇总验证重新读取JSON与输入文件，检查所有来源行/UUID/选择/P/M及任务原文映射、文档路径、无孤儿子REQ及空证据/人工字段；最终结果由[evidence/validation_results.json](evidence/validation_results.json)记录。链接或结构检查不能替代用户语义审查、M0-01人工验收或未来业务测试。PRD正文与源文全部语义、UI真实性、范围关闭、业务安全、平台资质和上线条件均不由本登记判定通过。
