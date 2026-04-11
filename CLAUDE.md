# LLM Wiki Schema — Agent Schema &amp; Conventions

本文档定义了 LLM agent 应如何维护此知识库。它是**模式层（schema layer）**，使 wiki 成为一个纪律严明、不断积累的知识产物，而非零散笔记的集合。

## Domain Scope

本 wiki 专注于**异常检测（Anomaly Detection）**。核心主题包括：

- 传统异常检测范式（统计方法、基于距离、基于密度）
- 机器学习方法（监督学习、无监督学习、半监督学习）
- 深度学习方法（基于重建、基于预测、混合方法）
- 关键架构与训练策略
- 评估方法与基准测试
- 工业界应用与案例研究
- 开放问题与研究前沿

## Directory Structure

```
LLM_wiki_OD/
├── CLAUDE.md              # This file — schema and conventions
├── LLM Wiki.md            # Original idea document
├── raw/
│   ├── articles/          # Immutable source articles
│   ├── papers/            # Immutable source papers
│   ├── notes/             # Immutable source notes
│   └── assets/            # Local images, diagrams, figures
└── wiki/
    ├── index.md           # Content catalog — all pages listed with summaries
    ├── log.md             # Append-only chronological operation log
    ├── entities/          # People, organizations, datasets, platforms, tools
    ├── concepts/          # Core concepts, theories, frameworks
    ├── sources/           # Per-source summary pages
    └── synthesis/         # Cross-cutting analyses, comparisons, surveys
```

## Page Conventions

### Frontmatter

每个 wiki 页面应包含 YAML frontmatter：

```yaml
---
type: "entity|concept|source|synthesis"
tags: [tag1, tag2, tag3]
last_updated: "YYYY-MM-DD"
sources: ["source1", "source2"]
confidence: "high|medium|low"
---
```

#### Confidence 字段说明

`confidence` 字段表示该页面内容的可信度/确定性程度，为**人工标注的主观评级**：

| 等级 | 含义 | 适用场景 |
|------|------|----------|
| **high** | 高度可信 | 成熟理论、教科书知识、多方验证的结论 |
| **medium** | 中等可信 | 单一权威来源、较新但有一定验证的研究 |
| **low** | 较低可信 | 初步猜想、未经验证的观点、有争议的主张 |

**判断依据**：
1. **来源权威性** - 顶会论文 vs 博客文章
2. **交叉验证** - 多个独立来源是否一致
3. **证据强度** - 是否有充分的实验/数据支持
4. **共识程度** - 学术界/工业界是否普遍接受
5. **时效性** - 结论是否过时而被推翻

### Page Structure

#### Entity Pages (`wiki/entities/`)

```markdown
---
type: entity
tags: [tag1, tag2]
last_updated: YYYY-MM-DD
sources: [source1, source2]
confidence: high
---

# {Entity Name}

Brief description.

## Key Attributes
- Attribute 1: Value
- Attribute 2: Value

## Relationships
- Related to: [[Other Entity]]
- Mentioned in: [[Source Summary]]

## Notes
...
```

#### Concept Pages (`wiki/concepts/`)

```markdown
---
type: concept
tags: [tag1, tag2]
last_updated: YYYY-MM-DD
sources: [source1, source2]
confidence: high
---

# {Concept Name}

Definition and explanation.

## How It Works
...

## Examples
...

## Related Concepts
- [[Related Concept]]
```

#### Source Summaries (`wiki/sources/`)

```markdown
---
type: source
original_path: raw/{path-to-source}
date_added: YYYY-MM-DD
author: Author Name
tags: [tag1, tag2]
confidence: medium
---

# {Source Title}

## Author
{Author}

## Date
{Date}

## Key Takeaways
- Point 1
- Point 2

## Summary
Comprehensive summary...

## Quotes
&gt; Important quote

## References
Links to entities/concepts mentioned:
- [[Entity 1]]
- [[Concept 1]]
```

#### Synthesis Pages (`wiki/synthesis/`)

