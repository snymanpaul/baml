# Level 3 Reflection: Built-in Testing

**Date**: 2025-12-15
**Status**: Complete

## 1. Summary

Level 3 introduced BAML's declarative testing system where tests are defined directly in `.baml` files alongside function definitions. Created 9 test cases demonstrating `@@assert()` (hard failures), `@@check()` (soft tracking), latency assertions, and compound checks using `_.checks.$NAME`. The key insight is that BAML tests enable CI/CD validation of LLM outputs without writing Python test code.

## 2. Key Insights

1. **Enum comparisons use strings**: `{{ this.category == "QUESTION" }}` not `{{ this.category == QUESTION }}`. This was a syntax error that blocked compilation.

2. **All assertions need Jinja braces**: `@@assert({{ condition }})` - the double braces are required even for simple comparisons.

3. **@@check vs @@assert**:
   - `@@check(name, {{ condition }})` - records pass/fail, doesn't fail test
   - `@@assert({{ condition }})` - fails test immediately if false

4. **Compound checks pattern**: Use `@@check()` to define named conditions, then `@@assert({{ _.checks.name1 and _.checks.name2 }})` to combine them.

5. **Performance testing built-in**: `_.latency_ms` variable enables latency assertions without external tooling.

6. **Test isolation**: Each test runs independently - no shared state between tests.

## 3. Mistakes Made

| Mistake | Learning |
|---------|----------|
| Used `@@assert( this.category == QUESTION )` without braces or quotes | BAML assertions require `{{ }}` Jinja syntax AND enum values as strings |
| Initial syntax `@@assert( this.category == QUESTION )` caused "Unexpected keyword 'test'" error | The parser fails early and error messages can be misleading - the actual issue was assertion syntax |
| Cost report tool had 5s timeout, too short for large logs | Increased to 30s - LiteLLM spend logs can be slow with many entries |

## 4. Patterns Established

### Test Block Pattern
```baml
test descriptive_name {
  functions [FunctionName]
  args {
    param "value"
    multiline_param #"
      Multi-line content here
    "#
  }
  @@check(check_name, {{ condition }})
  @@assert({{ hard_condition }})
}
```

### Compound Validation Pattern
```baml
@@check(valid_field1, {{ this.field1 != null }})
@@check(valid_field2, {{ this.field2 > 0 }})
@@assert({{ _.checks.valid_field1 and _.checks.valid_field2 }})
```

### Performance Test Pattern
```baml
@@assert({{ _.latency_ms < 5000 }})  // Must complete in 5s
```

## 5. Questions for Future Levels

1. Can tests be parameterized (run same test with different inputs)?
2. How do tests interact with retry policies?
3. Can test results be exported to standard formats (JUnit XML)?
4. How to test streaming functions?
5. Can tests validate intermediate outputs or only final results?

## 6. Cost Report

- **Requests**: 9 (one per test case)
- **Tokens**: 2,725 (in: 2,138, out: 587)
- **Cost**: $0.004 (claude-3-5-haiku)

## 7. Files Created/Modified

| File | Action |
|------|--------|
| `baml_src/L03_testing.baml` | Created - enum, class, function, 9 tests |
| `01_basics/L03_testing.py` | Created - educational script explaining testing |
| `CLAUDE.md` | Updated - added L3 learnings |
| `tools/cost_report.py` | Fixed - increased timeout from 5s to 30s |

## 8. Checklist

- [x] Reflection file created
- [x] Observations added to JSONL (below)
- [x] CLAUDE.md updated with L3 patterns
- [x] Code working - 9/9 tests passed
- [x] Cost report generated
