# AI Development Skills

[English](README.md)

面向 AI 编程助手的通用研发技能库，首批实现四个独立技能：

- `requirement-analysis`：需求分析、边界、风险和可验收标准。
- `development-planning`：代码影响、方案选择、任务依赖、验证和回退计划。
- `code-review`：基于证据定位缺陷，按 P0/P1/P2 分级。
- `test-generation`：设计并生成针对真实行为的测试，不生成 mock、stub 或占位测试。

## 安装与调用

将 `skills/` 下需要的完整技能目录复制到目标项目的 `.cursor/skills/`。保留内部 `references/`，存在同名目录时先比较，不覆盖本地改动。详见 [Cursor 安装说明](docs/installation.md)。

在 Cursor Agent 对话中输入 `/` 后选择技能，例如：

```text
/requirement-analysis 梳理导出功能需求，明确边界和验收标准。
/development-planning 根据这些需求制定任务计划，先不实现。
/code-review 审查当前未提交变更，报告有证据的缺陷。
/test-generation 为已确认缺陷补充回归测试，使用现有测试框架。
```

技能也可由 Agent 按描述选择。四个技能可独立使用，不要求顺序调用；衔接时只传递需求、任务及验证证据，不自动载入全部技能。见 [使用说明](docs/usage.md)。

## 结构与验证边界

`skills/<技能名>/SKILL.md` 包含 YAML 元数据和执行规则，`references/` 仅按需加载。技能内容不需要 build，也没有运行时包依赖。

格式遵循 [Agent Skills 规范](https://agentskills.io/specification)。Cursor 安装说明根据 [官方文档](https://cursor.com/docs/skills) 于 2026-11-27 核对；尚未完成实际客户端调用、其他 Agent 集成或跨操作系统验证，不承诺全平台兼容。本仓库未提供 Cursor Marketplace 安装包。

## 贡献与维护

参见 [贡献指南](CONTRIBUTING.md)、[变更日志](CHANGELOG.md) 和 [结构说明](docs/architecture.md)。后续可扩展技术设计、开发、排障等方向，但不创建未实现技能占位目录。

所有内容应保持技术栈中立，不含内部代码、业务数据、私有地址或凭据。

## 许可证

使用现有 [MIT LICENSE](LICENSE)，保留原版权声明。


## 风险驱动的研发交付

四个技能已吸收既有研发规则中的通用方法：按风险裁剪分析深度、最小变更与计划核对、七类审查维度、六维测试覆盖及自包含 QA 方案。正式计划与报告模板按需读取。变更风险与缺陷严重级别分别记录，保留项目自身的授权和审批约定。见 [规则整合说明](docs/rule-integration.md)。

## 维护校验

依赖未安装时先安装 `requirements-dev.txt`，然后运行 `python scripts/validate.py` 和 `python -m unittest discover -s tests -p "test_*.py" -v`。详见 [校验范围与限制](docs/validation.md) 和 [隔离行为场景](evaluations/scenarios.md)。自动检查验证结构与校验器自身，技能效果和客户端调用需要另外的实测记录。

[2026-12-04 隔离实测记录](evaluations/results-2026-12-04.md)
