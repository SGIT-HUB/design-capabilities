# 设计能力

用这套 Web 产品设计知识库评审交互方案，并把设计判断转成可以复现的验收步骤。人可以直接按任务查阅文档，AI 从 [AGENTS.md](AGENTS.md) 进入。

## 按任务查阅

| 任务 | 阅读位置 | 当前状态 |
| --- | --- | --- |
| 桌面表格中的详情入口、行操作、更多菜单、子行与批量处理 | [桌面 Web 表格行操作](capabilities/desktop-web/table-row-actions.md) · [公开案例](cases/table-row-actions-evidence.md) | 可用 |
| 触屏操作、移动布局、混合输入的触屏分支 | [移动与触屏](PROJECT_SPEC.md#移动与触屏) | 专项计划中，先按规格检查 |
| 信息架构、视觉层级、通用组件、设计落地验收 | [统一输出与验收](PROJECT_SPEC.md#统一输出与验收) | 专项计划中，先按通用流程处理 |

[能力索引](capabilities.json) 记录各项能力的稳定 ID、适用条件、排除条件和成熟度。只有 `ready` 有正式能力正文，`planned` 指向项目规格中的临时处理路径。

## 从一个评审问题开始

> 桌面订单表里，客服经常编辑订单，偶尔导出单条记录，还要批量归档。每行都需要展开箭头和更多菜单吗？

先确认是否有子行。没有子行就省去展开按钮。订单号链接打开详情，常用的「编辑」直接显示，低频操作可放入菜单。批量归档独立显示已选数量和作用范围。评审时用鼠标和纯键盘分别选择两行，检查菜单只影响当前行、批量归档只影响所选记录。没有可运行界面时将结果标为「未执行」。

如果同一任务主要在手机上完成，改走[触屏路径](PROJECT_SPEC.md#移动与触屏)，检查不悬停时能否找到操作，以及滚动是否会误触按钮。

## 使用与维护

```sh
git clone https://github.com/SGIT-HUB/design-capabilities.git
cd design-capabilities
python tools/validate.py .
python tools/validate.py --self-test
```

校验工具需要 Python 3.9 或更高版本，仅使用标准库。它会检查 UTF-8 文本、必需文件、能力索引、路由和 Markdown 相对链接。章节链接使用仓库现有的普通标题格式。外部链接和实际界面行为需要另行复核。

发布 ZIP 时，把仓库文件直接放在归档根目录，保留相对路径。可用 `python tools/validate.py ../design-capabilities.zip` 直接校验，无需解压。向 ChatGPT 项目添加散件时，保留入口、规格、索引和所选能力依赖的文件名与路径映射。

新增或修订能力请先看[项目规格](PROJECT_SPEC.md)和[维护约定](CONTRIBUTING.md)。记录观察时使用[案例模板](cases/TEMPLATE.md)，历史调整见[变更记录](CHANGELOG.md)。
