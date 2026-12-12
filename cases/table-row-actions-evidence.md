# 案例：桌面数据表的单行与批量操作

关联能力：`desktop-web.table-row-actions`，见[能力正文](../capabilities/desktop-web/table-row-actions.md)。

## 场景

桌面表格需要兼顾打开记录、常用行操作、次要操作和多行处理。对照公开设计系统，判断哪些动作值得常显，哪些动作应进入菜单，以及选择状态如何改变工具栏。

## 官方示例实测（前轮记录）

| 来源 | 复现步骤 | 观察 |
| --- | --- | --- |
| [Ant Design · Selection and operation](https://ant.design/components/table/#table-demo-row-selection-and-operation) | 在该示例从未选择状态开始，Tab 聚焦一条记录的复选框，按 Space，查看批量操作可用性 | 选中后批量操作才启用 |
| [PatternFly · Table React Actions](https://www.patternfly.org/components/table/react/actions/) | 在带主操作和更多菜单的示例分别定位两个控件；聚焦菜单，用 Enter 打开，方向键移动，Esc 关闭 | 主操作与菜单独立。菜单关闭后焦点回到触发器 |

记录来自前一次公开示例调研，原浏览器、版本和精确日期未留存。本次整理复查了公开资料，并未重跑这两组键盘交互。PatternFly 页面可定位，静态抓取未返回正文。上述观察只覆盖所走过的示例路径。

## 官方文档与文档示例（复查于 2026-12-12）

- 多个行操作可进入菜单；有一个显著高频动作时，可单独外露它。见 [GitHub Primer · DataTable](https://primer.style/product/components/data-table/) 的 With multiple row actions。
- 溢出入口默认常显；密度需要时可在 hover 及键盘焦点时显露，并对触屏保留入口。见 [IBM Carbon · Data table guidelines](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines) 的 Overflow menu。
- 批量选择示例展示已选数量及批量按钮。示例呈现的是选中状态。见 [Shopify · Index table](https://shopify.dev/docs/api/app-home/latest/patterns/compositions/index-table) 的批量选择示例。

## 适用性推断与验收

对有明确高频动作的桌面任务，考虑独立外露该动作，次要操作进入菜单。没有子行时省去展开控件，有子行时把展开与业务操作分开。批量模式应让用户看懂处理对象和选中数量。鼠标、键盘、触屏各有自己的发现与操作条件；本案例支持桌面方案的设计判断，产品视口、权限、空数据、读屏以及触屏仍需在目标界面验证。首测按[能力正文](../capabilities/desktop-web/table-row-actions.md)执行，当前产品结果为「未执行」。
