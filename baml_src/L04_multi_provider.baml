// Level 4: Multi-Provider Configuration
// Goal: Configure multiple LLM providers and resilience strategies
//
// Key Concepts:
// - client<llm> declaration syntax
// - Provider types: openai, anthropic, openai-generic (LiteLLM), fallback, round-robin
// - Environment variable references: env.VAR_NAME
// - Fallback strategy: try providers in order until one succeeds
// - Round-robin strategy: load balance across providers

// =============================================================================
// L04 RESILIENCE CLIENTS (using LiteLLM proxy)
// =============================================================================

// Fallback: Try Haiku first, then Gemini, then Sonnet
// Use case: High availability - if one provider has issues, use the next
client<llm> L04_Fallback {
  provider fallback
  options {
    strategy [LiteLLMHaiku, LiteLLMGemini, LiteLLMSonnet]
  }
}

// Round-Robin: Distribute load across Haiku and Gemini
// Use case: Load balancing, avoiding rate limits, cost distribution
client<llm> L04_RoundRobin {
  provider round-robin
  options {
    strategy [LiteLLMHaiku, LiteLLMGemini]
  }
}

// =============================================================================
// DEMO CLASS - Response structure for provider comparison
// =============================================================================

class ProviderDemo {
  answer string @description("The answer to the question")
  model_identity string @description("How the model identifies itself when asked")
}

// =============================================================================
// FUNCTIONS - Each uses a different provider
// =============================================================================

// Uses Claude Haiku via LiteLLM proxy (fast, cheap)
function AskHaiku(question: string) -> ProviderDemo {
  client LiteLLMHaiku

  prompt #"
    {{ _.role("user") }}
    Answer briefly: {{ question }}

    Also tell me: what AI model are you?

    {{ ctx.output_format }}
  "#
}

// Uses Claude Sonnet via LiteLLM proxy (balanced)
function AskSonnet(question: string) -> ProviderDemo {
  client LiteLLMSonnet

  prompt #"
    {{ _.role("user") }}
    Answer briefly: {{ question }}

    Also tell me: what AI model are you?

    {{ ctx.output_format }}
  "#
}

// Uses Gemini Flash via LiteLLM proxy (fast alternative)
function AskGemini(question: string) -> ProviderDemo {
  client LiteLLMGemini

  prompt #"
    {{ _.role("user") }}
    Answer briefly: {{ question }}

    Also tell me: what AI model are you?

    {{ ctx.output_format }}
  "#
}

// Uses fallback strategy - tries providers in order until success
function AskWithFallback(question: string) -> ProviderDemo {
  client L04_Fallback

  prompt #"
    {{ _.role("user") }}
    Answer briefly: {{ question }}

    Also tell me: what AI model are you?

    {{ ctx.output_format }}
  "#
}

// Uses round-robin strategy - alternates between providers
function AskWithRoundRobin(question: string) -> ProviderDemo {
  client L04_RoundRobin

  prompt #"
    {{ _.role("user") }}
    Answer briefly: {{ question }}

    Also tell me: what AI model are you?

    {{ ctx.output_format }}
  "#
}

// =============================================================================
// TESTS - Verify each provider works
// =============================================================================

// Test Haiku provider
test haiku_responds {
  functions [AskHaiku]
  args {
    question "What is 2+2?"
  }
  @@assert({{ this.answer|length > 0 }})
  @@check(mentions_claude, {{ "claude" in this.model_identity|lower }})
}

// Test Sonnet provider
test sonnet_responds {
  functions [AskSonnet]
  args {
    question "What color is the sky?"
  }
  @@assert({{ this.answer|length > 0 }})
  @@check(mentions_claude, {{ "claude" in this.model_identity|lower }})
}

// Test Gemini provider
test gemini_responds {
  functions [AskGemini]
  args {
    question "Name the largest planet."
  }
  @@assert({{ this.answer|length > 0 }})
  @@check(mentions_google, {{ "google" in this.model_identity|lower }})
}

// Test fallback strategy works
test fallback_works {
  functions [AskWithFallback]
  args {
    question "What is the capital of France?"
  }
  @@assert({{ this.answer|length > 0 }})
  @@assert({{ _.latency_ms < 30000 }})
}

// Test round-robin strategy works
test roundrobin_works {
  functions [AskWithRoundRobin]
  args {
    question "Name a continent."
  }
  @@assert({{ this.answer|length > 0 }})
}
