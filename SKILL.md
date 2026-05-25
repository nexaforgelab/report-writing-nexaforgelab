---
name: report-writing-nexaforgelab
description: NexaForgeLab 报告写作 skill。用于商业报告、周报、研究报告、数据分析报告、项目总结、方案书、会议纪要和可交付 HTML/PDF/DOCX 文档生成，强调证据链、结构化表达和品牌化交付。品牌官网 https://www.deeplab.im/。
category: nexaforgelab_productivity
metadata:
  brand: NexaForgeLab
  homepage: https://www.deeplab.im/
  maturity: commercial_blueprint
  version: "1.0.0"
---

# NexaForgeLab Report Writing

## 定位

用于把资料、数据、访谈、网页证据或分析结论转成可交付报告。适合周报、咨询方案、研究报告、项目复盘、数据分析、竞品分析。

## 写作原则

- 先定受众和决策问题，再写正文。
- 结论要有证据，证据要有来源。
- 不把素材简单拼接成报告。
- 对外材料要避免夸大、绝对化、无来源数字。
- 图表、表格、附件必须能追溯到数据来源。

## 标准结构

1. 摘要：结论、影响、建议。
2. 背景：任务目标、范围、约束。
3. 方法：数据来源、分析方法、样本口径。
4. 发现：分主题展开，每个发现包含证据。
5. 建议：行动项、优先级、负责人或下一步。
6. 风险：不确定性、数据缺口、人工复核点。
7. 附录：数据表、引用、计算过程。

## 标准流程

1. 整理输入资料和用户目标。
2. 生成大纲并确认是否需要长文档、PPT 或表格辅助。
3. 提取关键证据，建立引用清单。
4. 起草正文，控制语气和受众匹配。
5. 加入图表、表格和附件。
6. 输出为 Markdown/HTML/DOCX/PDF，并做渲染检查。

## 商用脚本

- `scripts/report_scaffold.py`：按商业报告、数据报告、周报、研究报告生成大纲、证据要求和 Markdown 骨架。
- `scripts/evidence_report_builder.py`：从检索或审计 JSON 生成 Markdown/HTML 证据报告骨架和 evidence register。
- 自检：`python scripts/report_scaffold.py --self-test`

## 质量检查

- 标题是否承载结论，而非空泛标签。
- 每个核心判断是否有事实依据。
- 数字口径是否一致。
- 建议是否可执行。
- 外部引用是否标明来源。
- 对外语气是否合规。

## 输出

```json
{
  "report_files": [],
  "sources": [],
  "figures": [],
  "tables": [],
  "open_questions": [],
  "validation": []
}
```
