# 工具兼容性指南

如何让 Context 知识仓库在不同 AI 编程工具间通用。

## 核心思路

所有 AI 编程工具都有相同的需求：它们会在项目中查找特殊文件来理解上下文。文件名不同，但内容结构相同。这个技能（skill）为用户的工具生成正确的文件。

---

## 兼容性矩阵

| 功能 | Claude Code | Cursor | Windsurf | OpenClaw | 通用工具 |
|---------|-------------|--------|----------|----------|---------|
| 根配置 | `CLAUDE.md` | `.cursorrules` | `.windsurfrules` | `CLAUDE.md` | `CLAUDE.md` |
| 目录索引 | `CLAUDE.md` | `CLAUDE.md` | `CLAUDE.md` | `CLAUDE.md` | `CLAUDE.md` |
| 自动加载 | 是（根目录） | 是（根目录） | 是（根目录） | 各版本不同 | 否 |
| 子目录自动加载 | 导航时 | 否（手动包含） | 否 | 各版本不同 | 否 |
| 斜杠命令 | `.claude/commands/` | 否 | 否 | 各版本不同 | 否 |
| MCP 支持 | 是 | 是 | 是 | 各版本不同 | 否 |

---

## 工具特定设置

### Claude Code

这是本技能的原生环境。开箱即用。

**需要生成的文件：**
- 仓库根目录的 `CLAUDE.md`（自动加载到每个会话）
- 每个目录的 `CLAUDE.md`（AI 导航到该目录时加载）

**根目录 CLAUDE.md 注意事项：**
- 保持在 200 行以内——超过约 200 行可能会被截断
- 最重要的信息放在最前面
- 详细内容放到子目录的 CLAUDE.md
- 链接到子目录索引：`[context/](context/CLAUDE.md)`

**加分项：斜杠命令**
如果用户想安装技能（如本技能），放在 `.claude/commands/` 中。这是 Claude Code 独有的功能。

### Cursor

Cursor 在项目根目录读取 `.cursorrules`。它本身不读取 `CLAUDE.md`，但 Cursor 的 AI 在被问到时仍可以读取任何文件。

**需要生成的文件：**
- 根目录的 `.cursorrules` —— 自动加载
- 每个目录的 `CLAUDE.md` —— 不自动加载，但 AI 在探索时可以读取

**`.cursorrules` 格式：**
与 `CLAUDE.md` 内容相同，但注意：
- Cursor 对规则文件有字符限制（约 6000 字符）
- 比 Claude Code 版本更短、更 directive
- 聚焦于：仓库结构概览、关键规则、指向子目录索引的指针
- 明确告诉 AI："在某个目录工作时，阅读其 CLAUDE.md 获取详细上下文"

**`.cursorrules` 示例：**
```
# Context 知识仓库

本项目是一个结构化知识库。组织方式如下：

- context/ — 已确认的业务、产品和行业事实
- workspace/ — 活跃的项目和任务
- drafts/ — 想法和原始笔记

文档流向：drafts → workspace → context

在任何目录工作时，检查该目录的 CLAUDE.md 文件以获取关于该目录内容的详细上下文。

关键文件：
- context/product-overview.md — 我们产品做什么
- context/terminology.md — 需要一致使用的术语
```

### Windsurf

与 Cursor 类似。在根目录读取 `.windsurfrules`。

**需要生成的文件：**
- 根目录的 `.windsurfrules`
- 每个目录的 `CLAUDE.md`（可读但不自动加载）

格式和长度注意事项与 `.cursorrules` 相同。

### OpenClaw

OpenClaw 发展很快。截至 2026 年初，默认读取 `CLAUDE.md`，但各版本行为可能不同。

**需要生成的文件：**
- 根目录的 `CLAUDE.md`
- 每个目录的 `CLAUDE.md`

目前把它当作 Claude Code 处理。如果用户报告问题，再调整。

### 通用/未知工具

统一使用 `CLAUDE.md`。这是最可移植的格式——任何 AI 工具都可以读取 markdown 文件，即使它不会自动加载它们。

---

## 多工具策略

如果用户跨多个工具工作（团队中 PM 用 Cursor 但工程师用 Claude Code 很常见）：

1. 到处生成 `CLAUDE.md` 文件（两种工具都支持）
2. 同时在根目录生成 `.cursorrules`（给 Cursor 用户）
3. 保持两个文件同步——根目录的 `.cursorrules` 应是根目录 `CLAUDE.md` 的精简版

**重要：** 不要在配置文件中重复内容。工具特定文件（`.cursorrules`、`.windsurfrules`）应该是简明的指针，告诉 AI 在哪里找到详细上下文。`CLAUDE.md` 文件包含实际内容。

---

## 检测脚本

自动检测用户环境，按此顺序检查：

```
1. 是否存在 .claude/ 目录？        → Claude Code
2. 是否存在 .cursor/ 目录？        → Cursor
3. 是否存在 .windsurfrules？      → Windsurf
4. 是否存在 .cursorrules？        → Cursor（备选信号）
5. 以上都没有？                   → 询问用户
```

如果同时存在多个信号，询问用户主要使用哪个工具，但为所有检测到的工具生成兼容文件。