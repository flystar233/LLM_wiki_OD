---
name: query
description: Query the wiki knowledge base - reads relevant pages, synthesizes answers, increments query counts, and optionally creates synthesis pages
requirements:
  - A user question about anomaly detection or wiki content
examples:
  - "/query What is Isolation Forest?"
  - "/query Compare autoencoders vs GANs for anomaly detection"
---

# Query Skill

This skill executes the query workflow for answering user questions.

## Workflow Steps

1. **Read wiki/index.md** to find relevant pages
2. **Read relevant wiki pages** (not raw sources unless necessary)
3. **Synthesize an answer** with citations to wiki pages
4. **Increment query_count** in wiki/query-stats.md for all cited wiki pages (+1)
5. **Create a synthesis page** in wiki/synthesis/ if the answer is valuable
6. **Update wiki/index.md** if new pages were created
7. **Append to wiki/log.md** - only if there was a substantive change (new pages, modified content, link changes)
8. **Optional: Run Score Workflow** (only when explicitly requested)

## About log recording

If a query operation only increments query_count without substantive changes to the wiki (such as new documents, content modifications, or link relationship changes), it does NOT need to be recorded in log.md.

## Usage

```
/query <your-question-here>
```

Ask any question about anomaly detection or the wiki content.
