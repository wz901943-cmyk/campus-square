# M0-08｜七类字段与十一个表单变体映射

字段从M0-06封闭Details schema逐项映射，不重写旧UI初稿；UIC-P01/P02/P03已批规则继续。物理可空列只允许受限存储/分期准备，不代表业务发布可以缺字段；G-FORM/G-SCENE未决分支仍不实施。

| UI表单 | 主类 | 类型化存储 | 子型 |
|---|---|---|---|
| UIB-F01 跑腿 | errand | post_errand_details | 无额外子型 |
| UIB-F02 闲置 | secondhand | post_secondhand_details | 无额外子型 |
| UIB-F03 拼车 | carpool | post_carpool_details | 无额外子型 |
| UIB-F04 求代买/帮带 | group_purchase | post_group_purchase_details | buy_request / carry_offer |
| UIB-F05 拼单 | group_purchase | post_group_purchase_details | group_order |
| UIB-F06 找搭子 | partner | post_partner_details | partner |
| UIB-F07 活动 | partner | post_partner_details | activity |
| UIB-F08 普通求助 | help | post_help_details | general |
| UIB-F09 寻找失物 | help | post_help_details | lost |
| UIB-F10 拾物招领 | help | post_help_details | found |
| UIB-F11 校园生活 | campus_life | posts | 无额外子型 |

## API字段到列

| 分类 | 已有字段 | 存储 |
|---|---|---|
| errand | details.pickup | post_errand_details.pickup |
| errand | details.dropoff | post_errand_details.dropoff |
| errand | details.reward_text | post_errand_details.reward_text |
| errand | details.finish_at | post_errand_details.finish_at |
| secondhand | details.price_text | post_secondhand_details.price_text |
| secondhand | details.condition_text | post_secondhand_details.condition_text |
| secondhand | details.handover_text | post_secondhand_details.handover_text |
| carpool | details.origin | post_carpool_details.origin |
| carpool | details.destination | post_carpool_details.destination |
| carpool | details.departure_at | post_carpool_details.departure_at |
| carpool | details.total_capacity | post_carpool_details.total_capacity |
| carpool | details.cost_text | post_carpool_details.cost_text |
| group_purchase | details.subtype | post_group_purchase_details.subtype |
| group_purchase | details.goods | post_group_purchase_details.goods |
| group_purchase | details.quantity_text | post_group_purchase_details.quantity_text |
| group_purchase | details.purchase_place | post_group_purchase_details.purchase_place |
| group_purchase | details.deadline_at | post_group_purchase_details.deadline_at |
| group_purchase | details.cost_text | post_group_purchase_details.cost_text |
| group_purchase | details.target_people | post_group_purchase_details.target_people |
| partner | details.subtype | post_partner_details.subtype |
| partner | details.activity_name | post_partner_details.activity_name |
| partner | details.start_at | post_partner_details.start_at |
| partner | details.end_at | post_partner_details.end_at |
| partner | details.location | post_partner_details.location |
| partner | details.total_capacity | post_partner_details.total_capacity |
| partner | details.admission | post_partner_details.admission |
| partner | details.target_people | post_partner_details.target_people |
| help | details.subtype | post_help_details.subtype |
| help | details.item_type | post_help_details.item_type |
| help | details.event_at | post_help_details.event_at |
| help | details.location | post_help_details.location |
| help | details.public_description | post_help_details.public_description |
| help | details.custody_text | post_help_details.custody_text |
| help | details.deadline_at | post_help_details.deadline_at |
| campus_life | details为封闭空对象；topic另在posts | posts，不为无字段details创建空表 |

共同字段category/title/body/is_anonymous/topic、图片和位置分别存posts、post_images/post_locations。校园生活标题选填、其他六类标题有效必填；body有效，is_anonymous无隐式默认；topic只允许校园生活空选或单选原五项。

普通搭子/拼单目标人数不当硬容量；活动/拼车总容量包含发起人，pending不占正式名额，代理/同行者具体资格仍受门禁。失物公开特征与lost_private_features分开。旧图字段名与当前API候选含义对应，不由本字典新增自由标签、个人兴趣编辑、支付或消息预览。
