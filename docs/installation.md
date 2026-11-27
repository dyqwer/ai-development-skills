# Cursor 安装 / Installation

## 本地项目安装

仓库的 `skills/` 是分发目录，不是自动发现位置。将选中的完整技能文件夹复制到实际开发项目的 `.cursor/skills/`。无需修改全局设置，无需 build。

以下 Windows PowerShell 示例从当前已克隆仓库安装一个技能。将目标路径替换为真实项目目录；源路径也应指向你的克隆位置。脚本遇到已存在的目标时停止，不覆盖更新。

```powershell
$sourceRepo = 'D:\工具\ai-development-skills'
$targetProject = 'C:\path\to\your-project'
$skillName = 'requirement-analysis'
$sourceSkill = Join-Path $sourceRepo "skills\$skillName"
$skillRoot = Join-Path $targetProject '.cursor\skills'
$destination = Join-Path $skillRoot $skillName
if (-not (Test-Path -LiteralPath $targetProject -PathType Container)) { throw 'Target project does not exist' }
if (-not (Test-Path -LiteralPath (Join-Path $sourceSkill 'SKILL.md') -PathType Leaf)) { throw 'Source skill is missing' }
if (Test-Path -LiteralPath $destination) { throw 'Skill already exists; compare before updating' }
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
Copy-Item -LiteralPath $sourceSkill -Destination $destination -Recurse
```

对另外三个技能，分别修改 `$skillName` 后重复。需要项目可复现安装时，将复制的技能按项目政策纳入版本控制。用户级安装可复制到 `~/.cursor/skills/`；它影响其他项目，本指南默认采用项目级安装。

## 验证发现与调用

用 Cursor 打开目标项目；如未发现技能，重新打开项目或会话。输入 `/` 并搜索技能名称，再执行一个范围明确的小任务。确认实际读取的技能是目标版本，且它能按内部相对链接找到参考资料。

如果没有出现，检查目录是否为 `.cursor/skills/<name>/SKILL.md`、是否多嵌套了一层、frontmatter 是否完整、同名技能是否重复安装，以及当前客户端是否支持 Agent Skills。不要把四个入口合并到一个文件。

## 更新与卸载

更新前记录上游版本或提交、备份本地修改并比较整个技能文件夹，包含参考资料。仅在审阅后合并。卸载时只移除明确安装的对应技能目录，勿删除共享根目录。

## English quick guide

Copy one or more complete folders from `skills/` to `<your-project>/.cursor/skills/`. Keep references alongside `SKILL.md`. Do not overwrite an existing folder; review and merge updates. Open the project in Cursor, type `/`, and select a skill. Check directory nesting, metadata and duplicate names if discovery fails. Remove only the installed skill folder to uninstall.

## 依据与限制 / Sources and limits

Directory discovery and slash invocation were checked against [Cursor Skills documentation](https://cursor.com/docs/skills) on 2026-11-27. These are documented instructions, not a recorded client acceptance test. The PowerShell example targets Windows; no other operating-system installation flow is tested here. Other Agent Skills clients require their own discovery and invocation setup.

GitHub repository import in Cursor uses plugin marketplace packaging according to the same documentation. This repository provides skill folders only; do not describe a repository URL as one-click installation.
