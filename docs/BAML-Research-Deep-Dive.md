# BAML (Boundary AI Markup Language) - Deep Dive Research

**Research Date**: 2025-12-15

## Executive Summary

BAML is a domain-specific language (DSL) created by [Boundary](https://boundaryml.com/) that brings type safety and software engineering rigor to LLM development. It treats prompts as functions with defined inputs/outputs, uses Schema-Aligned Parsing (SAP) for reliable structured output, and generates client code for multiple programming languages.

**Key Value Proposition**: "TypeScript for prompts" - making AI pipelines 10x more reliable through type safety and deterministic outputs.

---

## 1. What is BAML?

### Core Concept
BAML (Basically A Made-Up Language / Boundary AI Markup Language) is a configuration-based prompting language that:
- Treats **prompts as structured functions** with typed inputs and outputs
- Uses **Schema-Aligned Parsing** to reliably extract structured data from LLMs
- **Generates native client code** in Python, TypeScript, Ruby, Go, Java, C#, Rust
- Works with **any LLM** (OpenAI, Anthropic, Google, open-source models)

### Philosophy
> "Instead of 'begging and pleading' with a language model, I spend more time thinking rigorously about my objective."

BAML shifts focus from perfecting prompts to designing clear output schemas - similar to how TypeScript improved JavaScript reliability.

---

## 2. How It Works

### Architecture Overview
```
┌─────────────────┐     ┌──────────────┐     ┌─────────────────┐
│  .baml files    │ ──> │ BAML Compiler│ ──> │ Generated Code  │
│  (Definitions)  │     │ (Rust-based) │     │ (Py/TS/Ruby/Go) │
└─────────────────┘     └──────────────┘     └─────────────────┘
                               │
                               v
                    ┌──────────────────────┐
                    │ Schema-Aligned Parser│
                    │ (SAP - Rust engine)  │
                    └──────────────────────┘
```

### Technical Stack
- **Primary Language**: Rust (59.9% of codebase)
- **Supporting**: TypeScript (18.8%), Python (5.9%), Go (3.7%)
- **Build System**: Turbo monorepo with Nix
- **License**: Apache 2.0

### Schema-Aligned Parsing (SAP)

**The Core Innovation**: A Rust-based error-tolerant parser that fixes LLM output mistakes in <10ms.

**Inspiration**: Postel's Law - "Be conservative in what you do, be liberal in what you accept from others."

**How SAP Works**:
1. Treats parsing like an "Edit Distance" problem
2. Calculates minimum-cost edits to transform LLM output into schema-compliant data
3. Uses custom cost function incorporating schema knowledge

**Error Corrections SAP Handles**:
- Unquoted strings and unescaped characters
- Missing punctuation (commas, colons, brackets)
- Misnamed keys and type mismatches
- Casting errors (fractions to floats)
- "Yapping" (irrelevant prefix/suffix text)
- Partial objects from streaming
- Chain-of-thought reasoning before JSON

**Example - SAP can parse this malformed output**:
```json
[
  { streaming_service: "Netflix", show_list: ["Friends"], sort_by_rating: true },
  { streaming_service: "Hulu", show_list: ["The Office"], sort_by_rating: true }
]
```
(No quotes around keys - would fail standard JSON parsing)

---

## 3. Language Features

### Type System

**Classes** (structured objects):
```baml
class DealAnalysis {
  dealType "merger" | "acquisition" @description("Type of business deal")
  amount float @description("The monetary value of the deal")
  currency string @description("The currency code")
  companies string[] @description("Names of companies involved")
}
```

**Enums** (constrained values):
```baml
enum Sentiment {
  POSITIVE
  NEGATIVE
  NEUTRAL
}
```

**Unions & Literals**: Support for union types and literal string values.

### Functions (Prompts as Functions)

```baml
function ClassifyDeal(text: string) -> DealAnalysis {
  client CustomGoogleGemini2Flash
  prompt #"
    Analyze the following business deal text and classify it.
    {{ ctx.output_format }}
    {{ _.role('user') }} {{ text }}
  "#
}
```

Key features:
- `{{ ctx.output_format }}` - Auto-injects schema information
- `{{ _.role('user') }}` - Jinja-based template syntax
- Full visibility into actual prompts sent to models

### Client Configuration

**Anthropic Claude**:
```baml
client<llm> Claude {
  provider anthropic
  retry_policy Constant
  options {
    model "claude-3-5-sonnet-20241022"
    api_key env.ANTHROPIC_API_KEY
  }
}
```

**OpenAI GPT**:
```baml
client<llm> GPT4 {
  provider openai
  options {
    model "gpt-4o"
    api_key env.OPENAI_API_KEY
  }
}
```

**Google Gemini**:
```baml
client<llm> Gemini {
  provider google-ai
  options {
    model "gemini-2.0-flash"
    api_key env.GOOGLE_API_KEY
  }
}
```

### Testing (Built-in)

```baml
test AcquisitionTest {
  functions [ClassifyDeal]
  args {
    text "Contango ORE Inc. has entered into a definitive agreement to acquire HighGold Mining Inc."
  }
}
```

Run with: `baml-cli test`

---

## 4. Model Interactions

### Supported Providers
| Provider | Notes |
|----------|-------|
| OpenAI | GPT-3.5, GPT-4, GPT-4o, o1 |
| Anthropic | Claude 3 Haiku/Sonnet/Opus, Claude 3.5 |
| Google | Gemini Pro, Gemini 2.0 Flash |
| AWS Bedrock | Various models |
| Azure OpenAI | Enterprise deployments |
| Ollama | Local models |
| OpenRouter | Multi-provider routing |
| VLLM/LMStudio | Self-hosted |
| DeepSeek | R1 and others |

### Day-1 Model Support
BAML works with new models immediately - no need to wait for:
- Native tool-calling API support
- Parallel tool call support
- Recursive schema support
- anyOf/oneOf implementations

### Runtime Model Switching
```python
# Switch models at runtime
result = await b.ExtractResume(text, {"client": "Claude"})
result = await b.ExtractResume(text, {"client": "GPT4"})
```

---

## 5. Benchmark Performance

### Berkeley Function Calling Leaderboard (n=1000 per model)

| Model | Function Calling | Python AST | SAP (BAML) |
|-------|-----------------|-----------|------------|
| GPT-3.5 Turbo | 87.5% | 75.8% | **92%** |
| GPT-4o | 87.4% | 82.1% | **93%** |
| Claude 3 Haiku | 57.3% | 82.6% | **91.7%** |
| GPT-4o Mini | 19.8% | 51.8% | **92.4%** |
| Claude 3.5 Sonnet | 78.1% | 93.8% | **94.4%** |

### Key Advantages
- **2-4x faster** than OpenAI's FC-strict API
- **~4x fewer tokens** than JSON Schema approaches
- **State-of-the-art** for every model tested
- Small models (gpt-3.5-turbo, claude-haiku) perform nearly as well as gpt-4o

---

## 6. Agentic Framework Integration

### BAML vs LangChain/LangGraph

**Key Difference**: LangChain is prompt-centric and becomes brittle with model changes. BAML focuses on deterministic outputs through schemas.

**BAML Advantages for Agents**:
- Runtime model/prompt/schema modifications
- Match right model to right task easily
- Self-optimizing autonomous agents possible
- Doesn't require Python proficiency

### BAML + LangGraph (Complementary Use)

Example: [Hekmatica](https://github.com/kargarisaac/Hekmatica) project

**Architecture**:
```
├── agent.py           → LangGraph orchestration (state management)
├── tools.py           → Tool implementations
└── baml_src/          → BAML LLM function definitions
    ├── clients.baml
    ├── clarify_question.baml
    ├── generate_subqueries.baml
    ├── plan_steps.baml
    ├── rank_results.baml
    └── answer_question.baml
```

**Division of Labor**:
- **LangGraph**: Workflow orchestration, state transitions, node connections
- **BAML**: All LLM interactions (clarification, subquery generation, ranking, synthesis)

### Future Plans
BoundaryML has indicated they're developing orchestration capabilities - "will have an answer to langgraph this year" - suggesting native agentic workflow support is coming.

---

## 7. Generated Code Usage

### Python
```python
from baml_client import b
from baml_client.types import DealAnalysis

result = b.ClassifyDeal(deal_text)
print(f"Deal Type: {result.dealType}")
print(f"Amount: {result.amount} {result.currency}")
```

### TypeScript
```typescript
import { b } from './baml_client';

const result = await b.ClassifyDeal(dealText);
console.log(`Deal Type: ${result.dealType}`);
```

### Streaming Support
```python
async for partial in b.stream.ExtractResume(text):
    print(partial.name)  # Access partial object as it streams
```

---

## 8. Use Cases

1. **Data Extraction**: Resume parsing, PDF extraction, structured data from unstructured text
2. **Classification**: Sentiment analysis, deal type classification
3. **Code Analysis**: Code review, static analysis summaries
4. **Agentic Workflows**: Multi-step reasoning, RAG systems, chatbots
5. **Knowledge Graph Construction**: Entity extraction, relationship mapping

---

## 9. Getting Started

### Installation
```bash
# Install CLI
pip install baml  # or npm install @boundaryml/baml

# Initialize project
baml init

# Generate client code
baml-cli generate
```

### IDE Support
- **VSCode Extension**: Syntax highlighting, playground, testing
- **Cursor**: Native support
- **JetBrains/Neovim**: Planned

---

## 10. AWS Integration Analysis

### AWS Bedrock Support (Native)

BAML has **full native support for AWS Bedrock** via the Converse API. [AWS Bedrock Docs](https://docs.boundaryml.com/ref/llm-client-providers/aws-bedrock)

**Configuration Example**:
```baml
client<llm> BedrockClaude {
  provider aws-bedrock
  options {
    model "anthropic.claude-3-5-sonnet-20241022-v1:0"
    region "us-east-1"
    inference_configuration {
      max_tokens 1000
      temperature 0.7
    }
  }
}
```

**Supported Models**:
- Claude: opus-4-1, sonnet-4, 3-5-haiku variants
- Llama: Llama 4 (maverick-17b), Llama 3.3 (70b)
- All text-output models via Converse API

**Authentication Hierarchy**:
1. Explicit BAML configuration
2. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION`)
3. AWS config files (`~/.aws/credentials`)
4. IAM instance roles (EC2/ECS/Lambda)

**Production Features**:
- Cross-account access via STS assume-role
- VPC endpoint configuration
- Full SigV4 signed requests
- Media handling (images, audio, PDF, video)

### AWS Strands SDK Comparison

[AWS Strands Agents](https://strandsagents.com/) is a **separate, competing framework** from AWS, not integrated with BAML.

| Aspect | BAML | AWS Strands |
|--------|------|-------------|
| **Focus** | Structured output from LLMs | Agent orchestration |
| **Approach** | Schema-Aligned Parsing | Model-driven agent loops |
| **Owner** | BoundaryML (YC startup) | AWS (open source) |
| **Bedrock Support** | Yes (provider) | Yes (default provider) |
| **Language** | Multi-lang DSL (Rust core) | Python/TypeScript |
| **MCP Support** | Not mentioned | Native MCP tool support |

**Key Insight**: BAML and Strands solve different problems:
- **BAML**: "How do I reliably get structured data from an LLM?"
- **Strands**: "How do I orchestrate agent workflows with tools?"

They could theoretically be used together (BAML for structured outputs within Strands tools), but there's no official integration. Strands has its own approach to model output handling.

---

## 11. Is BAML Neurosymbolic?

### Analysis

**Short Answer**: BAML exhibits neurosymbolic characteristics but isn't explicitly marketed as such.

### Neurosymbolic AI Definition
Neurosymbolic AI combines:
- **Neural Networks**: Pattern recognition, learning from data (System 1)
- **Symbolic Reasoning**: Logical inference, explainability, rules (System 2)

### BAML's Components

| Component | Type | Description |
|-----------|------|-------------|
| LLM Calls | **Neural** | Pattern recognition, NLU, generation |
| Schema Definitions | **Symbolic** | Formal type system with constraints |
| SAP Algorithm | **Symbolic** | Rule-based error correction (<10ms) |
| Type Validation | **Symbolic** | Compile-time and runtime checks |
| Prompt Templates | **Hybrid** | Jinja templates with schema injection |

### How BAML Fits the Neurosymbolic Paradigm

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   LLM (Neural)  │ ──> │  SAP (Symbolic)  │ ──> │ Typed Output    │
│ Natural language│     │ Rule-based fixes │     │ (Validated)     │
│ understanding   │     │ Schema alignment │     │                 │
└─────────────────┘     └──────────────────┘     └─────────────────┘
```

**Neural Elements**:
- Uses LLMs for understanding and generation
- Leverages emergent capabilities of foundation models
- Handles ambiguity and context naturally

**Symbolic Elements**:
- Formal schema language with types (class, enum, union)
- Deterministic parsing algorithm (SAP)
- Compile-time type checking
- Rule-based error correction with known cost functions
- Postel's Law: liberal in accepting, conservative in producing

### Comparison to Other Neurosymbolic Approaches

| System | Neural | Symbolic | Integration |
|--------|--------|----------|-------------|
| **BAML** | LLM | Schema + SAP parser | Post-processing repair |
| **NSCL** | CNN | Symbolic QA | Sequential reasoning |
| **DeepProbLog** | Neural predicates | Prolog logic | Probabilistic logic |
| **LTNs** | Embeddings | First-order logic | Knowledge graphs |

### Why BAML Works (Neurosymbolic Lens)

BAML's effectiveness can be explained through neurosymbolic principles:

1. **Constraint Satisfaction**: Schemas provide formal constraints that the symbolic parser enforces
2. **Error Correction**: SAP algorithm implements edit-distance-style symbolic reasoning
3. **Hybrid Strength**: LLMs handle semantic understanding; symbols handle structural correctness
4. **Reduced Hallucination**: Formal schemas bound the output space

### Verdict

BAML is **functionally neurosymbolic** in that it:
- Uses neural systems (LLMs) for understanding
- Uses symbolic systems (schemas, SAP) for structure and validation
- Combines them at the output boundary

However, it's **not neurosymbolic in the research sense**:
- No neural-symbolic training integration
- No probabilistic logic programming
- No knowledge graph reasoning

**Best Description**: BAML is a **practical neurosymbolic hybrid** that applies symbolic post-processing to neural outputs - a pragmatic engineering solution rather than a theoretical neurosymbolic architecture.

---

## 12. Key Differentiators

| Aspect | BAML | Traditional Approaches |
|--------|------|----------------------|
| Output Reliability | SAP fixes errors | Retry/re-prompt |
| Model Lock-in | Any model, any time | Provider-specific |
| Token Cost | ~4x reduction | Full JSON schema |
| Language Support | Python/TS/Ruby/Go/Java/C#/Rust | Usually Python-only |
| Testing | Built-in, IDE-integrated | External frameworks |
| Latency | <10ms parsing | Variable retry delays |

---

## Sources

- [Boundary Homepage](https://boundaryml.com/)
- [GitHub - BoundaryML/baml](https://github.com/BoundaryML/baml)
- [BAML Documentation](https://docs.boundaryml.com/home)
- [AWS Bedrock Provider Docs](https://docs.boundaryml.com/ref/llm-client-providers/aws-bedrock)
- [Schema-Aligned Parsing Blog](https://boundaryml.com/blog/schema-aligned-parsing)
- [Structured Output Methods Comparison](https://boundaryml.com/blog/structured-output-from-llms)
- [SOTA Function Calling Benchmark](https://boundaryml.com/blog/sota-function-calling)
- [The Data Quarry - BAML Building Blocks](https://thedataquarry.com/blog/baml-is-building-blocks-for-ai-engineers/)
- [The Data Quarry - BAML Agentic Workflows](https://thedataquarry.com/blog/baml-and-future-agentic-workflows/)
- [The Data Exchange - BAML Revolution](https://thedataexchange.media/baml-revolution-in-ai-engineering/)
- [Hekmatica - BAML + LangGraph Example](https://github.com/kargarisaac/Hekmatica)
- [AWS Strands Agents](https://strandsagents.com/)
- [AWS Strands Blog](https://aws.amazon.com/blogs/opensource/introducing-strands-agents-an-open-source-ai-agents-sdk/)
- [Y Combinator - Boundary](https://www.ycombinator.com/companies/boundary)
