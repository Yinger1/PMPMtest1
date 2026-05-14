# Context Engineer — 上下文工程师

构建和维护结构化的 Context 知识仓库。

## 命令用法

```
/context-engineer bootstrap  - 从零初始化一个新的 context 仓库
/context-engineer ingest      - 向仓库添加新内容
/context-engineer maintain    - 保持索引新鲜，同步文件变更
/context-engineer evolve      - 检查并推动文档生命周期
/context-engineer diagnose    - 仓库健康检查
```

## 三层架构

- `context/` — 已确认的知识（已发布功能、公司事实）
- `workspace/` — 进行中的工作（PRD、活跃任务）
- `drafts/` — 正在形成的内容（想法、原始笔记、探索）

知识流动方向：drafts → workspace → context

## 来源

- GitHub: https://github.com/LeeFinn2025/context-engineer
- 技能定义: SKILL.md