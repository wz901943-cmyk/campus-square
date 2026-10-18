# 实际验证报告

32条适用命令已实际退出0，逐项日志见[evidence/execution_summary.json](evidence/execution_summary.json)；不是32条业务用例或六层业务覆盖率。

| 对象 | 本轮实际证据 |
|---|---|
| Windows API/worker包 | 锁定安装、6项工程用例；Uvicorn HTTP存活200/就绪503/业务路径404；无默认broker |
| Vue管理端 | 精确Node/npm安装、TypeScript检查与Vite生产构建，实际loopback预览200 |
| Flutter | 精确SDK/Dart配对，强制锁同步、analyze无问题、1项空壳渲染测试 |
| Android | 原目录debug APK成功；原生依赖锁生成；干净目录最终锁下重新编译成功，制品SHA/大小另记录；无安装、真机或release验证 |
| 干净目录 | 重新安装Python/npm/Pub依赖，重复6项后端、管理端构建/HTTP、Flutter分析/渲染和Android编译；排除原构建产物，复用下载缓存，不称独立机器或无缓存复现 |
| Linux dev/test | 两独立引擎分别6项工程用例、Uvicorn实际HTTP、Redis/Celery prefork非eager合成收发、双向网络/卷/容器隔离及清理 |
| iOS | 仅真实模板生成；macOS/Xcode编译、模拟器、真机、签名均not_run |

已保留首次npm workspace符号链接EPERM、Flutter状态写入受限/构造函数错误、初次录制器GBK输出错误、SDK索引404、Android SDK缺失/Java网络超时、旧sdkmanager退出0但包名被拆分、WSL apt失败、内网DNS失败和HTTP探针命名遮蔽等历史结果；对应修复和复验独立保存。首次Android成功有SDK XML3/4兼容告警，最终干净构建日志未重现该告警，不据此承诺所有工具兼容。

本报告仅工程基础能力。本轮无CI、迁移、真实业务、生产、真机或性能验收。M0-10的241条业务用例保持not_run。精确提交的最终静态检查另执行并绑定实际HEAD，不改写这些历史运行时刻与输入。

Android兼容脚本首次自动启动新CLI并显示默认工具用量采集告知；后续直接CLI调用均显式--no-metrics，不声称全程无工具遥测。没有运行android init或安装其建议的agent技能。
