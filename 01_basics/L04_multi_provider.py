"""
Level 4: Multi-Provider Configuration
=====================================

Goal: Configure multiple LLM providers and resilience strategies

Key Concepts:
- client<llm> declaration syntax for different providers
- Provider types: openai, anthropic, openai-generic (LiteLLM proxy), fallback, round-robin
- Environment variable references: env.VAR_NAME
- Fallback strategy: try providers in sequence until success
- Round-robin strategy: load balance across multiple providers

Prerequisites:
- LiteLLM proxy running: cd ../litellm-proxy && docker compose up -d
- BAML client generated: uv run baml-cli generate
"""

import sys
sys.path.insert(0, '..')

from baml_client import b
from baml_client.types import ProviderDemo


def demo_client_concepts():
    """Explain what BAML clients are."""
    print("-" * 60)
    print("What is a BAML Client?")
    print("-" * 60)
    print()
    print("A client<llm> declaration configures how BAML connects to an LLM.")
    print()
    print("Basic syntax:")
    print("  client<llm> ClientName {")
    print("    provider <provider-type>")
    print("    retry_policy <policy>  // optional")
    print("    options {")
    print('      model "model-name"')
    print("      api_key env.VAR_NAME  // environment variable")
    print('      base_url "http://..."  // for proxies')
    print("    }")
    print("  }")
    print()


def demo_provider_types():
    """List available provider types."""
    print("-" * 60)
    print("Provider Types")
    print("-" * 60)
    print()
    print("Direct API providers:")
    print("  openai          - OpenAI API (GPT models)")
    print("  anthropic       - Anthropic API (Claude models)")
    print("  google-ai       - Google AI API (Gemini models)")
    print("  aws-bedrock     - AWS Bedrock (uses AWS credentials)")
    print("  azure-openai    - Azure-hosted OpenAI")
    print("  vertex-ai       - Google Vertex AI")
    print()
    print("Proxy/compatible providers:")
    print("  openai-generic  - Any OpenAI-compatible API")
    print("                    (LiteLLM, Ollama, OpenRouter, vLLM)")
    print()
    print("Resilience providers:")
    print("  fallback        - Try clients in order until success")
    print("  round-robin     - Alternate between clients")
    print()


def demo_env_variables():
    """Explain environment variable usage."""
    print("-" * 60)
    print("Environment Variables")
    print("-" * 60)
    print()
    print("Use env.VAR_NAME to reference environment variables:")
    print()
    print("  client<llm> MyClient {")
    print("    provider openai")
    print("    options {")
    print("      api_key env.OPENAI_API_KEY  // reads $OPENAI_API_KEY")
    print("    }")
    print("  }")
    print()
    print("Common variables:")
    print("  OPENAI_API_KEY       - OpenAI")
    print("  ANTHROPIC_API_KEY    - Anthropic")
    print("  GOOGLE_API_KEY       - Google AI")
    print("  AWS_ACCESS_KEY_ID    - AWS Bedrock")
    print("  AWS_SECRET_ACCESS_KEY")
    print()
    print("This project uses LiteLLM proxy, so API keys are")
    print("configured in the proxy, not in BAML clients.")
    print()


def demo_provider_comparison():
    """Call different providers and compare responses."""
    print("-" * 60)
    print("Demo: Calling Different Providers")
    print("-" * 60)
    print()

    question = "What is the speed of light in km/s?"
    print(f"Question: '{question}'")
    print()

    providers = [
        ("Claude Haiku", b.AskHaiku),
        ("Claude Sonnet", b.AskSonnet),
        ("Gemini Flash", b.AskGemini),
    ]

    for name, func in providers:
        print(f"[{name}]")
        result: ProviderDemo = func(question)
        print(f"  Answer: {result.answer[:80]}...")
        print(f"  Self-identifies as: {result.model_identity[:60]}...")
        print()


def demo_fallback_strategy():
    """Demonstrate fallback resilience."""
    print("-" * 60)
    print("Demo: Fallback Strategy")
    print("-" * 60)
    print()
    print("Configuration (from L04_multi_provider.baml):")
    print("  client<llm> L04_Fallback {")
    print("    provider fallback")
    print("    options {")
    print("      strategy [LiteLLMHaiku, LiteLLMGemini, LiteLLMSonnet]")
    print("    }")
    print("  }")
    print()
    print("Behavior: Tries each client in order until one succeeds.")
    print("Use case: High availability, graceful degradation.")
    print()

    result: ProviderDemo = b.AskWithFallback("What is Python?")
    print(f"Result: {result.answer[:80]}...")
    print(f"Answered by: {result.model_identity[:60]}...")
    print()


def demo_roundrobin_strategy():
    """Demonstrate round-robin load balancing."""
    print("-" * 60)
    print("Demo: Round-Robin Strategy")
    print("-" * 60)
    print()
    print("Configuration (from L04_multi_provider.baml):")
    print("  client<llm> L04_RoundRobin {")
    print("    provider round-robin")
    print("    options {")
    print("      strategy [LiteLLMHaiku, LiteLLMGemini]")
    print("    }")
    print("  }")
    print()
    print("Behavior: Alternates between clients on each call.")
    print("Use case: Load balancing, cost distribution, rate limit avoidance.")
    print()

    print("Calling 3 times to see rotation:")
    questions = ["Name a fruit.", "Name a color.", "Name an animal."]

    for i, q in enumerate(questions, 1):
        result: ProviderDemo = b.AskWithRoundRobin(q)
        model = result.model_identity[:40]
        answer = result.answer[:30]
        print(f"  Call {i}: {model}... -> {answer}...")
    print()


def main():
    print("=" * 60)
    print("Level 4: Multi-Provider Configuration")
    print("=" * 60)
    print()

    try:
        demo_client_concepts()
        demo_provider_types()
        demo_env_variables()
        demo_provider_comparison()
        demo_fallback_strategy()
        demo_roundrobin_strategy()

    except Exception as e:
        print(f"Error: {e}")
        print()
        print("Make sure LiteLLM proxy is running:")
        print("  cd ../litellm-proxy && docker compose up -d")
        return 1

    print("=" * 60)
    print("Level 4 Complete!")
    print("=" * 60)
    print()
    print("Key Learnings:")
    print("1. client<llm> declares LLM provider configuration")
    print("2. Provider types: openai, anthropic, google-ai, aws-bedrock, openai-generic")
    print("3. openai-generic works with any OpenAI-compatible API (LiteLLM, Ollama)")
    print("4. env.VAR_NAME references environment variables for secrets")
    print("5. fallback: tries providers in sequence until success")
    print("6. round-robin: alternates between providers for load balancing")
    print()
    print("Next: Run `/reflect 4` to capture learnings")

    return 0


if __name__ == "__main__":
    exit(main())
