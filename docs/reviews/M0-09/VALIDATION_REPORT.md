# M0-09｜验证与局限

本文件引用已实际执行的结果：23/23；all_passed=true；执行HEAD `dea76eefcc8d3043d73d6941b9f4429286a9b7c3`；当时工作区有变更=True。这不是发布后的最终HEAD或合并后复验，后两者另存工具目录。 静态配置设计审计37/37通过（1个基准与36个错误变体），[逐项证据](evidence/isolation_probe_results.json)。真实网络/IAM测试为0。

执行器：[validate.py](evidence/validate.py)，参数 `--output` 写指定结果JSON；[isolation_probe.py](evidence/isolation_probe.py)只审计非运行配置设计及其错误变体，不解析秘密、不创建服务、不发网络请求。原始知识包、链接、来源、JSON、秘密模式与Git对象检查使用原有工具，未改校验逻辑来规避失败。

证据：[首次失败](evidence/validation_initial_failed.json)、[预验收](evidence/validation_preacceptance.json)、[验收后检查](evidence/validation_results.json)。首轮22/23，授权项校验误将六类已明确禁止的操作要求为至少七条；修正为逐类核对可见性/秘密/IAM/CI/其他仓库或账户/采购的边界，没有删除禁止项或放宽授权。失败原结果保留，复验另记。文件内容/前置/权限设计审查不能证明真实网络、TLS、DB角色、云IAM、外部登录、恶意扫描、消息投递、并发、备份恢复或成本已通过。没有新CI运行或正式资源操作；未知配置/人员/价格与真实服务缺口均保留。

M0-08在其精确合并HEAD的20/20和64合成检查是历史证据，不当作本轮重跑。秘密模式扫描也不能证明所有潜在私密事实均不存在，不能用它替代具体上传范围或外发授权。外部官方资料仅支持技术设计与已知限制，无法读取的微信正文没有补写。
