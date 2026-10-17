# M0-03C｜两主题视觉参数候选及组件应用

**状态：可审查参数候选，未冻结、未获本轮具体视觉批准。** 用户批准的UIC-P01～03是标题/话题/人数产品规则，不涵盖本候选色值、字号或动效。下列值是助手在本次授权内给出的工程建议，不把旧推荐色或新深色方案追认为用户原决定；不新增UI图、不修改38张原图。

## 单位、字体和布局

所有logical_px为Flutter逻辑尺寸建议，与物理像素/截图px/rpx区分，不由941px原图反推设备比例。逻辑/物理单位依据[Flutter官方说明](https://api.flutter.dev/flutter/dart-ui/FlutterView/devicePixelRatio.html)。字体以平台系统中文字体运行时渲染为候选，不复制Windows字体；独立装饰字体缺许可时不打包。

48×48为候选最小命中区域，图标绘制可小于命中区，但区域不能重叠；此建议参考[Flutter可访问性清单](https://docs.flutter.dev/ui/accessibility)及[Android官方指南](https://developer.android.com/guide/topics/ui/accessibility/apps)，不是已通过iOS/Android设备验收或已批准设备预算。

最小行/底栏高度可以随文字增大；底栏内容高度另加实际安全区，禁止固定总高裁剪。页面、表单和弹层读取真实窗口/键盘/切口边界，遵循[SafeArea/MediaQuery说明](https://docs.flutter.dev/ui/adaptive-responsive/safearea-mediaquery)，不安装SDK或创建工程。

| 参数 | 候选值 / 单位 | 作用与限制 |
|---|---|---|
| space.base | 4 logical_px | 间距基数；不从截图px换算 |
| space.page | 16 logical_px | 页侧留白；窄屏/大字允许重排 |
| space.card | 16 logical_px | 卡片内边距；真实字号/内容可增长 |
| space.group | 12 logical_px | 组件组间距；不靠空白表达唯一结构 |
| radius.card | 20 logical_px | 卡片圆角；候选逻辑尺寸 |
| radius.button | 20 logical_px | 主按钮圆角；不改变触控命中区域规则 |
| radius.sheet | 24 logical_px | 面板上缘圆角；不遮挡可滚动内容 |
| stroke.default | 1.5 logical_px | 描边宽度；物理像素/抗锯齿后须实测 |
| touch.minimum | 48 logical_px | 最小触控宽和高；与实际图标尺寸分开；候选跨端目标非真机通过 |
| row.minimum | 56 logical_px | 常规行最小高度；最小值，字体放大后必须增高 |
| nav.minimum | 56 logical_px | 底栏内容最小高度；另加真实底部安全区，不锁固定总高度 |
| font.page_title | 22 logical_px | 页标题；系统字体缩放适用 |
| font.card_title | 18 logical_px | 卡片标题；允许换行 |
| font.body | 16 logical_px | 正文；跟随系统缩放，不烘焙进图片 |
| font.secondary | 14 logical_px | 辅助/字段说明；不以小号隐藏必要信息 |
| font.label | 16 logical_px | 按钮/字段标签；错误/标签可换行 |
| type.line_height | 1.5 multiplier | 正文/说明行高；仅排版候选，缩放后不能裁剪 |
| motion.press | 100 ms | 按压反馈；非性能预算；不承诺FPS/最低OS；减少动态效果仍保留文字与必要状态反馈 |
| motion.like | 160 ms | 轻量点赞反馈；非性能预算；不承诺FPS/最低OS；减少动态效果仍保留文字与必要状态反馈 |
| motion.sheet | 180 ms | 面板过渡；非性能预算；不承诺FPS/最低OS；减少动态效果仍保留文字与必要状态反馈 |
| motion.page | 200 ms | 页面过渡；非性能预算；不承诺FPS/最低OS；减少动态效果仍保留文字与必要状态反馈 |
| motion.success | 180 ms | 成功反馈；非性能预算；不承诺FPS/最低OS；减少动态效果仍保留文字与必要状态反馈 |
| motion.reduced | 0 ms | 减少动态效果下非必要位移动效；非性能预算；不承诺FPS/最低OS；减少动态效果仍保留文字与必要状态反馈 |

文字测试建议抽样1.0、1.3、2.0倍，**不是限制系统最大缩放**；真实文字、按钮、错误和标签允许换行/滚动。低性能/减少动态效果下非必要位移、弹跳和缩放时长取0，仍保留静态文字状态，不把它当作冻结的FPS预算。

## 两主题颜色角色

以下颜色为不透明候选。浅色沿用既有奶油/棕/橙方向；深色保持暖底和相同语义，不整体反色。error/success/pending/info必须同时有文字或必要形状，不只靠颜色。禁用按钮仍说明原因，不能用任意透明度让文字失去可读性。

| 语义角色 | 浅色候选 | 深色候选 |
|---|---|---|
| page | #FFF9EF | #211B18 |
| surface | #FFFEFA | #2E2521 |
| text | #4B3027 | #F8ECDD |
| secondary | #756C68 | #D4C1B5 |
| border | #4B3027 | #A88F7C |
| accent | #FF986B | #FFAE86 |
| on_accent | #4B3027 | #38241C |
| accent_soft | #FFE4D0 | #49352B |
| focus | #2F6486 | #9FD1F5 |
| error_fg | #A52931 | #FFB4AB |
| error_bg | #FDEBEC | #40201C |
| success_fg | #2E6235 | #BFDEA5 |
| success_bg | #E0F1C9 | #213421 |
| pending_fg | #7B4A09 | #FFD58A |
| pending_bg | #FFF0CF | #3B2E1A |
| info_fg | #2F6486 | #9FD1F5 |
| info_bg | #DDF1FC | #20333D |
| button_border | #4B3027 | #38241C |

主按钮使用accent/on_accent/button_border。浅色橙底与页面本身对比不足，依赖深色描边和文字识别；深色橙底与page有足够对比，可由填色识别边界。输入框border是独立角色，不机械复用于所有橙底控件。候选深棕按钮字与原图白字/渐变可能有差别，本轮只给出可审查的实现建议，原图及其最终确认状态不改。

## 指定配色的数学检查

按[W3C文本对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[非文本对比度](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)及[亮度定义](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance)，普通文字按4.5、适用非文本按3的参考阈值比较；不使用大字例外，不在比较前四舍五入。这里是参考校核，不声明App合规、图像对比或实际组件通过。

| 主题 / 前景与背景 | 用途 | 比值（显示4位） / 参考阈值 |
|---|---|---|
| light · text/page | text | 11.4482 / 4.5；达到 |
| light · text/surface | text | 11.8825 / 4.5；达到 |
| light · secondary/page | text | 4.8884 / 4.5；达到 |
| light · secondary/surface | text | 5.0738 / 4.5；达到 |
| light · on_accent/accent | text | 5.6849 / 4.5；达到 |
| light · text/accent_soft | text | 9.8559 / 4.5；达到 |
| light · error_fg/error_bg | text | 6.1698 / 4.5；达到 |
| light · success_fg/success_bg | text | 6.0367 / 4.5；达到 |
| light · pending_fg/pending_bg | text | 6.5886 / 4.5；达到 |
| light · info_fg/info_bg | text | 5.4934 / 4.5；达到 |
| light · focus/page | nontext | 6.0976 / 3；达到 |
| light · focus/surface | nontext | 6.3289 / 3；达到 |
| light · border/page | nontext | 11.4482 / 3；达到 |
| light · border/surface | nontext | 11.8825 / 3；达到 |
| light · button_border/accent | nontext | 5.6849 / 3；达到 |
| light · button_border/page | nontext | 11.4482 / 3；达到 |
| dark · text/page | text | 14.6065 / 4.5；达到 |
| dark · text/surface | text | 12.8558 / 4.5；达到 |
| dark · secondary/page | text | 9.7962 / 4.5；达到 |
| dark · secondary/surface | text | 8.6220 / 4.5；达到 |
| dark · on_accent/accent | text | 8.1061 / 4.5；达到 |
| dark · text/accent_soft | text | 9.8683 / 4.5；达到 |
| dark · error_fg/error_bg | text | 8.5811 / 4.5；达到 |
| dark · success_fg/success_bg | text | 9.0042 / 4.5；达到 |
| dark · pending_fg/pending_bg | text | 9.5099 / 4.5；达到 |
| dark · info_fg/info_bg | text | 8.0588 / 4.5；达到 |
| dark · focus/page | nontext | 10.4589 / 3；达到 |
| dark · focus/surface | nontext | 9.2054 / 3；达到 |
| dark · border/page | nontext | 5.5766 / 3；达到 |
| dark · border/surface | nontext | 4.9082 / 3；达到 |
| dark · button_border/accent | nontext | 8.1061 / 3；达到 |
| dark · accent/page | nontext | 9.4366 / 3；达到 |

32组指定配色数学值达到所列阈值，只覆盖已列角色组合，并不意味着任意交叉搭配都满足。旧M0-03B的三组低对比度诊断保留，白字橙底/橙字奶油底等不能直接当作已验证生产组合。首次深色通用border/橙底约1.6922不足3，已拆分button_border；失败记录保留在本轮仓库外执行证据，不修改旧报告。

## 既有16组件的应用索引

| 既有组件ID | 本候选的使用方式 |
|---|---|
| UIB-C01 | 底栏page背景，文字text/secondary；选中同时有文字/形状标记，不单用橙色小图标；focus用于辅助焦点。 |
| UIB-C02 | 搜索和公告用surface/text；分类选择用accent/on_accent及明确选中标记；信息来源标记不靠颜色。 |
| UIB-C03 | 卡片surface/text/secondary/border；状态标签使用相应前景/实底；照片不承担文字唯一背景。 |
| UIB-C04 | 匿名标识以text和明确名称呈现，无真实头像/昵称/主页；装饰色和读屏标签不能泄漏身份。 |
| UIB-C05 | 发布面板surface、标题text、分区border；关闭按钮命中区与安全区独立；固定七类无增删。 |
| UIB-C06 | 字段label/text、说明secondary、输入边界border、焦点focus、错误error_fg/error_bg；必填/错误用文字。 |
| UIB-C07 | 上传占位surface/border；处理/失败状态用pending或error语义，不改变附件私密用途或允许的对象权限。 |
| UIB-C08 | 主按钮accent/on_accent/button_border；浅色靠深描边区别页面，深色靠accent与page区别；禁用状态保留文字原因，不依赖降低透明度。 |
| UIB-C09 | 骨架只作加载占位，不以颜色冒充真实内容；空/失败/无权分别文字说明；焦点与重试文字可读。 |
| UIB-C10 | 详情正文surface/text，生命周期标签按状态映射；关闭/删除优先于旧缓存，不能因主题恢复受限按钮。 |
| UIB-C11 | 意向/待批用pending，明确确认用success；名额仍是服务端业务事实，不用绿色代表双方已完成。 |
| UIB-C12 | 评论surface/text/secondary；作者/匿名作者有明确标识；回复和点赞按钮具备名称/选择状态。 |
| UIB-C13 | 接收气泡surface/text，发送气泡accent_soft/text；发送中/失败文字与ACK事实一致，匿名上下文不变。 |
| UIB-C14 | 资料与真实统计用text/secondary；评价采用已批准口径，主题不改变零样本/资格/匿名聚合保护。 |
| UIB-C15 | 分享入口使用文字和合格主题配色；未获许可/资格的实际产物仍不能生成分发，原P1要求未取消。 |
| UIB-C16 | 反馈/必要后台文字与状态同前；保持敏感字段私密，不以主题或表格样式变更读取权限。 |

## 既有30状态的颜色角色与非颜色线索

| 状态 | 语义角色 / 前景 / 背景 | 非颜色要求 |
|---|---|---|
| UIB-S01 · ready | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S02 · pristine | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S03 · loading | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S04 · refreshing | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S05 · paging | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S06 · empty | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S07 · invalid | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S08 · submitting | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S09 · uncertain | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S10 · success | success / success_fg / success_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S11 · review_pending | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S12 · review_rejected | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S13 · forbidden | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S14 · session_expired | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S15 · network_error | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S16 · upload_failed | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S17 · unavailable_content | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S18 · completed | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S19 · expired | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S20 · deleted | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S21 · full | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S22 · intent_pending | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S23 · intent_rejected | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S24 · application_confirmed | success / success_fg / success_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S25 · blocked | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S26 · reconnecting | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S27 · msg_pending_ack | pending / pending_fg / pending_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S28 · msg_server_received | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S29 · frozen | error / error_fg / error_bg | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |
| UIB-S30 · policy_pending | neutral / text / surface | 状态名称/说明文字及必要图形；匿名身份与权限不依赖配色 |

主题改变不改变身份、匿名、审核、名额或业务事实。结果未知、已发送、申请确认、普通帖完成、双方完成/评价资格仍遵循[M0-03B状态规范](M0_03B_STATE_AND_ROLE_SPEC.md)；policy_pending只是文档交接标记，不新增上线占位功能。

## 后续真实验证方法（全部not_run）

逐个组件检查浅/深两主题、大字与长标签、键盘/安全区、横向或窄窗口、焦点/读屏、禁用/选中/错误、匿名辅助标签、减少动态效果。记录构建/OS/设备/字体设置、真实颜色与透明度、预期/实际及证据。渐变和背景图要按最不利实际区域复核，不能用本表不透明纯色结果替代。没有运行页面或截图对比，不冻结最低OS、字体文件、SDK版本、设备或性能预算。

机器值与原值计算：[参数台账](../reviews/M0-03C/evidence/visual_parameters.json)、[对比度结果](../reviews/M0-03C/evidence/contrast_results.json)。
