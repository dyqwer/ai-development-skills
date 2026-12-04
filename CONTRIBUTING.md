# 贡献指南 / Contributing

欢迎通过 Issue 描述问题，再用范围明确的 PR 贡献修复或完整技能。无需为小型文档修正先建 Issue。

## 内容要求

- 使用 `skills/<lowercase-hyphen-name>/SKILL.md`，YAML 必含与目录一致的 `name` 和清晰、非空的 `description`。
- 明确适用请求、输入、执行流程、质量门禁与交付；保持技能可独立安装。
- 条件性详细内容放入 references，并从入口说明读取时机；不要创建空壳技能或堆积通用提示词。
- 保留用户范围与授权边界，不自动执行发布、推送或外部通信。
- 不提交公司内部代码、接口地址、数据库细节、凭据或用户数据。示例使用公开或脱敏资料，不引入 mock、stub 和占位实现。
- 尊重现有许可证；引入第三方内容时标明来源并确认许可，不复制受限资料。

## 提交前检查

1. 检查 Git 状态与差异，保留原有变更，不提交无关文件。
2. 根据 [Agent Skills 规范](https://agentskills.io/specification) 解析 YAML，检查命名、目录匹配、非空描述及相对链接目标。
3. 检查技能说明是否可执行、引用是否按需读取、输出是否区分事实和推断。新脚本必须实际运行验证，不以措辞匹配代替行为测试。
4. 按 [使用说明](docs/usage.md) 执行与改动相关的最小真实场景；记录输入、观察结果及未完成验证。无法验证客户端兼容时如实说明。
5. 中英文 README 保持功能与限制一致；更新 Unreleased 变更记录。

此文档工程没有 build 要求。不为文档修改安装业务依赖；不要把未经执行的检查标为通过。

## PR 与评审

说明问题、变更后行为、验证证据和限制。评审依据可复现问题和质量门禁，不要求为格式偏好增加复杂流程。版本标签与发布由维护者在实际准备好后决定，不在变更日志中虚构已发布版本。

## English summary

Keep each skill complete and independently installable. Validate YAML, names, links and realistic behavior; report checks that were not run. Preserve existing work and license terms. Keep bilingual README scope consistent, update Unreleased, and use the PR template. Never include private material, mock implementations or unverified compatibility claims. No build is required for this documentation package.

## 可重复的本地检查

提交前按 [校验说明](docs/validation.md) 运行仓库内校验器及其回归测试。改变技能行为时，执行相关 [隔离场景](evaluations/scenarios.md)，按 [判据](evaluations/rubric.md) 记录实际结果。不要用固定标题匹配代替行为验证，也不要把格式通过写成客户端调用通过。私有词清单必须留在仓库外。
