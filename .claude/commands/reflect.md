# Reflect on BAML Level $ARGUMENTS

**Level**: $ARGUMENTS
**Date**: Use today's date

## Instructions

After completing level $ARGUMENTS, capture the following in a structured reflection:

### 1. Summary
Write 2-3 sentences summarizing what was built/learned in this level.

### 2. Key Insights
List the most important learnings (patterns, gotchas, best practices discovered).

### 3. Mistakes Made
Document any mistakes and their corrections - this is valuable for preventing future errors.

| Mistake | Learning |
|---------|----------|
| ... | ... |

### 4. Patterns Established
List any reusable patterns that emerged from this level.

### 5. Questions for Future Levels
What questions arose that should be addressed in later levels?

### 6. Observations to Capture

Add observations to `.claude/learnings/observations.jsonl` in this format:
```json
{"level": $ARGUMENTS, "date": "YYYY-MM-DD", "category": "insight|pattern|mistake|question", "topic": "brief-topic", "content": "observation text"}
```

### 7. CLAUDE.md Updates

If new rules or patterns should be remembered across sessions, add them to CLAUDE.md under the appropriate section (e.g., "### Types (L2)", "### Streaming (L6)").

### 8. Create Reflection File

Write the reflection to: `.claude/learnings/reflections/level-$ARGUMENTS-reflection.md`

## Checklist
- [ ] Reflection file created
- [ ] Observations added to JSONL
- [ ] CLAUDE.md updated if applicable
- [ ] Code is working and tested
