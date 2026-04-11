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
---
```

### Page Structure

#### Entity Pages (`wiki/entities/`)

```markdown
---
type: entity
tags: [tag1, tag2]
last_updated: YYYY-MM-DD
sources: [source1, source2]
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
  4. If the answer is valuable, create a new synthesis page in wiki/synthesis/
  5. Update wiki/index.md if new pages were created
  6. Append to wiki/log.md - record the query
```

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
- 文件命名：使用小写连字符，如 `anomaly-detection.md`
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