```markdown
---
type: synthesis
last_updated: YYYY-MM-DD
sources: [source1, source2]
confidence: medium
---

# {Topic}

## Overview
Synthesis of multiple sources on this topic.

## Consensus
What all sources agree on.

## Disagreements
Where sources differ.

## Open Questions
...
```

### Writing Style

- 详细、技术性、精确、暴露要点
- 使用要点列表提升可读性
- 大量使用 `[[Page Title]]` 格式进行交叉引用（Obsidian-style）
- 明确标注来源之间的矛盾
- 对声明标注可信度等级

## Workflows

### 1. Ingest Workflow（添加新源）

```
Input: New source file in raw/ directory
Steps:
  1. Save the raw source to raw/ directory (immutable)
  2. Read and discuss key takeaways with the user
  3. Create a source summary in wiki/sources/
  4. Update entity pages - create or update pages for entities mentioned
  5. Update concept pages - create or update pages for concepts mentioned
  6. Create synthesis pages if the source connects to existing knowledge
  7. Update wiki/index.md - add all new/updated pages
  8. Append to wiki/log.md - record the ingest operation
  9. Report: pages created, pages updated, contradictions found
```

### 2. Query Workflow（回答问题）

```
Input: User question
Steps:
  1. Read wiki/index.md to find relevant pages
  2. Read relevant wiki pages (not raw sources unless necessary)
  3. Synthesize an answer with citations to wiki pages
  4. **Increment query_count** in wiki/query-stats.md for all cited wiki pages (+1)
  5. If the answer is valuable, create a new synthesis page in wiki/synthesis/
  6. Update wiki/index.md if new pages were created
  7. **Append to wiki/log.md** - only if there was a substantive change to the wiki (new pages, modified content, link changes)
  8. (Optional) Run Score Workflow to update rankings (only when explicitly requested)
```

**关于 log 记录**：如果 query 操作仅增加了 query_count 而没有对 wiki 产生实质性影响（如新增文档、修改内容、改变链接关系），则不需要记录到 log.md。

### 3. Lint Workflow（健康检查）

```
Trigger: Periodic or on request
Steps:
  1. Check for contradictions between pages
  2. Find stale claims superseded by newer sources
  3. Identify orphan pages with no inbound links
  4. Find missing pages for concepts mentioned but not created
  5. Check cross-references for missing links
  6. Suggest new questions and sources to investigate
  7. Append to wiki/log.md - record the lint pass
```

### 4. Score Workflow（打分系统）

```
Trigger: After any page change or on request
Steps:
  1. Calculate inbound link count for each page
  2. Calculate content richness score
  3. Convert confidence to numerical score
  4. Retrieve query count from wiki/query-stats.md
  5. Compute weighted total score
  6. Update wiki/scores.md with rankings
  7. Append to wiki/log.md - record the score update
```

## Wiki Scoring System（打分系统）

### 概述

Wiki 打分系统用于评估和排名 wiki 页面的重要性和质量，总分 **100 分**。

### 指标权重

| 指标 | 权重 | 说明 |
|------|------|------|
| **被引用数** | 35% | 类似影响因子，反映知识重要性 |
| **内容充实度** | 25% | 内容深度和丰富度（非纯字数） |
| **Confidence** | 25% | 可信度等级 |
| **被查询数** | 15% | 实际使用频率 |

### 各指标计算方式

#### 1. 被引用数（Inbound Links）

- 统计其他 wiki 页面中 `[[Page Title]]` 的出现次数
- 不包括 self-references（页面引用自己）
- **归一化**：将最高引用数映射到 100 分，其他按比例计算

#### 2. 内容充实度（Content Richness）

不是纯字数，而是综合评估内容深度：

| 组件 | 分值 |
|------|------|
| **基础分（字数）** | 最多 50 分 |
| 代码块 | +5 分/个 |
| 表格 | +10 分/个 |
| 数学公式（LaTeX） | +3 分/个 |
| 结构化章节（##、###） | +2 分/个 |
| 交叉引用（[[...]]） | +1 分/个（唯一） |

