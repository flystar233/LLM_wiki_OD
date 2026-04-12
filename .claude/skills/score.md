---
name: score
description: Run the wiki scoring system - calculates inbound links, content richness, confidence, query counts, and updates scores.md
requirements: []
examples:
  - "/score"
---

# Score Skill

This skill executes the score workflow to update wiki page rankings.

## Workflow Steps

1. **Calculate inbound link count** for each page
2. **Calculate content richness score**
3. **Convert confidence to numerical score**
4. **Retrieve query count** from wiki/query-stats.md
5. **Compute weighted total score**
6. **Update wiki/scores.md** with rankings
7. **Append to wiki/log.md** - record the score update

## Metric Weights

| Metric | Weight |
|--------|--------|
| Inbound Links | 35% |
| Content Richness | 25% |
| Confidence | 25% |
| Query Count | 15% |

## Usage

```
/score
```

Runs the scoring system and updates scores.md.

## Implementation Note

This skill can use the existing `scripts/calculate_scores.py` script to automate the scoring calculation.
