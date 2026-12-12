# 案例：桌面数据表的单行与批量操作

关联能力：`desktop-web.table-row-actions`，见[能力正文](../capabilities/desktop-web/table-row-actions.md)。

## 场景

桌面表格需要兼顾打开记录、常用行操作、次要操作和多行处理。对照公开设计系统，判断哪些动作值得常显，哪些动作应进入菜单，以及选择状态如何改变工具栏。

## 官方示例实测（前轮记录）

| 来源 | 复现步骤 | 观察 |
| --- | --- | --- |
| [Ant Design · Selection and operation](https://ant.design/components/table/#table-demo-row-selection-and-operation) | 在该示例从未选择状态开始，Tab 聚焦一条记录的复选框，按 Space，查看批量操作可用性 | 选中后批量操作才启用 |
| [PatternFly · Table React Actions](https://www.patternfly.org/components/table/react/actions/) | 在带主操作和更多菜单的示例分别定位两个控件；聚焦菜单，用 Enter 打开，方向键移动，Esc 关闭 | 主操作与菜单独立。菜单关闭后焦点回到触发器 |

原浏览器、版本和精确日期未留存。初次整理时 PatternFly 静态抓取未返回正文。以下重测单独记录，无法据此断言历史版本发生了变化。

## 公开示例复测

2026-12-12 官方示例实测。桌面内置浏览器，视口 1280 × 720 CSS 像素，使用自动化点击和键盘输入，按页面控件状态、可访问性树及当前焦点核对。浏览器内核版本未记录。Ant Design 页面标示 6.7.3，PatternFly 独立示例未标明组件版本。

| 示例及起点 | 步骤 | 预期与实际 |
| --- | --- | --- |
| [Ant Design · Selection and operation](https://ant.design/components/table/#table-demo-row-selection-and-operation)，零选中 | 从表头复选框按 Tab 到首行，按 Space 两次。另用鼠标点选和取消第二行 | 通过。两条路径均从 Reload 禁用到启用，选中数显示 1，取消后恢复禁用 |
| [Ant Design · Expandable Row](https://ant.design/components/table/#table-demo-expand)，首行折叠 | 鼠标点首行展开按钮，再按 Enter 收起。检查标为 Not Expandable 的行 | 通过。展开后出现属于首行的补充文字，收起后消失，按钮状态同步。不可展开行无按钮 |
| [PatternFly · Actions](https://www.patternfly.org/components/table/react/actions/)，默认开关 | 从首行 Start 按 Tab 到 Kebab toggle，Enter 打开，先检查焦点，再按两次下方向键和 Esc。另用鼠标打开并按 Esc | 开关、移动和返回通过。键盘打开后焦点仍在触发器，第一次向下到 Some action，第二次到 Link action，Esc 回触发器。按 APG 首项初始焦点预期判为失败 |

复测限定于这些控件和输入。PatternFly 的初始焦点差异连续两次可见。若目标项目采用 APG 菜单按钮模式，应单测开启瞬间和稳定后的焦点。其他模式先核对其键盘约定。未执行菜单业务动作、批量提交、读屏和触屏测试。

## 官方文档与文档示例（复查于 2026-12-12）

- 多个行操作可进入菜单；有一个显著高频动作时，可单独外露它。见 [GitHub Primer · DataTable](https://primer.style/product/components/data-table/) 的 With multiple row actions。
- 溢出入口默认常显；密度需要时可在 hover 及键盘焦点时显露，并对触屏保留入口。见 [IBM Carbon · Data table guidelines](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines) 的 Overflow menu。
- 批量选择示例展示已选数量及批量按钮。示例呈现的是选中状态。见 [Shopify · Index table](https://shopify.dev/docs/api/app-home/latest/patterns/compositions/index-table) 的批量选择示例。

另核对 [W3C APG · Grid](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) 对普通表格和复合网格的焦点说明。[Disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/) 描述控制内容显隐的按钮。[Menu Button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/) 和 [Menu and Menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/) 支持菜单按键预期。模式指南无法证明某个组件版本已正确实现。

## 复核记录

2026-12-12 对照上列官方文档做场景推演。Carbon 同页另见 Expandable、Inline actions、Batch actions。以下取舍均为推断。

| 原判断 | 反例或边界 | 决定与复测预期 |
| --- | --- | --- |
| 没有子行就省去展开 | Carbon 允许展开补充信息。订单没有子单，客服仍需在列表中核对物流摘要 | 撤回子行这一必要条件。摘要可原位展开，只有跳转需求时用详情链接，无内容时无展开 |
| 多个低频动作归入菜单 | Primer 建议从菜单起步，Carbon 对少于三个选项建议直接显示图标按钮 | 限定。用相同的两个动作比较发现率、误点和列宽，图标难辨时试文字。遵循目标系统适用的约定 |
| 选中两行后仍可执行单行动作 | Carbon 批量模式要求停用单行图标和菜单 | 按模式验收。独占模式先退出批量再操作另一行，并用模式核对对象互不混淆 |
| Tab 遍历行内控件 | APG 的复合网格通常仅一个内部元素参与页面 Tab 顺序 | 普通表格保留原预期，网格改测方向键、格内操作及退出 |

## 适用性推断与验收

采用前核对目标组件版本、批量策略与输入方式。按[首轮验收](../capabilities/desktop-web/table-row-actions.md#首轮验收)分别检查鼠标、键盘和所用模式，视口、权限、空数据、读屏及触屏仍需目标界面验证。当前产品结果为「未执行」。
