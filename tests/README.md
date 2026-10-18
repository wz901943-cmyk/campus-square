# 测试范围

smoke只验证当前工程骨架的健康/拒绝行为、未配置环境拒绝和worker未接入状态。quality在临时复制材料中验证需求关联、匿名字段、秘密输出、CI权限和失败退出行为。统一入口为 `uv run --locked --all-packages python scripts/quality.py`。

六层适用范围见 [.quality/requirements.json](../.quality/requirements.json)：当前运行工程单元/进程内健康接口、一个Flutter空壳组件及基础回归。Vue只检查格式、类型与构建，不宣称行为组件测试。数据库与端到端在当前空壳范围不适用，不以空目录或空用例记为通过。M0-10的241条业务用例全部仍not_run；真机、原生设备构建和性能未在本轮执行，也不生成业务覆盖率。
