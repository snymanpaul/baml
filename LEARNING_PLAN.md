# BAML Learning Plan

## Overview

Progressive learning path from basic structured outputs to production-ready BAML applications.

**Framework:** BAML (Boundary AI Markup Language)
**Why BAML:** Type-safe structured outputs, ~4x token reduction, works with ANY model, <10ms SAP parsing

---

## Progress Tracker

### Tier 1: Foundation (L1-6)

| Level | Topic | Status | File |
|-------|-------|--------|------|
| 1 | Hello World | Done | `01_basics/L01_hello_world.py` |
| 2 | Type System | - | `01_basics/L02_type_system.baml` |
| 3 | Built-in Testing | - | `01_basics/L03_testing.baml` |
| 4 | Multi-Provider | - | `01_basics/L04_multi_provider.baml` |
| 5 | Generated Code | - | `01_basics/L05_generated_code.py` |
| 6 | Streaming | - | `01_basics/L06_streaming.py` |

### Tier 2: Intermediate (L7-12)

| Level | Topic | Status | File |
|-------|-------|--------|------|
| 7 | Complex Types | - | `02_intermediate/L07_complex_types.baml` |
| 8 | Template Logic | - | `02_intermediate/L08_template_logic.baml` |
| 9 | Retry Policies | - | `02_intermediate/L09_retry_policies.baml` |
| 10 | Runtime Switching | - | `02_intermediate/L10_runtime_switching.py` |
| 11 | Image/Multimodal | - | `02_intermediate/L11_multimodal.py` |
| 12 | Structured Output Deep Dive | - | `02_intermediate/L12_structured_deep_dive.py` |

### Tier 3: Integration (L13-17)

| Level | Topic | Status | File |
|-------|-------|--------|------|
| 13 | RAG Integration | - | `03_integration/L13_rag_integration.py` |
| 14 | Reflection Pattern | - | `03_integration/L14_reflection_pattern.py` |
| 15 | BAML + LangGraph | - | `03_integration/L15_langgraph.py` |
| 16 | BAML + Strands | - | `03_integration/L16_strands.py` |
| 17 | Memory Extraction | - | `03_integration/L17_memory_extraction.py` |

### Tier 4: Production (L18-22)

| Level | Topic | Status | File |
|-------|-------|--------|------|
| 18 | AWS Bedrock | - | `04_production/L18_bedrock.py` |
| 19 | Token Optimization | - | `04_production/L19_token_optimization.py` |
| 20 | Testing Strategies | - | `04_production/L20_testing_strategies.py` |
| 21 | Observability | - | `04_production/L21_observability.py` |
| 22 | Production Hardening | - | `04_production/L22_production_hardening.py` |

### Tier 5: Capstone (L23)

| Level | Topic | Status | File |
|-------|-------|--------|------|
| 23 | Research Agent | - | `05_capstone/L23_research_agent.py` |

---

## Level Details

### Level 1: Hello World
**Goal:** Understand basic BAML structure

```baml
class Greeting {
  message string
}

function SayHello(name: string) -> Greeting {
  client "openai/gpt-4o"
  prompt #"Say hello to {{ name }}. {{ ctx.output_format }}"#
}
```

**Key Concepts:**
- Class definitions (structured output schema)
- Function definitions (prompt + client + output type)
- `{{ ctx.output_format }}` - auto-injects schema
- Basic prompt templates

---

### Level 2: Type System
**Goal:** Master BAML's type system

```baml
// Primitives
field1 string
field2 int
field3 float
field4 bool

// Arrays
skills string[]

// Optional
salary float?

// Enums
enum Priority { LOW MEDIUM HIGH }

// Unions
result int | string

// Literals
status "active" | "inactive"
```

**Key Concepts:**
- Primitive types: string, int, float, bool
- Arrays: `type[]`
- Optional fields: `type?`
- Enums for constrained values
- Union types for multiple possibilities
- Literal types for exact values
- `@description()` attribute for field hints

---

### Level 3: Built-in Testing
**Goal:** Test BAML functions without code

```baml
test sample_test {
  functions [ExtractResume]
  args {
    resume #"
      John Doe
      john@email.com
      Skills: Python, TypeScript
    "#
  }
}
```

**Key Concepts:**
- Test blocks in .baml files
- `baml-cli test` command
- VSCode playground for interactive testing
- Test args syntax

---

### Level 4: Multi-Provider
**Goal:** Configure multiple LLM providers

```baml
client<llm> OpenAI {
  provider openai
  options { model "gpt-4o" api_key env.OPENAI_API_KEY }
}

client<llm> Anthropic {
  provider anthropic
  options { model "claude-sonnet-4-20250514" api_key env.ANTHROPIC_API_KEY }
}

client<llm> Bedrock {
  provider aws-bedrock
  options { model "anthropic.claude-sonnet-4-20250514-v1:0" region "us-east-1" }
}
```

**Key Concepts:**
- Client configuration syntax
- Provider-specific options
- Environment variable references (`env.VAR`)
- Fallback and round-robin strategies

---

### Level 5: Generated Code
**Goal:** Use BAML in Python

```python
from baml_client import b
from baml_client.types import Resume

# Sync call
result: Resume = b.ExtractResume(resume_text)
print(f"Name: {result.name}")

# Async call
result = await b.ExtractResume(resume_text)
```

**Key Concepts:**
- Generated client (`baml_client`)
- Type-safe return types (Pydantic models)
- Sync vs async modes (configured in generators.baml)
- Auto-regenerate on .baml changes

---

### Level 6: Streaming
**Goal:** Handle partial objects during streaming

```python
from baml_client import b

# Stream partial objects
async for partial in b.stream.ExtractResume(resume_text):
    if partial.name:
        print(f"Name so far: {partial.name}")
```

**Key Concepts:**
- `b.stream.FunctionName()` for streaming
- Partial objects with incremental fields
- SAP handles incomplete JSON during stream
- Good for real-time UI updates

---

### Level 7-12: Intermediate
*Details in individual level files*

- L7: Nested classes, optional patterns, array handling
- L8: Jinja templates, `_.role()`, control flow
- L9: Retry policies, fallback chains
- L10: Runtime client override, dynamic model selection
- L11: Image input with structured output
- L12: SAP mechanics, error handling, edge cases

---

### Level 13-17: Integration
*Details in individual level files*

- L13: BAML for extraction in RAG pipelines
- L14: Critic functions, iterative refinement
- L15: Hekmatica pattern (BAML + LangGraph)
- L16: BAML tools within Strands agents
- L17: Episodic/semantic memory extraction with BAML

---

### Level 18-22: Production
*Details in individual level files*

- L18: Full AWS Bedrock configuration
- L19: Schema compression, token optimization
- L20: Unit/integration tests, CI/CD
- L21: Logging, debugging, tracing
- L22: Guardrails, validation, error handling

---

### Level 23: Capstone - Research Agent
**Goal:** Combine all patterns

Research agent with:
- Multi-model support (L4, L10)
- Streaming results (L6)
- RAG integration (L13)
- Self-critique (L14)
- Memory persistence (L17)
- Production-ready (L18-22)

---

## Reflection Workflow

After completing each level, run:
```bash
/reflect N  # where N is the level number
```

This captures observations to `.claude/learnings/` and updates CLAUDE.md with new rules.

---

## Resources

- [BAML Docs](https://docs.boundaryml.com/)
- [BAML GitHub](https://github.com/BoundaryML/baml)
- [Schema-Aligned Parsing](https://boundaryml.com/blog/schema-aligned-parsing)
- Research: `docs/BAML-Research-Deep-Dive.md`
