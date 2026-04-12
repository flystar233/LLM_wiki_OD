---
name: clean
description: Clean the wiki - check if wiki exceeds N pages, delete lowest-scoring pages, update scores.md, and remove links to deleted pages
requirements: []
examples:
  - "/clean"
  - "/clean --dry-run"
  - "/clean --max-pages 100"
  - "/clean --max-pages 200 --dry-run"
---

# Clean Skill

This skill manages wiki size by removing lowest-scoring pages when exceeding the maximum page limit.

## Workflow Steps

1. **Count total wiki pages** in entities/, concepts/, sources/, synthesis/ directories
2. **If page count ≤ max-pages**: Report and exit, no action needed
3. **If page count > max-pages**:
   - Read wiki/scores.md to get total rankings
   - Identify the lowest-scoring pages to delete (N = total - max-pages)
   - Delete those wiki page files
   - **For all remaining wiki pages**: Remove any links referencing the deleted pages
   - **Update wiki/scores.md** (or re-run /score)
   - **Update wiki/index.md** - remove deleted pages from the index
   - **Update wiki/query-stats.md** - remove entries for deleted pages
   - **Append to wiki/log.md** - record the clean operation with list of deleted pages

## Options

### `--max-pages <number>`

Specify the maximum number of pages to keep. Defaults to 500 if not specified.

```
/clean --max-pages 100
/clean --max-pages 200
```

### `--dry-run`

See what would be deleted without actually making changes:

```
/clean --dry-run
/clean --max-pages 100 --dry-run
```

## Usage

```
/clean [--max-pages <number>] [--dry-run]
```

Cleans the wiki to maintain at most N highest-quality pages (default: 500).
