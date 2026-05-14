# PMtest1 — Context 知识仓库

结构化业务知识仓库，将碎片化的上下文转化为 AI 可复用的内容。

## 目录结构

| 目录 | 用途 |
|-----------|---------|
| `context/` | 已确认的知识 — 产品事实、业务逻辑、行业标准 |
| `workspace/` | 进行中的工作 — 当前项目、任务、活跃讨论 |
| `drafts/` | 原始素材 — 想法、会议记录、探索性笔记 |
| `references/` | 技能文档和模板 — bootstrap-guide, templates, tool-compat |

## 如何运作

- AI 读取此索引文件来理解项目结构
- 文档流动方向：`drafts/` → `workspace/` → `context/`
- 回答"事情是怎样的" → 查看 `context/`
- 回答"我们在做什么" → 查看 `workspace/`
- 粗略想法和原始输入 → 放在 `drafts/`

## 五大能力模式

1. **Bootstrap** — 从零初始化知识仓库
2. **Ingest** — 将原始内容结构化入仓
3. **Maintain** — 保持索引新鲜，同步文件变更
4. **Evolve** — 推动知识飞轮，检查文档生命周期
5. **Diagnose** — 健康检查，评估覆盖率和质量

## 内容温度优先级

- **冷（Cold）** — 很少变化，普遍引用 → 最高 ROI，优先编写
- **温（Warm）** — 周/月更新 → 第二优先级
- **热（Hot）** — 日变化 → 第三优先级

## 内容

### context/
*（已确认的知识 — 产品事实、业务逻辑）*

### workspace/
*（进行中的工作 — 当前项目、任务）*

### drafts/
*（原始素材 — 想法、会议记录、探索）*

### references/
- **bootstrap-guide.md** — 如何从零初始化知识仓库
- **templates.md** — 各类文档的模板
- **tool-compat.md** — 跨工具兼容性说明