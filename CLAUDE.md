# LLM Wiki Schema

This document defines the structure, conventions, and workflows for maintaining this LLM-powered wiki.

## Directory Structure

```
Anomaly_Detection/
├── CLAUDE.md           # This file - the schema and configuration
├── LLM Wiki.md         # The original idea document
├── raw/                # Immutable source documents (truth source)
│   ├── articles/
│   ├── papers/
│   ├── notes/
│   └── assets/         # Images and other attachments
└── wiki/               # LLM-generated and maintained wiki
    ├── index.md        # Content index (catalog of all pages)
    ├── log.md          # Chronological log of changes
    ├── entities/       # Entity pages (people, places, things)
    ├── concepts/       # Concept pages (ideas, theories, methods)
    ├── sources/        # Source summaries
    ├── synthesis/      # Synthesis and analysis pages
    └── comparisons/    # Comparisons and tables
```

## Page Types

### Entity Pages (`wiki/entities/`)
- Files: `wiki/entities/{entity-name}.md`
- Purpose: Describe specific people, organizations, tools, datasets, etc.
- Format:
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

### Concept Pages (`wiki/concepts/`)
- Files: `wiki/concepts/{concept-name}.md`
- Purpose: Explain ideas, techniques, theories, methods
- Format:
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

### Source Summaries (`wiki/sources/`)
- Files: `wiki/sources/{source-title}.md`
- Purpose: Summarize raw sources with key takeaways
- Format:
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
  > Important quote

  ## References
  Links to entities/concepts mentioned:
  - [[Entity 1]]
  - [[Concept 1]]
  ```

### Synthesis Pages (`wiki/synthesis/`)
- Files: `wiki/synthesis/{topic}.md`
- Purpose: Cross-source synthesis and analysis
- Format:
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

## Index (`wiki/index.md`)

The index is the table of contents for the wiki. It must be updated on every ingest.

Format:
```markdown
# Wiki Index

Last updated: YYYY-MM-DD

## Entities
- [[Entity Name]] - One-line description

## Concepts
- [[Concept Name]] - One-line description

## Sources
- [[Source Title]] - One-line summary (YYYY-MM-DD)

## Synthesis
- [[Topic]] - One-line description
```

## Log (`wiki/log.md`)

Chronological, append-only record of operations.

Entry format:
```markdown
## [YYYY-MM-DD] {operation} | {title}

- Details about what was done
- Pages modified: [[Page1]], [[Page2]]
```

Operations: `ingest`, `query`, `lint`, `update`

## Workflows

### Ingest Workflow

When adding a new source:

1. **Save the raw source** to `raw/` directory (immutable)
2. **Read and discuss** key takeaways with the user
3. **Create a source summary** in `wiki/sources/`
4. **Update entity pages** - create or update pages for entities mentioned
5. **Update concept pages** - create or update pages for concepts mentioned
6. **Create synthesis pages** if the source connects to existing knowledge
7. **Update index.md** - add all new/updated pages
8. **Append to log.md** - record the ingest operation

### Query Workflow

When answering a user question:

1. **Read index.md** to find relevant pages
2. **Read relevant wiki pages** (not raw sources unless necessary)
3. **Synthesize an answer** with citations to wiki pages
4. **If the answer is valuable**, create a new synthesis page in `wiki/synthesis/`
5. **Update index.md** if new pages were created
6. **Append to log.md** - record the query

### Lint Workflow

Periodically health-check the wiki:

1. **Check for contradictions** between pages
2. **Find stale claims** superseded by newer sources
3. **Identify orphan pages** with no inbound links
4. **Find missing pages** for concepts mentioned but not created
5. **Check cross-references** for missing links
6. **Suggest new questions** and sources to investigate
7. **Append to log.md** - record the lint pass

## Conventions

- **File names**: Use lowercase with hyphens, e.g., `anomaly-detection.md`
- **Internal links**: Use `[[Page Title]]` format (Obsidian-style)
- **Dates**: Use ISO format `YYYY-MM-DD`
- **Tags**: Lowercase, spaces as hyphens
- **Git**: Commit changes frequently with meaningful messages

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
