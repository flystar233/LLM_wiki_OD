---
name: ingest
description: Ingest a new source into the wiki - reads raw source, creates source summary, updates entity/concept pages, and updates index/log
requirements:
  - You need the path to a raw source file in the raw/ directory
examples:
  - "/ingest raw/articles/my-article.md"
  - "/ingest raw/papers/isolation-forest-paper.md"
---

# Ingest Skill

This skill executes the full ingest workflow for a new source.

## Workflow Steps

1. **Read and verify the source file** exists in raw/ directory
2. **Read and discuss key takeaways** with the user
3. **Create a source summary** in wiki/sources/
4. **Update entity pages** - create or update pages for entities mentioned
5. **Update concept pages** - create or update pages for concepts mentioned
6. **Create synthesis pages** if the source connects to existing knowledge
7. **Update wiki/index.md** - add all new/updated pages
8. **Append to wiki/log.md** - record the ingest operation
9. **Report** - pages created, pages updated, contradictions found

## Usage

```
/ingest <path-to-raw-source>
```

The source file must already exist in the raw/ directory structure.
