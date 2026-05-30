# Level 4 Reflection: Multi-Provider Configuration

**Date**: 2025-12-15
**Level**: 4 - Multi-Provider

## 1. Summary

Level 4 covered configuring multiple LLM providers in BAML using `client<llm>` declarations. Key concepts included provider types (openai, anthropic, openai-generic for proxies), environment variable references with `env.VAR_NAME`, and resilience strategies (fallback for high availability, round-robin for load balancing). The level demonstrated how to switch between Claude, Gemini, and other models through a LiteLLM proxy.

## 2. Key Insights

1. **openai-generic is the universal connector** - Works with any OpenAI-compatible API: LiteLLM, Ollama, OpenRouter, vLLM. This is the key for proxy setups.

2. **Resilience is declarative** - Fallback and round-robin strategies are just provider types with a `strategy` array of clients. No code changes needed.

3. **Model self-identification varies** - Gemini identifies as "Google" not "Gemini". Claude identifies as "Claude" or "Anthropic". Tests must account for this.

4. **Proxy simplifies key management** - With LiteLLM proxy, API keys are configured once in the proxy, not in each BAML client. Clients just use a placeholder key.

5. **Round-robin actually alternates** - The demo clearly showed rotation: Gemini -> Haiku -> Gemini across 3 calls.

## 3. Mistakes Made

| Mistake | Learning |
|---------|----------|
| Used `gemini-2.0-flash` model name | LiteLLM proxy had `gemini-2.5-flash` available. Always verify available models via `/v1/models` endpoint. |
| Check for "gemini" in model identity | Gemini identifies as "trained by Google", not "Gemini". Check for "google" only. |
| Initial check was `"gemini" or "google"` | Redundant - should ONLY check "google" since that's what Gemini actually returns. |

## 4. Patterns Established

### Client Declaration Pattern
```baml
client<llm> ClientName {
  provider openai-generic  // or openai, anthropic, etc.
  retry_policy PolicyName  // optional
  options {
    base_url "http://localhost:4000/v1"
    model "model-alias"
    api_key "sk-local"  // or env.VAR_NAME
  }
}
```

### Fallback Pattern (High Availability)
```baml
client<llm> MyFallback {
  provider fallback
  options {
    strategy [FastClient, ReliableClient, BackupClient]
  }
}
```

### Round-Robin Pattern (Load Balancing)
```baml
client<llm> MyLoadBalancer {
  provider round-robin
  options {
    strategy [Client1, Client2, Client3]
  }
}
```

### Model Identity Check Pattern
```baml
// Claude models
@@check(is_claude, {{ "claude" in this.model_identity|lower }})

// Gemini models - check for "google", not "gemini"
@@check(is_gemini, {{ "google" in this.model_identity|lower }})
```

## 5. Questions for Future Levels

1. **How do retry policies interact with fallback?** - If a client in a fallback chain has a retry policy, does it retry before moving to the next client?

2. **Can you nest resilience strategies?** - E.g., a round-robin of fallback clients?

3. **How do you handle provider-specific options?** - e.g., temperature, max_tokens - are they in `options` or elsewhere?

4. **What about streaming with multi-provider?** - Does fallback work with streaming responses?

5. **Cost tracking per provider** - How to monitor which provider handled which request for cost attribution?

## 6. Session Cost

- **Requests**: ~400
- **Cost**: ~$0.02
- **Models used**: claude-3-5-haiku, claude-sonnet-4, gemini-2.5-flash

## 7. Files Created

- `baml_src/L04_multi_provider.baml` - Client definitions, functions, tests
- `01_basics/L04_multi_provider.py` - Educational Python script

## 8. Tests

All 5 tests passing:
- `haiku_responds` - Claude Haiku works
- `sonnet_responds` - Claude Sonnet works
- `gemini_responds` - Gemini works (checks for "google")
- `fallback_works` - Fallback strategy works
- `roundrobin_works` - Round-robin strategy works

## 9. Checklist

- [x] Reflection file created
- [x] Observations added to JSONL
- [x] CLAUDE.md updated with L4 learnings
- [x] Code is working and tested
