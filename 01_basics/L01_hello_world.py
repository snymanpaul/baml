"""
Level 1: Hello World
====================

Goal: Understand basic BAML structure

Key Concepts:
- Class definitions (structured output schema)
- Function definitions (prompt + client + output type)
- {{ ctx.output_format }} - auto-injects schema into prompt
- Generated client usage (type-safe)

Prerequisites:
- LiteLLM proxy running: cd ../litellm-proxy && docker compose up -d
- BAML client generated: baml-cli generate
"""

import sys
sys.path.insert(0, '..')  # Add parent to path for baml_client

from baml_client import b
from baml_client.types import Greeting


def main():
    print("=" * 60)
    print("Level 1: Hello World - Basic BAML Structure")
    print("=" * 60)
    print()

    # Simple call - returns typed Greeting object
    name = "Paul"
    print(f"Calling SayHello('{name}')...")
    print()

    try:
        result: Greeting = b.SayHello(name)

        print("Result (typed Greeting object):")
        print(f"  message: {result.message}")
        print(f"  mood: {result.mood}")
        print()
        print(f"Type: {type(result)}")
        print()

        # Demonstrate type safety - IDE autocomplete works!
        print("Key Insight: The result is a Pydantic model with typed fields.")
        print("No JSON parsing needed - BAML's SAP handles it automatically.")

    except Exception as e:
        print(f"Error: {e}")
        print()
        print("Make sure LiteLLM proxy is running:")
        print("  cd ../litellm-proxy && docker compose up -d")
        return 1

    print()
    print("=" * 60)
    print("Level 1 Complete!")
    print("=" * 60)
    print()
    print("Next: Run `/reflect 1` to capture learnings")

    return 0


if __name__ == "__main__":
    exit(main())
