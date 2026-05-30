# Level 1: Hello World - Reflection Summary

**Date**: 2025-12-15
**File**: `01_basics/L01_hello_world.py`, `baml_src/L01_hello_world.baml`

## 1. Summary

Built a basic BAML function `SayHello(name) -> Greeting` that demonstrates structured output extraction. The function returns a typed Pydantic model with `message` and `mood` fields. Discovered that Anthropic models require explicit user role in prompts, which is a critical gotcha for BAML beginners.

## 2. Key Insights

- **BAML structure**: Class (schema) + Function (prompt + client) + Test = complete definition
- **`{{ ctx.output_format }}`**: Auto-injects schema into prompt - no manual JSON schema needed
- **Type safety**: Generated `baml_client` provides Pydantic models with IDE autocomplete
- **SAP parsing**: BAML handles JSON parsing automatically - no `json.loads()` needed
- **LiteLLM proxy**: Works via `openai-generic` provider with custom `base_url`

## 3. Mistakes Made

| Mistake | Learning |
|---------|----------|
| Prompt without user role | Anthropic requires `{{ _.role("user") }}` - BAML defaults to system role |
| Wrong package name | Install `baml-py` not `baml` (name conflict with project) |
| Import path issues | Use `PYTHONPATH=.` when running from subdirectories |
| Missing dependencies | Need to explicitly add `typing-extensions` and `pydantic` |

## 4. Patterns Established

1. **Standard prompt template**:
   ```baml
   prompt #"
     {{ _.role("user") }}
     [Your instruction here]
     {{ ctx.output_format }}
   "#
   ```

2. **Project run command**: `PYTHONPATH=. uv run python script.py`

3. **Development cycle**: Edit `.baml` → `baml-cli generate` → Run Python

4. **LiteLLM client pattern**:
   ```baml
   client<llm> ClientName {
     provider openai-generic
     options {
       base_url "http://localhost:4000/v1"
       model "model-alias"
       api_key "sk-local"
     }
   }
   ```

## 5. Questions for Future Levels

- How does streaming affect the `{{ _.role() }}` pattern?
- Can you mix system and user roles in one prompt?
- What happens when SAP can't parse the output?
- How do retry policies interact with role errors?
- Does `@description()` on fields improve extraction accuracy?

## 6. Observations Captured

```json
{"level": 0, "date": "2025-12-15", "category": "setup", "topic": "project-init", "content": "Initialized BAML learning project with baml-py 0.214.0, created 23-level curriculum mirroring aws_agent_1 approach"}
{"level": 1, "date": "2025-12-15", "category": "mistake", "topic": "anthropic-user-role", "content": "Anthropic models require at least one user message. BAML prompts default to system role. Fix: add {{ _.role(\"user\") }} before user content in prompt template."}
```

## 7. CLAUDE.md Updates

Added to "### Foundation (L1-6)":
- **Anthropic requires user role**: Fix with `{{ _.role("user") }}`
- **PYTHONPATH for imports**: Run from project root
- **Type safety**: Result is Pydantic model with autocomplete

## 8. Checklist

- [x] Reflection file created
- [x] Observations added to JSONL
- [x] CLAUDE.md updated with L1 rules
- [x] Code is working and tested (`SayHello("Paul")` returns valid Greeting)
