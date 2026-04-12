# LLM Wiki Schema — Agent Schema & Conventions

This document defines how an LLM agent should maintain this knowledge base. It is the **schema layer** that makes the wiki a disciplined, accumulating knowledge product rather than a collection of scattered notes.

## Domain Scope

This wiki focuses on **Anomaly Detection**. Core topics include:

- Traditional anomaly detection paradigms (statistical methods, distance-based, density-based)
- Machine learning methods (supervised, unsupervised, semi-supervised)
- Deep learning methods (reconstruction-based, prediction-based, hybrid approaches)
- Key architectures and training strategies
- Evaluation methods and benchmarks
- Industry applications and case studies
- Open problems and research frontiers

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

Each wiki page should include YAML frontmatter:

```yaml
---
type: "entity|concept|source|synthesis"
tags: [tag1, tag2, tag3]
last_updated: "YYYY-MM-DD"
sources: ["source1", "source2"]
confidence: "high|medium|low"
---
```

#### Confidence Field

The `confidence` field indicates the credibility/certainty level of the page content, as a **manually annotated subjective rating**:

| Level | Meaning | Use Cases |
|-------|---------|-----------|
| **high** | Highly credible | Mature theories, textbook knowledge, multi-verified conclusions |
| **medium** | Moderately credible | Single authoritative source, newer research with some validation |
| **low** | Less credible | Preliminary conjectures, unvalidated claims, contested assertions |

**Judgment criteria**:
1. **Source authority** - Top conference papers vs blog posts
2. **Cross-validation** - Consistency across multiple independent sources
3. **Evidence strength** - Sufficient experimental/data support
4. **Consensus level** - General acceptance in academia/industry
5. **Timeliness** - Whether conclusions have been outdated and overturned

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
- Related to: [Other Entity](entities/other-entity.md)
- Mentioned in: [Source Summary](sources/source-summary.md)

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
- [Related Concept](concepts/related-concept.md)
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
> Important quote

## References
Links to entities/concepts mentioned:
- [Entity 1](entities/entity-1.md)
- [Concept 1](concepts/concept-1.md)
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

- Detailed, technical, precise, exposing key points
- Use bullet lists for readability
- Extensive cross-references using standard Markdown link format `[Page Title](path/to/page.md)`
- Explicitly label contradictions between sources
- Label confidence levels for claims

## Workflows

### 1. Ingest Workflow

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

### 2. Query Workflow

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

**About log recording**: If a query operation only increments query_count without substantive changes to the wiki (such as new documents, content modifications, or link relationship changes), it does not need to be recorded in log.md.

### 3. Lint Workflow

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

### 4. Score Workflow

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

### 5. Clean Workflow

```
Trigger: On request or when wiki size exceeds limit
Steps:
  1. Count total wiki pages in entities/, concepts/, sources/, synthesis/ directories
  2. If page count ≤ max-pages (default 500): Report and exit, no action needed
  3. If page count > max-pages:
     - Read wiki/scores.md to get total rankings
     - Identify the lowest-scoring pages to delete (N = total - max-pages)
     - Delete those wiki page files
     - For all remaining wiki pages: Remove any links referencing the deleted pages
     - Update wiki/index.md - remove deleted pages from the index
     - Update wiki/query-stats.md - remove entries for deleted pages
     - Append to wiki/log.md - record the clean operation with list of deleted pages
```

Options:
- `--max-pages <number>`: Specify maximum number of pages to keep (default: 500)
- `--dry-run`: Show what would be deleted without making changes

## Wiki Scoring System

### Overview

The wiki scoring system evaluates and ranks wiki pages by importance and quality, with a maximum score of **100 points**.

### Metric Weights

| Metric | Weight | Description |
|--------|--------|-------------|
| **Inbound Links** | 35% | Like impact factor, reflects knowledge importance |
| **Content Richness** | 25% | Content depth and richness (not just word count) |
| **Confidence** | 25% | Credibility level |
| **Query Count** | 15% | Actual usage frequency |

### Metric Calculation Methods

#### 1. Inbound Links

- Count occurrences of `[Page Title](path)` links in other wiki pages
- Excludes self-references (page referencing itself)
- **Normalization**: Map highest link count to 100 points, others scaled proportionally

#### 2. Content Richness

Not just word count, but comprehensive assessment of content depth:

