# 工程结构 / Structure

`skills/` 是唯一技能源码目录，当前只含四个完整技能。每个技能以同名文件夹及 `SKILL.md` 为入口，YAML 中的 `name` 和 `description` 用于发现与匹配；不加入客户端专属字段以暗示执行权限。

`references/` 保留在所属技能内，保证单独复制后仍能读取。只有正文明确指向的条件发生时才读取对应文件。没有实际用途时不增加 scripts、assets 或空目录。

`docs/` 维护安装、使用与结构说明；根目录维护双语 README、贡献指南、日志和原有许可证；`.github/` 提供问题和 PR 模板。

后续新增技能应通过相同格式、链接、证据和行为检查。需求分析、规划、审查、测试通过产物编号衔接，不通过隐式依赖绑定。

The source of truth is `skills/`. Installation copies complete independent packages into a client's discovery directory. Client integration is documented separately and must be tested before compatibility is claimed.

## 维护与评估文件

`scripts/validate.py` 是只读静态校验入口，`tests/` 检验校验器对真实损坏包的处理，`requirements-dev.txt` 仅供维护工具使用。`evaluations/` 保存可重复的技能行为任务、真实示例函数及单独判据；评估执行产物放仓库外。自动检查配置位于 `.github/workflows/`，不参与技能安装。
