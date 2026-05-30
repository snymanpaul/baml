# BAML Learning Project

Progressive learning path for BAML (Boundary AI Markup Language) - structured outputs from LLMs.

## Quick Start

```bash
# Ensure dependencies installed
uv sync

# Generate BAML client (after modifying .baml files)
uv run baml-cli generate

# Run tests
uv run baml-cli test

# Run examples
uv run python 01_basics/L01_hello_world.py
```

## Project Structure

```
01_basics/          # L1-6: Hello world, types, testing, providers, generated code, streaming
02_intermediate/    # L7-12: Complex types, templates, retry, runtime switching, multimodal
03_integration/     # L13-17: RAG, reflection, LangGraph, Strands, memory
04_production/      # L18-22: Bedrock, optimization, testing strategies, observability
05_capstone/        # L23: Research agent combining all patterns
baml_src/           # BAML definitions (.baml files)
baml_client/        # Generated Python client (auto-generated, don't edit)
tools/              # Shared helpers
```

## Model Configuration

Using LiteLLM proxy (same as aws_agent_1) at `localhost:4000`:

| Alias | Model | Use Case |
|-------|-------|----------|
| `claude-sonnet-4` | Claude Sonnet 4 | General, structured output |
| `claude-haiku` | Claude Haiku 3.5 | Fast iterations |
| `gpt-4o` | GPT-4o | Alternative |
| `gemini-flash` | Gemini Flash | Fast alternative |

## Learned Rules

*This section accumulates patterns and rules discovered during the learning curriculum.*

### Foundation (L1-6)

**L1: Hello World**
- **Anthropic requires user role**: BAML prompts default to system role. Anthropic models require at least one user message. Fix: add `{{ _.role("user") }}` before user content.
- **PYTHONPATH for imports**: Run from project root with `PYTHONPATH=. uv run python script.py`
- **Type safety**: Result is a Pydantic model (`baml_client.types.ClassName`) with IDE autocomplete

**L2: Type System**
- **Primitives**: `string`, `int`, `float`, `bool` map directly to Python types
- **Arrays**: `type[]` becomes Python `list`
- **Optional**: `type?` returns `None` when not extracted from text
- **Enums**: Type-safe Python `Enum` with `.name` and `.value` attributes
- **Literals**: Union of exact strings like `"new" | "used"` validated by BAML
- **Unions**: `int | string | null` becomes Python `Optional[Union[int, str]]`. Use `isinstance()` to check type at runtime
- **@description()**: Helps LLM understand field purpose, improving extraction accuracy

**L3: Built-in Testing**
- **Test blocks**: `test { functions [Fn] args { param "value" } }` - declarative tests in .baml files
- **@@assert()**: Hard assertion - test fails if `{{ condition }}` is false
- **@@check()**: Soft check - `@@check(name, {{ condition }})` records pass/fail without failing test
- **Variables**: `this` (result), `_.result`, `_.latency_ms` (performance), `_.checks.$NAME` (compound checks)
- **Enum comparison**: Use string values: `{{ this.category == "QUESTION" }}` not `{{ this.category == QUESTION }}`
- **CLI**: `baml-cli test -i 'FunctionName::'` runs tests for a function; `baml-cli test -i 'Fn::test_name'` runs specific test
- **Multi-line args**: Use `#" ... "#` block string syntax for multi-line test inputs

**L4: Multi-Provider**
- **client<llm> syntax**: `client<llm> Name { provider X options { ... } }` declares LLM configuration
- **Provider types**: `openai`, `anthropic`, `google-ai`, `aws-bedrock`, `azure-openai`, `vertex-ai`, `openai-generic`
- **openai-generic**: Works with any OpenAI-compatible API (LiteLLM, Ollama, OpenRouter, vLLM)
- **Environment variables**: `env.VAR_NAME` reads environment variable at runtime (e.g., `api_key env.OPENAI_API_KEY`)
- **Fallback strategy**: `provider fallback` + `strategy [Client1, Client2]` - tries clients in order until success
- **Round-robin strategy**: `provider round-robin` + `strategy [...]` - alternates between clients for load balancing
- **Model identity**: Gemini identifies as "Google" (not "Gemini"); check for "google" in model identity

### Intermediate (L7-12)

*To be filled...*

### Integration (L13-17)

*To be filled...*

### Production (L18-22)

*To be filled...*

## Cost Tracking

**Requirement**: Include LLM costs in all level completion reports.

```bash
# Get session costs (last 10 min)
PYTHONPATH=. uv run python tools/cost_report.py --session

# Get today's total costs
PYTHONPATH=. uv run python tools/cost_report.py

# Get last N requests
PYTHONPATH=. uv run python tools/cost_report.py --last 10
```

Costs are tracked via LiteLLM proxy API at `localhost:4000/spend/logs`.

## Knowledge Persistence

```
.claude/learnings/
├── observations.jsonl      # Append-only raw observations
└── reflections/            # Per-level summaries
```

## Resources

- [BAML Docs](https://docs.boundaryml.com/)
- [BAML GitHub](https://github.com/BoundaryML/baml)
- See `LEARNING_PLAN.md` for complete 23-level progression
- See `docs/BAML-Research-Deep-Dive.md` for comprehensive research