**字数基础分计算**：
- 0-200 字：线性增长（0-20 分）
- 200-500 字：线性增长（20-40 分）
- 500-1000 字：线性增长（40-50 分）
- 1000+ 字：50 分（封顶）

**总分归一化**：将最高充实度映射到 100 分，其他按比例计算

#### 3. Confidence 转换

| confidence | 分值 |
|------------|------|
| `high` | 100 分 |
| `medium` | 60 分 |
| `low` | 30 分 |

#### 4. 被查询数（Query Count）

- `query_count` 数据集中存储在 `wiki/query-stats.md` 文件中
- 每次 query 操作后，在 `wiki/query-stats.md` 中给被引用的页面 +1
- **归一化**：将最高查询数映射到 100 分，其他按比例计算

### 总分计算公式

```
总分 = (被引用数 × 0.35) + (内容充实度 × 0.25) + (Confidence × 0.25) + (被查询数 × 0.15)
```

### Query Statistics

`query_count` 数据集中存储在 `wiki/query-stats.md` 文件中，而不是每个页面的 frontmatter。这样可以避免每次查询都修改多个文件。

格式：
```markdown
## Query Counts

| 页面路径 | 标题 | query_count |
|----------|------|-------------|
| concepts/异常检测.md | 异常检测 | 1 |
| entities/孤立森林.md | 孤立森林 | 2 |
...
```

### Scores.md 格式

`wiki/scores.md` 包含：

1. **总排名表** - 按总分降序排列
2. **分项排名表** - 各指标单独排名
3. **趋势** - 与上次打分的变化（可选）

## Index &amp; Log Format

### index.md

The index is the table of contents for the wiki. It must be updated on every ingest.

Format:
```markdown
# Wiki Index

Last updated: YYYY-MM-DD

## Overview
Brief description of this wiki.

## Entities
- [[Entity Name]] - One-line description

## Concepts
- [[Concept Name]] - One-line description

## Sources
- [[Source Title]] - One-line summary (YYYY-MM-DD)

## Synthesis
- [[Topic]] - One-line description
```

### log.md

Chronological, append-only record of operations.

Entry format:
```markdown
## [YYYY-MM-DD] {operation} | {title}

- Details about what was done
- Pages modified: [[Page1]], [[Page2]]
```

Operations: `init`, `ingest`, `query`, `lint`, `update`

## LLM Behavior Guidelines

1. **对事实保持保守** — 如不确定，明确说明
2. **始终引用来源** — 每个声明都应追溯到源
3. **标注矛盾** — 当来源冲突时，同时记录两种观点
4. **保留历史** — 永不删除页面，可标记为过时
5. **增量更新** — 更新现有页面而非重新创建
6. **积极交叉引用** — 双向链接相关概念
7. **标注知识空白** — 指出缺失或未充分探索的内容
8. **更新 index.md 和 log.md** — 每次操作都必须更新索引和日志

## Quality Standards

- 不允许无支持的声明
- 每个页面都应有入站链接（除非是新创建的）
- 索引保持最新
- 日志记录所有操作
- 矛盾明确标注，不隐藏
- **文件命名（强制）**：文件名不允许包含空格，使用小写字母、连字符 `-` 和数字；中英文混合时用连字符连接，如 `local-outlier-factor-lof.md`、`isolation-forest-paper.md`
- 日期：使用 ISO 格式 `YYYY-MM-DD`
- 标签：小写，空格用连字符
- Git：频繁提交，使用有意义的提交信息

## User Responsibilities

- Curate sources and add them to `raw/`
- Guide the LLM on what to emphasize
- Ask good questions
- Review updates and provide feedback
- Think about what it all means

## LLM Responsibilities

- All the bookkeeping and maintenance
- Summarizing and cross-referencing
- Keeping the wiki consistent and up-to-date
- Updating index.md and log.md on every operation
- Creating and updating entity/concept pages as needed
