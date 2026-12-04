# 校验与行为验收 / Validation

技能内容无需 build。维护工具另外使用 Python 和固定版本 PyYAML，见 [开发依赖](../requirements-dev.txt)。已在 Windows、Python 3.8.5、PyYAML 6.0.3 下运行；其他环境以实际运行记录为准。CI 配置使用 Python 3.13，但添加配置不代表远程运行成功。

## 本地检查

从仓库根目录执行。依赖已具备时无需重复安装；需要安装时建议使用独立环境。

```text
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests -p "test_*.py" -v
```

校验器默认为脚本所在仓库，也可传入另一个完整仓库根目录。退出码 0 为通过，1 为发现问题；命令参数或外部清单无法解析时失败退出。工具只读，不自动修复内容。

检查范围：

- 技能入口存在、YAML 可解析且无重复键、标准字段及类型、名称与文件夹匹配、非空描述、正文存在。
- UTF-8 文本、未完成的脚手架标记、仓库内 Markdown 相对链接及技能独立包边界。
- 通用私钥标记、部分显式凭据赋值和本地/私网 HTTP 地址；诊断不输出命中的原文。
- 按需加入的外部敏感词清单，用于检查只对项目所有者已知的私有标识。

校验遵循 [Agent Skills 规范](https://agentskills.io/specification) 的核心元数据要求，并额外采用本仓库的 ASCII 小写命名、入口不超过 500 行和独立包约束。

## 私有标识检查

在仓库外维护 UTF-8 JSON 字符串数组，放入需要拦截的公司名、私有标识或其他精确片段；不要把这份清单提交进开源仓库。然后执行：

```text
python scripts/validate.py --denylist ../private-skill-denylist.json
```

缺失、空白条目或格式错误会阻止检查继续，不会静默跳过。清单中的文字不会回显到错误信息。

## 自动检查

[GitHub 工作流](../.github/workflows/validate.yml) 在 push、PR 或手动触发时运行相同校验和校验器测试，仅申请读取仓库的权限，不提交、发布或修改远程内容。首次远程运行仍需维护者将改动提交并推送；本次工作不执行该操作。

工作流的 Action 用法依据 [checkout](https://github.com/actions/checkout) 与 [setup-python](https://github.com/actions/setup-python) 官方说明配置，于 2026-12-04 核对。远程工作流是否通过，以 GitHub 实际运行记录为准。

## 行为验收

使用 [隔离场景](../evaluations/scenarios.md) 和 [真实小型函数](../evaluations/taskboard.py)，完成需求、规划、含缺陷/无缺陷审查、测试生成任务，再按 [判据](../evaluations/rubric.md) 评估。

评估时把任务与判据分开，先完成任务再评分。所有代码执行在仓库外的隔离副本内；真实函数与变异函数使用同一组测试。保存原始输出、命令、退出状态、环境和限制，结果可汇总到版本记录，不将其称为全平台保证。

## 检查限制

静态检查不能证明模型遵循技能，技能行为评估不能证明 Cursor 自动发现或安装成功。示例函数测试也不能代表所有业务域。

Markdown 检查支持普通内联链接、显式引用和已定义的简写引用，忽略代码块/行内代码；不验证远程链接可达性、标题锚点、HTML 链接或任意 Markdown 扩展语法。复杂含嵌套括号的链接应人工复核。

敏感信息规则是有限的启发式检查，可能误报或漏报；不扫描 Git 历史，也不替代人工检查或专用密钥扫描。原项目专用标识仅通过外部清单检查，仓库内不保存这些词。

## English quick reference

Install `requirements-dev.txt` only when needed, then run the validator and unittest commands above. Validation is read-only and covers package metadata, supported local Markdown links and limited disclosure patterns. An optional external JSON denylist checks private identifiers without storing them in public source. CI performs static checks and validator regression tests; skill behavior and client discovery require separate evaluation evidence.

[2026-12-04 隔离实测记录](../evaluations/results-2026-12-04.md)
