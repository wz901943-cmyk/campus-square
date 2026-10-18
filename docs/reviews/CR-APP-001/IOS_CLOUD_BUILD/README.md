# APP-DEC-05｜云端 iOS 构建方向确认与评估

日期：2026-10-18（Asia/Shanghai）。核验main：9d8a0da94077c7423efd05ab311cd48669b21ece，tree：61eb77deb6506fd47fed01bf2a564f6762044d95；PR #24已实际合并。独立分支docs/app-dec-05-cloud-ios-build，本轮只交付Draft PR，等待负责人人工验收，不改Ready、不合并。

**仅构建资源方向已获项目负责人确认；APP-DEC-05其他子项继续待审批。**

Windows为Flutter主要开发环境；iOS优先云端macOS + Xcode；优先现有iPhone真机测试，现有iPad只做适用兼容性验证，其V1.0正式支持待定；实体Mac为必要时备选，无当前采购计划。Codex协助开发不替代Apple签名、主体和负责人权限。

- [已确认方向、待决子项与影响](DECISION_AND_IMPACT.md)
- [候选比较与官方依据](PROVIDER_COMPARISON.md)
- [最低成本分步建议与回退](LOW_COST_PLAN.md)
- [实际验证及未执行项](VALIDATION_REPORT.md)
- [负责人原文与分项机器记录](evidence/owner_direction.json)
- [本轮基准/范围](evidence/preflight.json)、[官方来源](evidence/official_sources.json)、[影响登记](evidence/impact_register.json)

已核事实为GitHub实时元数据及官方文档能力/价格；供应商账号资格、余额、实际工具链兼容、签名安装和TestFlight均待实施验证。**Codemagic仅为优先试验建议，GitHub Actions为并列备选，未批准最终供应商。**

文档任务human_acceptance=not_reviewed。M0-11曾只读核对后由负责人叫停，未创建工程，本任务不恢复该阶段。241条业务用例保持not_run；20外部缺口、3合同缺口及14平台风险未关闭。
