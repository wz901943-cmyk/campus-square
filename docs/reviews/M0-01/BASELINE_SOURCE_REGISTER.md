# M0-01 V1.0 来源与版本登记

本登记固定于 main `ddd80c01f4442d820593e961e6999f77894e0aad`，从该提交建立 `docs/m0-01-baseline-trace`。M0-00 材料的后来人工验收及 M0-01 授权见[批准记录](evidence/approval_record.json)；这不改变原审查文本，不批准候选产品方案。M0-01 自身人工验收仍为 `not_reviewed`。

## 登记层次与口径

机器可读的[逐文件登记](evidence/baseline_sources.json)逐条包含 `source_id / path / source_path / source_type / version / git_commit / git_blob / sha256 / baseline_status / approval_status / conflict_status / evidence / notes`，另用 `layer` 区分原始本地资料、首次Git导入、main活动基准。同一文件三个版本分别登记；本地原件没有Git提交或blob，不填造。main完整输入共 58 文件；本轮新增登记与活动更新由[验证报告](VALIDATION_REPORT.md)和真实PR diff交付，避免自引用哈希。

- `sha256` 一律为原始字节SHA-256；Git blob是含Git对象头的SHA-1。知识包脚本的源索引是Python文本读取后统一换行的UTF-8哈希，两者不能互换。
- [实际比较](evidence/source_comparison.json)：实际来源 34 份、匹配历史原件哈希 34 份、首次导入逐字节一致 34 份；main基准与来源相同 30 份，存在差异 4 份。以上均由读取字节重新计算；检查器对照历史预期，不能直接把旧数量当新结果。
- main的有意差异为 `AGENTS.md`, `CHANGELOG.md`, `PROJECT_PROGRESS.md`, `README.md`，依据[PR #3整合登记](../../sync/PR3_MANAGEMENT_INTEGRATION.md)。本轮又更新活动管理文件，其当前字节哈希和理由由验证证据单独记录，不能冒称仍只有旧四项变更。
- 首次原样导入提交 `cbf7a45b7017fed9a2fc4710f812fbd2619718be`；PR #3整合提交 `feb70a715e8e96cc6c8d00cc8760306b0fde5a5c`；当前任务基准为合并提交，均为不同时间层。

## 历史清单

[历史完整性证据](evidence/historical_integrity.json)逐项保留原24项输入清单与9项输出清单的原哈希、映射、匹配结果。24项在审查输入副本上核对；两份活动进度/日志后来已更新，不强求其当前版本匹配旧输入。9项输出按原导入提交核对；main中进度/日志两项与旧输出不同，其余七项保持匹配。M0-00目录八个历史文件均与首次导入比较，原三份报告、五份证据、旧manifest不改写。批准发生于后来的外部评论，保存在新证据中。

## Word、Markdown、UI与知识快照

[五对格式映射与实测](evidence/word_markdown_mapping.json)记录五份Word和对应Markdown的原始字节哈希、标题/版本、XML段落抽取哈希及内嵌媒体清单。五份Word分别对应PRD、技术架构、数据库、工程规范和分阶段计划。两种格式不能逐字节比较；本任务不宣称全文语义等同或版式核验通过，不修改或重渲染既有Word。需要实质同步时先列范围/影响并按后续授权另存版本。

实查Git参考图片 0 份、本地原始包图片 0 份，五份Word内嵌媒体总数 0。UI规范与发布表单是单独Markdown初稿，无五份Word中的完整对应；原图、版本、确认和许可缺口继续交M0-03，不伪造图片。奶油手绘风、七类和五栏等原决定保持，具体缺口见[冲突登记](CONFLICT_REGISTER.md)。

旧静态知识包的生成基准及18项文本源索引可从Git基准读回；本轮按[同步政策](../../../SYNC_POLICY.md)用原脚本刷新并核对18项正文和文本哈希。新包的HEAD仅为生成时检出基准，最终提交另由Git/PR确认；不自动上传或替换ChatGPT附件。逐条D和消息ID的映射由[需求追踪](REQUIREMENT_TRACEABILITY.md)登记；原始消息文档是已归档证据，不承诺外部分享HTML仍可访问。

## main逐文件索引

完整的原件路径、首次导入blob、所有层次哈希和批准/冲突状态以同目录JSON为准，以下列main基准的全部路径和原始字节哈希。

| source_id | main 路径 | 原始来源路径（包内） | 类型 | main 原始字节 SHA-256 |
| --- | --- | --- | --- | --- |
| SRC-MAIN-001 | `.github/ISSUE_TEMPLATE/bug.yml` | `无34份包内对应；保留Git历史来源` | engineering_template | `abce0fbae278b8cbdf8b11d985c25e0474313d9c6c6022f60b446861df85b0db` |
| SRC-MAIN-002 | `.github/ISSUE_TEMPLATE/feature.yml` | `无34份包内对应；保留Git历史来源` | engineering_template | `c6c1d1ef963b05128b3c7d7af9a0cdb237d40d33fe6d5aec4bccb232fba40eff` |
| SRC-MAIN-003 | `.github/pull_request_template.md` | `无34份包内对应；保留Git历史来源` | engineering_template | `6a3b1db19ecc539d4c18f8ff24f19729bfb9f2212e55398f0cd83846505a5ac0` |
| SRC-MAIN-004 | `.gitignore` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `79d078a945c1cdfd42226e8b67f2c5e790bf50319693cdfd8e68d2ee8c4e35b8` |
| SRC-MAIN-005 | `AGENTS.md` | `repository/AGENTS.md` | active_document_or_engineering_policy | `1b324d0a798329583f628854d11e69a6adeeeb2734aa04da4d56358cff99a673` |
| SRC-MAIN-006 | `CHANGELOG.md` | `repository/CHANGELOG.md` | active_document_or_engineering_policy | `d1a09c04a8fc1934e63a0cd19b003791452523e23d04968ef6b31e6a38473159` |
| SRC-MAIN-007 | `CHATGPT_KNOWLEDGE_PACK.md` | `无34份包内对应；保留Git历史来源` | generated_knowledge_snapshot | `c223f39be479c6c00c8d801062d9353607ff4866a0a10f676c32d2523bd76880` |
| SRC-MAIN-008 | `CHATGPT_PROJECT_INSTRUCTIONS.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `9e432375556b1cc36816ef723656dbd248e8dae6f2534eee424fbed448bab0e1` |
| SRC-MAIN-009 | `CR_TEMPLATE.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `a84b090a9442294a6ae337054b8950a06d625491afddc1e8bd90ebab8fa45d34` |
| SRC-MAIN-010 | `DECISION_LOG.md` | `无34份包内对应；保留Git历史来源` | decision_register | `80a787b9e7bcf995e605af2472436aaae5af351adb81606a6365b00c21139aa7` |
| SRC-MAIN-011 | `HANDOFF.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `979743f2138beac719b508e6b4a96a8fca01ce1d675c10751d23a6661e63539d` |
| SRC-MAIN-012 | `INSTALL_GUIDE.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `d3fea499b999262bfeb2a3d200751688c208332adbed2a6f06ef975c5040e8a6` |
| SRC-MAIN-013 | `PROJECT_CONTEXT.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `7dbd2e7a13ded4d69d8dd8d9699aac71f7e3a2fcf5709f1001e01fd05248feb5` |
| SRC-MAIN-014 | `PROJECT_PROGRESS.md` | `repository/PROJECT_PROGRESS.md` | active_document_or_engineering_policy | `041aea1ab9630192997485b1c74eb4aa00b45fe8e3c17b0fcc191e748493cad6` |
| SRC-MAIN-015 | `README.md` | `repository/README.md` | active_document_or_engineering_policy | `2605efcdd0e8ee7a3b431c5ceaf5e13eaf29f3aa7c8998f7d42b28196b10f240` |
| SRC-MAIN-016 | `SYNC_POLICY.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `389aae878478c2c19c1fd1a8ba898e93eeb6110c43b9405f4502d32b69104323` |
| SRC-MAIN-017 | `docs/CODEX_DEVELOPMENT_PLAN.md` | `repository/docs/CODEX_DEVELOPMENT_PLAN.md` | active_document_or_engineering_policy | `5c45cf9986fe2e97d0f9bf2d534961d76b3631e69fa1f311762a13d00bed30a4` |
| SRC-MAIN-018 | `docs/DATABASE_DESIGN.md` | `repository/docs/DATABASE_DESIGN.md` | active_document_or_engineering_policy | `0e509b9c9b9815ac7c7fa8ec0099002729500f44a7b53ef3b17afc2f3679b972` |
| SRC-MAIN-019 | `docs/ENGINEERING_STANDARDS.md` | `repository/docs/ENGINEERING_STANDARDS.md` | active_document_or_engineering_policy | `0c75aea40d4b74e7dd5e2b0376c0d743587dfdb65f6a19ffa5beb8697a7b2c15` |
| SRC-MAIN-020 | `docs/PRD.md` | `repository/docs/PRD.md` | active_document_or_engineering_policy | `6072594bacb369b72117beb6f71d55649e90c5c17937fc62e5a722052df2ebef` |
| SRC-MAIN-021 | `docs/TECHNICAL_ARCHITECTURE.md` | `repository/docs/TECHNICAL_ARCHITECTURE.md` | active_document_or_engineering_policy | `18ab47e20ea60a1b997a522d604385d0a5b810ae01ab9f690f2474f30ef039cd` |
| SRC-MAIN-022 | `docs/archive/README.md` | `无34份包内对应；保留Git历史来源` | historical_review_or_import_evidence | `471af05e28bf6b5da39b9ed1205b59c05d82f7f302e5a8acc294bf58e10a062c` |
| SRC-MAIN-023 | `docs/archive/latest_local_source_manifest_sha256.txt` | `manifest_sha256.txt` | historical_review_or_import_evidence | `830977bcc25b6d78c851cd1eb7cda0249fed9d0f0e0e821a093acf4494bbc2ea` |
| SRC-MAIN-024 | `docs/archive/original_upload_manifest_sha256.txt` | `无34份包内对应；保留Git历史来源` | historical_review_or_import_evidence | `830977bcc25b6d78c851cd1eb7cda0249fed9d0f0e0e821a093acf4494bbc2ea` |
| SRC-MAIN-025 | `docs/decisions/CHANGE_CONTROL.md` | `repository/docs/decisions/CHANGE_CONTROL.md` | active_document_or_engineering_policy | `991b05a45b23ee2b8d645610395c726f117257759098ac83c46f6d5a1ca797ed` |
| SRC-MAIN-026 | `docs/deployment/RELEASE_CHECKLIST.md` | `repository/docs/deployment/RELEASE_CHECKLIST.md` | active_document_or_engineering_policy | `c3b5bf1f65f341bfd61f5c27fd070a6869ca81382c8601285aedbfcfeafae54d` |
| SRC-MAIN-027 | `docs/design/PUBLISH_FORM_COMMON_SPEC.md` | `无34份包内对应；保留Git历史来源` | design_document | `bcd64ae7ff9231869d65118f5902b3758f562c1bb32ee25aaada294f5fa4af36` |
| SRC-MAIN-028 | `docs/design/UI_AND_INTERACTION.md` | `repository/docs/design/UI_AND_INTERACTION.md` | design_document | `b2a86f02754a9bf9810145fe3d8794c850bf05444ef3e0a5651c1a33cce84384` |
| SRC-MAIN-029 | `docs/design/UI_DESIGN_SYSTEM.md` | `repository/docs/design/UI_DESIGN_SYSTEM.md` | design_document | `7639471181b0b5ef3436b91ea5f25505c0eab45dbe3bf2ea746814500d1dfb9a` |
| SRC-MAIN-030 | `docs/original_word/01_正式PRD_V1.0.docx` | `word/01_正式PRD_V1.0.docx` | word_archive | `e52760d1332be4aeaabfa0ee2590150b4b83e51c7817eb00c4435cfa1c19e642` |
| SRC-MAIN-031 | `docs/original_word/02_技术架构_V1.0.docx` | `word/02_技术架构_V1.0.docx` | word_archive | `46c7570d68501e318f308d6256288e75e4bfc967a2b21bf51a4ba1172994e624` |
| SRC-MAIN-032 | `docs/original_word/03_数据库设计_V1.0.docx` | `word/03_数据库设计_V1.0.docx` | word_archive | `54dde19ee4c24a8222c06a265e5b3406b588fcec18517188c99a24110a801bbc` |
| SRC-MAIN-033 | `docs/original_word/04_工程规范_V1.0.docx` | `word/04_工程规范_V1.0.docx` | word_archive | `6fd7aedc9118b32186d53adccb3deaaca72c53e5b641f849c55015040364ed2e` |
| SRC-MAIN-034 | `docs/original_word/05_Codex分阶段开发方案_V1.0.docx` | `word/05_Codex分阶段开发方案_V1.0.docx` | word_archive | `2430257f099dbc3930ddc23c2ea23de2ad1df8085547056b82515ffe9737b086` |
| SRC-MAIN-035 | `docs/original_word/README.md` | `无34份包内对应；保留Git历史来源` | active_document_or_engineering_policy | `a2822c7352f80265afa17e29a7cafb2784ce4cdb860c569d24b61d429292af72` |
| SRC-MAIN-036 | `docs/requirements/DECISION_MATRIX.md` | `repository/docs/requirements/DECISION_MATRIX.md` | decision_register | `3b5c7dddf1e16186a3313800e3d78060388829ec3c0ded9bd9c6093a96edea3a` |
| SRC-MAIN-037 | `docs/requirements/OPEN_ITEMS.md` | `repository/docs/requirements/OPEN_ITEMS.md` | active_document_or_engineering_policy | `08d96e8ecb8b4d1efe2cd4b0019365badaf42d498fd8b7755a6ad1ea75b3fc67` |
| SRC-MAIN-038 | `docs/requirements/PRIORITY_SCOPE.md` | `repository/docs/requirements/PRIORITY_SCOPE.md` | active_document_or_engineering_policy | `bd6976d517fc816dea22bcf03290654c70bbd56221e3da1b79c0ed204c6c7b74` |
| SRC-MAIN-039 | `docs/requirements/SOURCE_EVIDENCE.md` | `repository/docs/requirements/SOURCE_EVIDENCE.md` | original_message_evidence | `5f101fd58ad75f4777a8dc78f21c540b4d311287594fd3d0e97621e9eb422d48` |
| SRC-MAIN-040 | `docs/reviews/M0-00/REVIEW_REPORT.md` | `repository/docs/reviews/M0-00/REVIEW_REPORT.md` | historical_review_or_import_evidence | `0382ba035f0e72d10be8dadc48a60d96c4df4fad49b6b70cc0870803ecdfeac5` |
| SRC-MAIN-041 | `docs/reviews/M0-00/RISK_REGISTER.md` | `repository/docs/reviews/M0-00/RISK_REGISTER.md` | historical_review_or_import_evidence | `44a1c6a21232eb935dac885f8e7814ce5777a435c1ae69844f0521174a7e8155` |
| SRC-MAIN-042 | `docs/reviews/M0-00/TASK_EXECUTION_ORDER.md` | `repository/docs/reviews/M0-00/TASK_EXECUTION_ORDER.md` | historical_review_or_import_evidence | `ed2311349fea1847ec51b2b610d971bc0cacdfd24771beb16bcea94cf9f340c0` |
| SRC-MAIN-043 | `docs/reviews/M0-00/evidence/input_CHANGELOG.md` | `repository/docs/reviews/M0-00/evidence/input_CHANGELOG.md` | historical_review_or_import_evidence | `0943060da30388d14097b42bfd5e1cc3eae721b1c878698874dc277264621c49` |
| SRC-MAIN-044 | `docs/reviews/M0-00/evidence/input_PROJECT_PROGRESS.md` | `repository/docs/reviews/M0-00/evidence/input_PROJECT_PROGRESS.md` | historical_review_or_import_evidence | `b48fee378229baeab0b9f4b8334f37262d2a4a5f2920594a180b61c545983988` |
| SRC-MAIN-045 | `docs/reviews/M0-00/evidence/input_snapshot.json` | `repository/docs/reviews/M0-00/evidence/input_snapshot.json` | historical_review_or_import_evidence | `ee66f5c13d805761491739712f43f5512cfccb3a0466b8b224d8dad1a45b1b37` |
| SRC-MAIN-046 | `docs/reviews/M0-00/evidence/output_manifest_sha256.txt` | `repository/docs/reviews/M0-00/evidence/output_manifest_sha256.txt` | historical_review_or_import_evidence | `fd65ac33ef4e3b0ad9b6a9eb950ed8fe9813ca0f0e11e87d84065769aaf3074c` |
| SRC-MAIN-047 | `docs/reviews/M0-00/evidence/verification_results.json` | `repository/docs/reviews/M0-00/evidence/verification_results.json` | historical_review_or_import_evidence | `0b775d6e776ab14f3851c207005332797d5d0281bdfd00c47beca6abf15c3d8d` |
| SRC-MAIN-048 | `docs/sync/PR3_MANAGEMENT_INTEGRATION.md` | `无34份包内对应；保留Git历史来源` | historical_review_or_import_evidence | `6f99457577750894b4b07d83cecf4cd10b68ce5ec710b72e7d832e6a4f082377` |
| SRC-MAIN-049 | `docs/sync/evidence/pr3_management_validation.json` | `无34份包内对应；保留Git历史来源` | historical_review_or_import_evidence | `01bb6a1dc9f2fa7b147f8982024caeeda197d66844298fc29a61571a5f476867` |
| SRC-MAIN-050 | `docs/sync/evidence/pr3_source_comparison.json` | `无34份包内对应；保留Git历史来源` | historical_review_or_import_evidence | `d238b1bdc23b74f39e60b66a7e60cce823092077261cf7a042a129134d51b5ec` |
| SRC-MAIN-051 | `docs/tasks/TASK_BACKLOG.md` | `repository/docs/tasks/TASK_BACKLOG.md` | active_document_or_engineering_policy | `94e5d059e345732cf260269471903f269fb0430acc89d8403cf3c68583f28dc1` |
| SRC-MAIN-052 | `docs/tasks/TASK_TEMPLATE.md` | `repository/docs/tasks/TASK_TEMPLATE.md` | active_document_or_engineering_policy | `1e93f0278e490414118874711fd4178e578a566ba3f9a687ccf5db76200ade87` |
| SRC-MAIN-053 | `docs/testing/TEST_PLAN.md` | `repository/docs/testing/TEST_PLAN.md` | active_document_or_engineering_policy | `ec770f329671881a660fda55f50d3b19f0337707a4eb05832a3f1f0b046d59be` |
| SRC-MAIN-054 | `prompts/CHATGPT_REVIEW_SESSION.md` | `无34份包内对应；保留Git历史来源` | engineering_template | `ba8bcff7989de32f793e21ca042c6f9201d048a2ddda8d0ff4901306eaa280f4` |
| SRC-MAIN-055 | `prompts/CODEX_M0_START.md` | `无34份包内对应；保留Git历史来源` | engineering_template | `2c6bfcdf7e9e096b02b9ea1e84006f9ac0ad6adea798187cb5a5567071e8bdf5` |
| SRC-MAIN-056 | `prompts/CODEX_NEW_SESSION.md` | `无34份包内对应；保留Git历史来源` | engineering_template | `12b2e357ce6d4d3037d04cba3fffd939a644c99ea471d71bef6d6024c0f51ec2` |
| SRC-MAIN-057 | `scripts/build_chatgpt_pack.py` | `无34份包内对应；保留Git历史来源` | knowledge_maintenance_script | `4cb5cf8377f011aa9377a4e1d6432cd96a4397a053da69aff59ee66b2a014f5e` |
| SRC-MAIN-058 | `scripts/check_knowledge.py` | `无34份包内对应；保留Git历史来源` | knowledge_maintenance_script | `78c14eae63633bb742954a8b0b66844e9eb2ea04508c39b0a761706363aa92d5` |

## 重复生成与维护

在已授权工作区运行 `python scripts/build_m0_01_register.py --source-root <原始资料包路径>`，仅写M0-01派生登记；脚本要求实物清单与历史来源映射一致，异常即停止。再执行 `python scripts/check_m0_01.py --source-root <原始资料包路径>` 验证登记、保护边界和链接。新增原始来源需新的版本登记与批准，不能通过改旧清单令检查通过。基准输入与后来工作树严格区分，后续任务不得把本登记的哈希当永久活动文件哈希。
