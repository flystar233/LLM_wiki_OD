#!/usr/bin/env python3
"""
Wiki Init Script
Initializes a fresh LLM wiki framework from scratch.
"""

import os
import sys
import argparse
from pathlib import Path
from datetime import datetime


def parse_args():
    parser = argparse.ArgumentParser(description='Initialize LLM wiki framework')
    parser.add_argument('--domain', type=str, default='General Knowledge',
                        help='Domain focus for the wiki (default: "General Knowledge")')
    parser.add_argument('--force', action='store_true',
                        help='Force initialization even if wiki exists')
    return parser.parse_args()


def create_directories():
    """Create the wiki directory structure."""
    dirs = [
        Path("raw/articles"),
        Path("raw/papers"),
        Path("raw/notes"),
        Path("raw/assets"),
        Path("wiki/entities"),
        Path("wiki/concepts"),
        Path("wiki/sources"),
        Path("wiki/synthesis"),
    ]

    created = []
    for d in dirs:
        if not d.exists():
            d.mkdir(parents=True, exist_ok=True)
            created.append(d)
            print(f"  Created: {d}")
        else:
            print(f"  Exists: {d}")

    return created


def create_claude_md(domain, force=False):
    """Create CLAUDE.md if it doesn't exist."""
    claude_path = Path("CLAUDE.md")
    if claude_path.exists() and not force:
        print(f"  Exists: {claude_path}")
        return False

    content = f"""# LLM Wiki Schema — Agent Schema & Conventions

This document defines how an LLM agent should maintain this knowledge base.

## Domain Scope

This wiki focuses on **{domain}**.

## Directory Structure

```
LLM_wiki/
├── CLAUDE.md              # This file — schema and conventions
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

### Writing Style

- Detailed, technical, precise, exposing key points
- Use bullet lists for readability
- Extensive cross-references using standard Markdown link format `[Page Title](path/to/page.md)`
- Explicitly label contradictions between sources
- Label confidence levels for claims

## Workflows

See the /ingest, /query, /lint, /score, /clean skills for detailed workflows.
"""

    claude_path.write_text(content, encoding='utf-8')
    print(f"  Created: {claude_path}")
    return True


def create_index_md(domain, force=False):
    """Create wiki/index.md."""
    index_path = Path("wiki/index.md")
    if index_path.exists() and not force:
        print(f"  Exists: {index_path}")
        return False

    content = f"""# Wiki Index

Last updated: {datetime.now().strftime('%Y-%m-%d')}

## Overview

This is the entry point to the LLM-powered wiki about {domain}.

## Entities

*(No entities yet)*

## Concepts

*(No concepts yet)*

## Sources

*(No sources yet)*

## Synthesis

*(No synthesis yet)*

## How to Use This Wiki

1. **Ingest sources**: Add documents to `raw/` and use /ingest
2. **Ask questions**: Use /query to ask about the knowledge
3. **Lint periodically**: Use /lint to check for consistency and gaps
4. **Update scores**: Use /score to refresh page rankings

See [CLAUDE.md](../CLAUDE.md) for full documentation.
"""

    index_path.write_text(content, encoding='utf-8')
    print(f"  Created: {index_path}")
    return True


def create_log_md(force=False):
    """Create wiki/log.md."""
    log_path = Path("wiki/log.md")
    if log_path.exists() and not force:
        print(f"  Exists: {log_path}")
        return False

    content = f"""# Wiki Log

Chronological record of wiki operations.

---

## [{datetime.now().strftime('%Y-%m-%d')}] init | Wiki Framework Setup

- Initialized LLM Wiki framework
- Created directory structure
- Created [CLAUDE.md](../CLAUDE.md) - schema and configuration document
- Created [Wiki Index](index.md) - wiki content index
- Created this log file
- Wiki is ready for source ingestion!

---

## Usage

Entries follow this format:

```markdown
## [YYYY-MM-DD] {{operation}} | {{title}}

- Details about what was done
- Pages modified: [Page1](path/to/page1.md), [Page2](path/to/page2.md)
```

Operations:
- `init` - Initial setup
- `ingest` - Adding a new source
- `query` - Answering a user question
- `lint` - Health-checking the wiki
- `update` - Updating existing pages
- `clean` - Cleaning up old pages
"""

    log_path.write_text(content, encoding='utf-8')
    print(f"  Created: {log_path}")
    return True


def create_query_stats_md(force=False):
    """Create wiki/query-stats.md."""
    stats_path = Path("wiki/query-stats.md")
    if stats_path.exists() and not force:
        print(f"  Exists: {stats_path}")
        return False

    content = f"""# Query Statistics

Last updated: {datetime.now().strftime('%Y-%m-%d')}

## Overview

Centralized query count tracking for all wiki pages.
Update this file instead of modifying individual page frontmatter.

---

## Query Counts

| 页面路径 | 标题 | query_count |
|----------|------|-------------|

*(No queries yet)*
"""

    stats_path.write_text(content, encoding='utf-8')
    print(f"  Created: {stats_path}")
    return True


def create_scores_md(force=False):
    """Create wiki/scores.md."""
    scores_path = Path("wiki/scores.md")
    if scores_path.exists() and not force:
        print(f"  Exists: {scores_path}")
        return False

    content = f"""# Wiki Scores

Last updated: {datetime.now().strftime('%Y-%m-%d')}

## Overview

Wiki page rankings. Run /score to generate the actual rankings.

---

## 总排名

*(No pages yet - run /score to generate rankings)*
"""

    scores_path.write_text(content, encoding='utf-8')
    print(f"  Created: {scores_path}")
    return True


def main():
    args = parse_args()
    domain = args.domain

    print("=" * 60)
    print("LLM Wiki Init")
    print("=" * 60)
    print(f"\nDomain: {domain}")

    # Check if wiki already exists
    wiki_exists = Path("wiki").exists() or Path("CLAUDE.md").exists()
    if wiki_exists and not args.force:
        print("\nWiki already exists!")
        print("Use --force to re-initialize anyway.")
        return 1

    print("\nCreating directory structure...")
    create_directories()

    print("\nCreating core files...")
    create_claude_md(domain, force=args.force)
    create_index_md(domain, force=args.force)
    create_log_md(force=args.force)
    create_query_stats_md(force=args.force)
    create_scores_md(force=args.force)

    print("\n" + "=" * 60)
    print("Wiki initialized successfully!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Add source files to raw/ directory")
    print("2. Use /ingest to ingest sources")
    print("3. Use /query to ask questions")

    return 0


if __name__ == "__main__":
    sys.exit(main())
