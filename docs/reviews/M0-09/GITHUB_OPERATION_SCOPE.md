# M0-09｜GitHub目标与本轮操作范围

真实读到的目标：`wz901943-cmyk/campus-square`，private，default_branch=main，仓库owner字段为wz901943-cmyk；连接返回push/admin等能力。实时main与PR #22已合并状态核验一致，基准 `dea76eefcc8d3043d73d6941b9f4429286a9b7c3`。此为接口观察，不是所有账户或法律/账单所有权认证。

本轮负责人“下一步吧”仅启动M0-09，沿用“你帮我验收了就行”和“你帮我验收完没问题就可以合并了”的文档审查/普通合并指令。仅当前文档分支与其中文PR；先Draft、实际检查/委托审查通过、核对精确HEAD/base/文件范围/评论/检查后普通Merge且带expected_head_sha；不强推、不直接提交main、不自批GitHub APPROVE。最终PR编号/提交在真实创建后记录，不预造URL。M0-08的38文件单独授权是历史精确范围，不冒作本轮精确清单批准。

不因admin能力更改仓库可见性/保护/敏感权限，不增加Secrets、外部App、云OIDC信任或runner；不访问其他repo、Projects、云或账单账户。不在M0-09创建workflow、发布tag、部署、购买资源或发送通知。未来M0-12需明确具体CI操作范围，PR检查从无秘密的合成数据与临时服务开始，未经审查代码不得在持有生产权限的runner执行。

当前main接口protected=false；前一任务的rulesets读取因私有仓库套餐限制403，只作为历史观察，未在本轮重复改设置/探测套餐。根据[官方环境与部署文档](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)，私有库Secrets、分支/环境保护与required reviewers有套餐限制，不能假设“配置environment名”就强制审批。M0-12需核实际账户能力；不足时保留受控手动申请和无生产凭据/无自动部署的边界，不能把手动记录宣称为GitHub强制保护，也不改公开来规避。

将来使用OIDC时核真实claims格式、repo/环境/subject/audience与最小云角色，不能只有id-token字段就称具备部署权限。生产始终另需具体申请、人员复核和负责人批准，未配置人员保持null。检查为0项时写“未配置/未运行”，不能称CI通过。
