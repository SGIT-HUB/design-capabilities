# 案例：查找导出文件与重试失败任务

2026-12-12 查阅下列官方文档。场景、数据和候选方案均为推断。未运行外部示例，未使用实际产品或用户数据。

## 场景

假设订单页提供「新建导出」，文件生成后可跨会话取回。用户从首页找昨天的文件，再处理一条失败记录。测试数据为「订单明细－东区」已完成、「订单明细－西区」失败、「订单明细－北区」处理中。旧方案假设只有订单页弹窗能找历史，成功与失败仅靠红绿圆点区分，悬停才出现重试。

## 信息架构

关联 [`web.information-architecture`](../capabilities/web/information-architecture.md)。

- 官方文档：[GOV.UK Service navigation](https://design-system.service.gov.uk/components/service-navigation/) 介绍跨区域导航。[Breadcrumbs](https://design-system.service.gov.uk/components/breadcrumbs/) 区分层级路径和线性进度。[W3C 3.2.3](https://www.w3.org/WAI/WCAG22/Understanding/consistent-navigation.html) 说明重复导航的相对顺序及用户主动调整的例外。
- 推断：若多个业务区域都产生导出，试用「首页 → 导出记录 → 昨天 → 东区 → 下载」，订单页新建后链接到同一记录。返回保留日期。若只处理当前订单且很少回访，先试订单页内历史，避免额外顶层入口。
- 反例检查：分别让用户找昨天的文件、创建新文件。若反复把「导出记录」理解为创建入口，复查用词和归属。尚无用户查找结果。

## 视觉层级

关联 [`web.visual-hierarchy`](../capabilities/web/visual-hierarchy.md)。

- 官方文档：[GOV.UK Button](https://design-system.service.gov.uk/components/button/) 建议避免多个默认主按钮争夺注意力。W3C 对 [颜色传意](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)、[文本对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 和[内容重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) 分别说明条件和例外。必须保留二维关系的数据表可单独考虑，不能据此豁免整页。
- 推断：文件名保留地区差异，东区显示「已完成 · 下载」，西区显示「失败 · 生成超时 · 重试」，北区显示「处理中」。取消颜色后仍能区分。若用户主要按时间批量查找，比较按日期分组与按状态分组，记录找错文件的次数。

## 组件状态

关联 [`web.component-design`](../capabilities/web/component-design.md)。

- 官方文档：[W3C APG Button](https://www.w3.org/WAI/ARIA/apg/patterns/button/) 区分动作与导航。[Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) 说明焦点移动、关闭和返回。[W3C 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) 说明辅助技术如何在无需移动焦点时获取状态消息。
- 推断：文件已有地址时提供下载链接。明确失败的西区任务用「重试」按钮，执行时报告「西区正在重试」。若只是客户端超时，先核对任务状态。需要覆盖已有文件时才考虑增加确认，取消后保留原文件。若允许多个任务并发，检查迟到的西区响应不会改变北区。

## 触屏操作

关联 [`mobile-web.touch-interaction`](../capabilities/mobile-web/touch-interaction.md)。

- 官方文档：WCAG 2.2 的 [2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) 以 24 × 24 CSS 像素为 AA 指针目标尺寸基准，另有间距、等效控件、行内、用户代理控制和必要性例外。间距判断以小目标边界框中心的直径 24 CSS 像素圆检查与其他目标及其他小目标对应圆的相交情况。图标本身宽度不足以判定。
- 官方文档：[2.5.2](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation.html) 涉及指针取消。[2.5.1](https://www.w3.org/WAI/WCAG22/Understanding/pointer-gestures.html) 和 [2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) 分别讨论路径或多点手势和拖动的单指针替代，适用时需核对各自例外。
- 推断：触屏直接显示西区的重试按钮。若空间不足，试用有明确名称的操作入口。让手指从按钮处开始滚动，再单独点按一次，预期只发起一次重试。若误点仍多，即使尺寸符合基准也应比较增大间距与移动次要操作。

## 交付验收

关联 [`web.design-acceptance`](../capabilities/web/design-acceptance.md)。

官方文档：[W3C Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/) 说明工具检查需要人工判断配合。[2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) 关注键盘聚焦的组件被作者内容完全遮挡。本案例另检查操作文案是否能看全。

下表为首次推演。若旧稿要求悬停才显示，忠实实现旧稿仍可能阻断触屏任务。应先修订触屏要求，再用同样的数据复测。

| 环境与步骤 | 预期 | 实际与结果 |
| --- | --- | --- |
| 仅按上述文字去掉颜色和悬停线索 | 能从名称和文字判断哪个区域可重试 | 推演通过。旧描述缺少独立线索，新描述可定位西区。仅覆盖文字条件 |
| 桌面鼠标从首页找昨天的东区文件并下载 | 文件与日期匹配，返回后保留筛选 | 无运行版本，未执行 |
| 桌面纯键盘激活西区重试两次，等待响应 | 处理中焦点可辨，只有一个任务，北区不变 | 无运行版本，未执行 |
| 触屏滚动后点按西区重试，模拟响应丢失 | 滚动不提交，点按后可核对结果，不重复创建任务 | 无目标设备与实现，未执行 |

首次判断适用于可异步取回的文件。若改为即时下载且不保留历史，撤去历史入口和后台重试的假设，重新检查下载失败后的恢复路径。
