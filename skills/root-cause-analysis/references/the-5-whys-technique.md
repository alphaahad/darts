# The 5 Whys Technique

*Modified by Skilling, 2026-12-12: corrected the worked example so its root cause matches its Whys. Original: https://github.com/aj-geddes/useful-ai-prompts/tree/3f5182cfd739fc113f4af5244a1cf342ad7f7911/skills/root-cause-analysis/references/the-5-whys-technique.md*

## The 5 Whys Technique

```yaml
Example: Website Down

Symptom: Website returned 503 Service Unavailable

Why 1: Why was website down?
  Answer: Database connection pool exhausted

Why 2: Why was connection pool exhausted?
  Answer: Queries taking too long, connections not released

Why 3: Why were queries slow?
  Answer: Missing index on frequently queried column

Why 4: Why was index missing?
  Answer: Performance testing didn't use production-like data volume

Why 5: Why wasn't production-like data used?
  Answer: Load testing environment doesn't mirror production

Root Cause: Load testing environment does not use production-like data volume

Solution: Update load testing environment with production-like data

Prevention: Establish environment parity requirements
```
