# M0-10｜测试环境与合成数据

八类环境是未来计划，当前均not_created；未安装SDK/容器/DB/队列、创建账号或执行业务。M0-09非运行profile与20缺口继续有效。开发测试只合成数据，不导入生产副本或真实证明/私信。

| 环境 | 用途/数据 | 实际条件 |
|---|---|---|
| ENV-U planned_isolated_unit | deterministic synthetic values/clock/actor/context; no network or real credentials | future code and explicit task start；M0-11 dependency lock；not_created |
| ENV-I planned_isolated_API_and_adapters | synthetic actors and fixture IDs; mock identity/scan/push clearly labeled | M0-11/12 approved target；matching M0-06 contract；fixture reset; no prod network；not_created |
| ENV-DB planned_new_temporary_PostgreSQL | new empty synthetic DB with target identity and migration manifest; not shared DB | G09-01；G09-03；M0-14 authorization for first 27 models only；not_created |
| ENV-C planned_Flutter_widget_and_Vue_component | synthetic DTOs and states, approved UI asset hashes; no real proof/DM | M0-11 frontend shell；current platform Flutter Android/iOS + Vue3；not_created |
| ENV-E planned_app_backend_admin_end_to_end | synthetic accounts/content in independent dev/test, isolated real DB/queue where needed | stage capabilities and real prerequisites；no external adapter evidence inferred from mock；not_created |
| ENV-DEVICE planned_physical_Android_iOS | synthetic records; Profile traces and Release functional evidence separately | APP-DEC-05；G09-16；actual device/OS/build hashes and authorized target；not_created |
| ENV-RESTORE planned_isolated_restore | synthetic snapshot plus independently trusted committed deletion watermark, freeze/revoke events | G09-11；approved snapshot set and recovery target；no prod/share DB or real data；not_created |
| ENV-REAL planned_authorized_provider_or_pilot | specific authorized provider/scope; real students only after all applicable approval/notice/qualification gates | G09-12/14/15/17/20 as applicable；specific resource/operation consent and professional verification；not_created |

| fixture | 构造步骤 | 限制 |
|---|---|---|
| FX-ACTORS | guest(no session), U(valid unverified), A/B(verified distinct synthetic students), L(verified synthetic alumni), O(ordinary operator), R1/R2(assigned/unassigned reviewer); account/session/task/MFA/revocation varied independently | guest protected scope pending PM-02; do not assume browse is unauthenticated; no real auth provider sign-in |
| FX-POSTS | 7 categories/11 approved variants, A owner/B outsider, anonymous/nonanonymous independent local IDs, approved/pending/rejected versions, active/completed/expired/deleted, same/different parent post | UIC requiredness only as approved; G-FORM unresolved values stay gated |
| FX-MESSAGES | two conversations with distinct participants/account mappings, request pending/accepted/rejected, block/revoke, operation_key K with same and changed payload; synthetic images/purpose refs | no previews/history/unblock expansion under G-HISTORY |
| FX-FILES | generated harmless byte fixtures: MIME/extension mismatch, malformed file, approved format bounds after contract confirmation, EXIF/GPS synthetic tags, scanner stub unavailable/clean/reject; separate safe real-scanner fixture under later explicit authorization | stub clean is not real malware scan; no live malware download, real proof, or user files |
| FX-CAPACITY | source example capacity=3, organizer counted, occupied=2, two pending single applicants; explicit barriers on two separate DB transactions; reset per run | this is a logical contention fixture, not an approved load or traffic budget; multi-person proxy stays gated |
| FX-REVIEW | same qualified record, distinct A/B confirmations, unrelated C, duplicate effective review, stars 1..5; zero/equal valid totals and restricted anonymous projections | no invented average score, ranking, display precision or anonymous threshold |
| FX-LIFECYCLE | fixed injected UTC clock, approved RT triggers, original snapshot time + copied time, trusted committed delete/freeze/revoke events and old sessions/links | M0-07 approved snapshot immutable; legal/minor/third-party prerequisites still apply |

无害格式/元数据构造与模拟扫描只验证分支，不当真实恶意扫描；实际扫描样本须以后在获准沙箱按工具文档安全测试，不下载活体恶意软件或拿用户资料试验。主账号登录、推送、分享平台分开记录mock与真实适配，当前不预选提供方/插件，也不套用旧小程序appid。

DB并发使用真实独立连接/事务及受控屏障，记录交错/提交后第三连接查询；单元算例、线程数量、缓存锁或建表成功不能代替真实数据库并发。环境初始化与清理保留目标身份/fixture seed/hash/回执，不能共享真实库；M0-14只测首批27模型结构，业务并发留所属阶段。