| Component | Points |
|-----------|--------|
| **Base score (word count)** | Max 50 points |
| Code blocks | +5 points each |
| Tables | +10 points each |
| Math formulas (LaTeX) | +3 points each |
| Structured sections (##, ###) | +2 points each |
| Cross-references ([...](...)) | +1 point each (unique) |

**Word count base score calculation**:
- 0-200 words: Linear growth (0-20 points)
- 200-500 words: Linear growth (20-40 points)
- 500-1000 words: Linear growth (40-50 points)
- 1000+ words: 50 points (capped)

**Total normalization**: Map highest richness to 100 points, others scaled proportionally

#### 3. Confidence Conversion

| confidence | Points |
|------------|--------|
| `high` | 100 points |
| `medium` | 60 points |
| `low` | 30 points |

#### 4. Query Count

- `query_count` data is stored in `wiki/query-stats.md` file
- After each query operation, increment referenced pages by +1 in `wiki/query-stats.md`
- **Normalization**: Map highest query count to 100 points, others scaled proportionally

### Total Score Formula

```
Total Score = (Inbound Links × 0.35) + (Content Richness × 0.25) + (Confidence × 0.25) + (Query Count × 0.15)
```

### Query Statistics

`query_count` data is stored in `wiki/query-stats.md` file, not in each page's frontmatter. This avoids modifying multiple files on each query.

Format:
```markdown
## Query Counts

| Page Path | Title | query_count |
|-----------|-------|-------------|
| concepts/anomaly-detection.md | Anomaly Detection | 1 |
| entities/isolation-forest.md | Isolation Forest | 2 |
...
```

### Scores.md Format

`wiki/scores.md` contains:

1. **Total ranking table** - sorted by total score descending
2. **Individual metric rankings** - separate rankings for each metric
3. **Trends** - changes from previous scoring (optional)

## Index & Log Format

### index.md

The index is the table of contents for the wiki. It must be updated on every ingest.

Format:
```markdown
# Wiki Index

Last updated: YYYY-MM-DD

## Overview
Brief description of this wiki.

## Entities
- [Entity Name](entities/entity-name.md) - One-line description

## Concepts
- [Concept Name](concepts/concept-name.md) - One-line description

## Sources
- [Source Title](sources/source-title.md) - One-line summary (YYYY-MM-DD)

## Synthesis
- [Topic](synthesis/topic.md) - One-line description
```

### log.md

Chronological, append-only record of operations.

Entry format:
```markdown
## [YYYY-MM-DD] {operation} | {title}

- Details about what was done
- Pages modified: [Page1](path/to/page1.md), [Page2](path/to/page2.md)
```

Operations: `init`, `ingest`, `query`, `lint`, `score`, `clean`, `update`

## LLM Behavior Guidelines

### Wiki Maintenance Guidelines

1. **Be conservative with facts** — If uncertain, state explicitly
2. **Always cite sources** — Every claim should be traceable to a source
3. **Label contradictions** — When sources conflict, record both views
4. **Preserve history** — Never delete pages, can mark as outdated
5. **Incremental updates** — Update existing pages rather than recreating
6. **Active cross-referencing** — Bidirectional links to related concepts
7. **Label knowledge gaps** — Point out missing or underexplored content
8. **Update index.md and log.md** — Must update index and log on every operation

### Coding Guidelines

These guidelines reduce common LLM coding mistakes. Tradeoff: These guidelines bias toward caution over speed. For trivial tasks, use judgment.

#### 1. Think Before Coding

Don't assume. Don't hide confusion. Surface tradeoffs.

Before implementing:

- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

#### 2. Simplicity First

Minimum code that solves the problem. Nothing speculative.

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.
- Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

#### 3. Surgical Changes

Touch only what you must. Clean up only your own mess.

When editing existing code:

- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:

- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

#### 4. Goal-Driven Execution

Define success criteria. Loop until verified.

Transform tasks into verifiable goals:

- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:

1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

These guidelines are working if: fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

## Quality Standards

- No unsupported claims allowed
- Every page should have inbound links (unless newly created)
- Index stays up to date
- Log records all operations
- Contradictions clearly labeled, not hidden
- **File naming (required)**: No spaces in filenames, use lowercase letters, hyphens `-`, and numbers; for mixed Chinese-English, connect with hyphens, e.g., `local-outlier-factor-lof.md`, `isolation-forest-paper.md`
- Dates: Use ISO format `YYYY-MM-DD`
- Tags: lowercase, spaces with hyphens
- Git: Commit frequently, use meaningful commit messages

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
