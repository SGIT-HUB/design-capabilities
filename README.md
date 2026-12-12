# 设计能力

用这套 Web 产品设计知识库评审交互方案，并把设计判断转成可以复现的验收步骤。人可以直接按任务查阅文档，AI 从 [AGENTS.md](AGENTS.md) 进入。

## 按任务查阅

从五个设计领域中找到要解决的问题，再打开对应专题。比如想决定订单表里「编辑」按钮放在哪里，可以沿 **交互设计 → 数据表格 → 行操作** 查找。

- **信息架构**
  - [页面归属与任务路径](capabilities/web/information-architecture.md) · 用户找不到页面，或不清楚内容该放在哪里。
- **视觉设计**
  - [视觉层级](capabilities/web/visual-hierarchy.md) · 错误不易察觉、页面主次不清、缩放后内容被挤掉。
- **交互设计**
  - 数据表格
    - [行操作（桌面 Web）](capabilities/desktop-web/table-row-actions.md) · 决定如何打开记录、编辑当前行、展开补充信息和批量处理。见[公开案例](cases/table-row-actions-evidence.md)。
    - 排序与筛选、分页与加载 · 暂无独立专题。批量操作目前由行操作专题覆盖。
  - [触屏交互](capabilities/mobile-web/touch-interaction.md) · 在没有悬停的条件下发现和执行操作，处理滚动误触与混合输入。
  - 表单交互、导航交互 · 暂无独立专题。
- **组件设计**
  - [通用组件的状态与交互](capabilities/web/component-design.md) · 统一组件状态、异步反馈与焦点去向。
- **设计验收**
  - [设计落地验收](capabilities/web/design-acceptance.md) · 核对设计稿和实现，复现缺陷及回归验证。

[能力索引](capabilities.json) 记录各项能力的稳定 ID、适用条件、排除条件和成熟度。只有 `ready` 有正式能力正文，`planned` 指向项目规格中的临时处理路径。尚未登记的方向按[专题选择规则](PROJECT_SPEC.md#设计领域与专题选择)处理。

## 从一个评审问题开始

> 桌面订单表里，客服经常编辑订单，偶尔导出单条记录，还要批量归档。每行都需要展开箭头和更多菜单吗？

先判断是否需要在列表里核对额外信息。即使没有子行，也可能需要就地查看物流摘要。只有跳转需求时用订单号链接打开详情。常用的「编辑」直接显示，「导出」能否并列要看列宽和设计系统。批量归档显示已选数量和作用范围。用鼠标和纯键盘分别选择两行，检查批量归档只影响所选记录，单行操作按约定停用或只影响对应行。没有可运行界面时将结果标为「未执行」。

如果同一任务主要在手机上完成，改走[触屏路径](capabilities/mobile-web/touch-interaction.md)，检查不悬停时能否找到操作，以及滚动是否会误触按钮。另见[从查找导出记录到失败重试](cases/export-tasks.md)，按问题查阅对应小节。

## 旧建议还能用吗

先看专题的复核条件和未决问题，再看证据能否覆盖当前场景。发生冲突时按[建议的适用性与复核](PROJECT_SPEC.md#建议的适用性与复核)比较原方案和反例。[表格展开的修订记录](cases/table-row-actions-evidence.md#复核记录)展示了如何撤回过窄的前提，同时保留有效部分。

## 使用与维护

```sh
git clone https://github.com/SGIT-HUB/design-capabilities.git
cd design-capabilities
python tools/validate.py .
python tools/validate.py --review .
python tools/validate.py --self-test
```

校验工具需要 Python 3.9 或更高版本，仅使用标准库。它会检查 UTF-8 文本、必需文件、能力索引、路由和 Markdown 相对链接。章节链接使用仓库现有的普通标题格式。外部链接和实际界面行为需要另行复核。

`--review` 对目录或 ZIP 额外检查正式专题的复核记录，先列出有待复核事项的专题，组内按日期从早到晚排列。清单供人工复查，工具离线运行，不会自动判定建议过时或更新日期。

发布 ZIP 时，把仓库文件直接放在归档根目录，保留相对路径。可用 `python tools/validate.py ../design-capabilities.zip` 直接校验，无需解压。向 ChatGPT 项目添加散件时，保留入口、规格、索引和所选能力依赖的文件名与路径映射。

新增或修订能力请先看[项目规格](PROJECT_SPEC.md)和[维护约定](CONTRIBUTING.md)。记录观察时使用[案例模板](cases/TEMPLATE.md)，历史调整见[变更记录](CHANGELOG.md)。
