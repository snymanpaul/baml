# Level 02 Reflection: Type System

**Date**: 2025-12-15
**Status**: Complete (2 iterations)

## 1. Summary

Level 02 covered BAML's complete type system through a Product catalog extraction example. The level demonstrated primitives (string, int, float, bool), arrays, optional fields, enums, literal types, union types, and the `@description()` attribute. All type features map cleanly to Python types via the generated Pydantic models. A second iteration was required to add union type testing (`int | string | null`).

## 2. Key Insights

1. **Type mapping is intuitive**: BAML types map directly to Python - `string[]` becomes `list[str]`, `float?` becomes `Optional[float]` (None when absent)

2. **Enums constrain LLM output**: Enums force the LLM to output one of the defined values. SAP (Schema-Aligned Parsing) handles minor variations.

3. **Literal types for exact values**: `"new" | "used" | "refurbished"` ensures the LLM outputs exactly one of these strings - no creative variations.

4. **Union types for flexible fields**: `int | string | null` allows a field to hold different types. Python represents this as `Optional[Union[int, str]]`. Use `isinstance()` to check actual type at runtime.

5. **@description() improves accuracy**: Adding descriptions to enum values and fields helps the LLM understand when to use each option.

6. **Optional fields return None**: When text doesn't contain information for an optional field, BAML returns `None` rather than hallucinating a value.

## 3. Mistakes Made

| Mistake | Learning |
|---------|----------|
| Initially missed union type coverage | Always verify learning plan requirements against implementation before declaring complete |
| Tested only literal unions, not type unions | `"a" \| "b"` (literals) is different from `int \| string` (type union) - both need testing |

## 4. Patterns Established

1. **Product extraction pattern**: Good template for future extraction tasks - combine primitives, arrays, enums, optionals, and unions in one class

2. **Enum with descriptions**: Always add `@description()` to enum values to help LLM disambiguation
   ```baml
   enum Availability {
     IN_STOCK @description("Product is available for immediate purchase")
     LOW_STOCK @description("Less than 5 items remain")
   }
   ```

3. **Default value guidance in prompts**: When fields might be missing, guide the LLM:
   ```
   If information is not provided, use reasonable defaults:
   - quantity: 0 if not mentioned
   - discount: use int for percentage, string for promo codes, null if none
   ```

4. **Union type handling**: For fields that can be multiple types, provide clear guidance:
   ```baml
   discount int | string | null @description("Discount: percentage as int, promo code as string, or null if none")
   ```

## 5. Questions for Future Levels

1. How do nested classes work? (e.g., `Product` containing `Price` class)
2. Can enums have dynamic values or must they be static?
3. How does streaming work with complex nested types?
4. What happens when the LLM outputs an invalid enum value - does SAP fix it?

## 6. Cost Report

### Iteration 1
| Model | Calls | Tokens | Cost |
|-------|-------|--------|------|
| claude-3-5-haiku-20241022 | 5 | ~2,200 | $0.004 |

### Iteration 2 (Union Types)
| Model | Calls | Tokens | Cost |
|-------|-------|--------|------|
| claude-3-5-haiku-20241022 | 8 | ~3,700 | $0.006 |

**Total L02 cost: ~$0.010**

## 7. Files Created/Modified

- `baml_src/L02_type_system.baml` - Type definitions with union type field
- `01_basics/L02_type_system.py` - Python demo with union type demo
- `tools/cost_report.py` - Cost tracking utility

## 8. Checklist

- [x] Reflection file created
- [x] Observations added to JSONL
- [x] CLAUDE.md updated with L2 learnings (including union types)
- [x] Code is working and tested (5/5 BAML tests passed)
