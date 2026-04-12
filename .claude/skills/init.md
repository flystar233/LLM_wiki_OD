---
name: init
description: Initialize a new LLM wiki framework - creates directory structure, core files, and sets up the wiki for first use
requirements: []
examples:
  - "/init"
  - "/init --domain 'Machine Learning'"
---

# Init Skill

This skill initializes a fresh LLM wiki framework from scratch.

## Workflow Steps

1. **Create directory structure**:
   - `raw/articles/` - Immutable source articles
   - `raw/papers/` - Immutable source papers
   - `raw/notes/` - Immutable source notes
   - `raw/assets/` - Local images, diagrams, figures
   - `wiki/entities/` - People, organizations, datasets, platforms, tools
   - `wiki/concepts/` - Core concepts, theories, frameworks
   - `wiki/sources/` - Per-source summary pages
   - `wiki/synthesis/` - Cross-cutting analyses, comparisons, surveys

2. **Create core files**:
   - `wiki/index.md` - Content catalog
   - `wiki/log.md` - Operation log
   - `wiki/query-stats.md` - Query count tracking
   - `wiki/scores.md` - Page rankings (empty initially)

3. **Create CLAUDE.md** (if not exists) - Schema and conventions

4. **Append to wiki/log.md** - Record the init operation

## Optional: Custom Domain

You can specify a custom domain focus for the wiki:

```
/init --domain "Your Domain Name"
```

If not specified, defaults to "General Knowledge".

## Usage

```
/init [--domain <domain-name>]
```

Initializes a fresh wiki framework.
