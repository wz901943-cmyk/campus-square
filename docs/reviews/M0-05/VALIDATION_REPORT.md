# M0-05｜验证状态与适用范围

实际结果见[evidence/validation_results.json](evidence/validation_results.json)；命令、环境和复核范围由本轮记录。未执行检查不得先填通过，最终委托验收在实际检查完成后单独记录。

检查包括来源摘录/哈希、角色/规则/场景关系、敏感权限门禁与原台账、知识包18源正文与索引、Markdown本地链接/锚点、JSON、秘密模式、历史字节保护、Git差异和完整性，以及少量临时数据破坏对文档检查的阻断验证。检查不执行真实权限引擎、HTTP/WS、登录、数据库、文件访问或MFA，不代表六层业务、安全、设备、性能、合规或上线通过。

隔离工作区初建的本地git clone因Windows MSYS NtCreateDirectoryObject权限错误失败，未修改全局凭据/安全设置；随后复制已存在Git对象至独立新仓库，核对远端精确main提交及tree SHA后检出。原工作区不改；此失败如实记录，不称网络/clone成功。

最终提交HEAD、远端分支tree及PR状态另在本地只读复验结果中核对，避免把报告自身提交SHA预写进仓库造成自引用。历史M0-03/04检查不冒充本轮新运行。

首次检查10/12组通过：来源表TASK-05摘录范围收窄后导航摘要未同步，以及来源链接多退一层/结果文件尚未生成导致链接组失败。已同步导航摘要、修正相对路径并建立明确not_run结果占位，未改检查规则或历史来源；[首次失败原记录](evidence/validation_initial_failed.json)保留。修复后的实际结果另见最终记录。

## 实际命令与计数

- Windows / Python 3.12.3 / UTF-8；使用现有检查函数，没有安装应用依赖、启动数据库或运行客户端。
- `python scripts/build_chatgpt_pack.py`、`python scripts/check_knowledge.py`：实际执行；另用原检查函数核对18源正文与哈希。
- `python docs/reviews/M0-05/evidence/validate.py --output docs/reviews/M0-05/evidence/validation_preacceptance.json`：12/12组通过；11/11内存文档漂移负例被拒绝。预验收报告保留并绑定验收，不倒写最终提交。
- 14个既有仓库3470个跟踪文件与34份原始来源：内容、mtime、HEAD/状态未变，[保护摘要](evidence/protected_workspaces.json)保留前后清单摘要。新仓库基准473文件中467原样，5份活动文档旧正文逐字节保留；知识包另刷新。
- 验收记录完成后，增加保护摘要检查并运行最终13组检查；只有实际通过后才将结果写入最终报告。最终暂存/提交及远端HEAD只读复验另存本地，不将预验收12组冒称最终13组。

限制：外链未全量HTTP探测；模式扫描不能证明绝无所有类型的私密事实；没有真实账号、权限服务、MFA、下载、WS、后端越权或业务并发测试。67是不同书面场景数，69是来源项数，均不代表业务用例已通过。
