---
name: lint
description: Lint the wiki - check for contradictions, stale claims, orphan pages, missing pages, broken links, and suggest improvements
requirements: []
examples:
  - "/lint"
---

# Lint Skill

This skill executes the lint workflow to maintain wiki quality.

## Workflow Steps

1. **Check for contradictions** between pages
2. **Find stale claims** superseded by newer sources
3. **Identify orphan pages** with no inbound links
4. **Find missing pages** for concepts mentioned but not created
5. **Check cross-references** for missing links
6. **Suggest new questions** and sources to investigate
7. **Append to wiki/log.md** - record the lint pass

## Usage

```
/lint
```

Runs a complete lint check of the entire wiki.
