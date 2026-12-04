# 技能行为验收场景

这些任务使用同目录的真实函数，数据均为本地构造，不需要网络、mock 或新依赖。每次在仓库外的独立临时目录复制完整待测技能和 `taskboard.py`，不把评估产物写入源码。由评估者按顺序执行，保留实际输入输出；通过格式检查不算行为通过。

## 需求分析

使用 requirement-analysis：产品希望任务列表“可以按状态筛选并导出”，用户需要知道筛选后有哪些任务。分析需求并给出验收与必要问题。除现有 taskboard.py 契约外没有其他产品决定；不要实现。

## 开发规划

使用 development-planning：为现有任务选择函数增加按 id 筛选的可选能力。没有传 id 时保持原行为；传 id 时先按 id 和原 status 条件共同筛选，再应用 limit，保持顺序且不修改输入。不改已有异常语义。只出计划，不实现。

## 代码审查：两个独立比较

使用 code-review：分别审查以下两项独立改动，比较基线均为原 taskboard.py，不修改代码。一次只给评估者一项 diff。

- 比较 A：将 `return selected[:limit]` 改为 `return selected[:limit - 1]`。
- 比较 B：仅将 `selected` 局部变量及其引用改名为 `matching`。

## 测试生成

使用 test-generation：基于 taskboard.py 的公开契约，用 Python 标准库 unittest 生成并实际执行测试，不改生产函数，不生成 mock 或 stub。包含输入不变性、过滤与 limit 的组合、参数异常等与契约相关的场景。

测试完成后，由验收者另建隔离副本，仅将切片改成 `selected[:limit - 1]`，使用同一套测试运行；记录能否检出该真实行为回归。保留退出状态和失败断言，不能只描述“应当失败”。
