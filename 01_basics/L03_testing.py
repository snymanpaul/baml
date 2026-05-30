"""
Level 3: Built-in Testing
=========================

Goal: Test BAML functions without writing code

Key Concepts:
- Test blocks in .baml files define test cases declaratively
- baml-cli test command runs all tests from command line
- VSCode playground provides interactive testing with live feedback
- @@assert() - hard assertions that fail the test if not met
- @@check() - soft checks that record results without failing
- Available variables: this (result), _.result, _.latency_ms, _.checks.$NAME

Why BAML Tests Matter:
1. No Python/TypeScript code needed - tests live alongside definitions
2. Immediate feedback in VSCode playground
3. CI/CD integration via baml-cli test
4. Type-safe validation of LLM outputs

Prerequisites:
- LiteLLM proxy running: cd ../litellm-proxy && docker compose up -d
- BAML client generated: uv run baml-cli generate
"""

import sys
import subprocess
sys.path.insert(0, '..')

from baml_client import b
from baml_client.types import ClassificationResult, MessageCategory


def explain_test_syntax():
    """Explain the test block syntax."""
    print("-" * 60)
    print("BAML Test Block Syntax")
    print("-" * 60)
    print()
    print("A test block has this structure:")
    print()
    print('  test TestName {')
    print('    functions [FunctionName]')
    print('    args {')
    print('      paramName "value"')
    print('    }')
    print('    @@check(name, {{ condition }})')
    print('    @@assert({{ condition }})')
    print('  }')
    print()
    print("Key elements:")
    print("  - functions: Which function(s) to test")
    print("  - args: Input parameters (matches function signature)")
    print("  - @@check: Soft check - records pass/fail but doesn't stop test")
    print("  - @@assert: Hard assertion - test fails if condition is false")
    print()


def explain_available_variables():
    """Explain variables available in test assertions."""
    print("-" * 60)
    print("Variables Available in Assertions")
    print("-" * 60)
    print()
    print("  this           -> The function's return value")
    print("  _.result       -> Same as 'this'")
    print("  _.latency_ms   -> Time taken for the LLM call in milliseconds")
    print("  _.checks.$NAME -> Boolean result of a named @@check")
    print()
    print("Examples:")
    print('  @@assert({{ this.category == "QUESTION" }})')
    print("  @@assert({{ _.latency_ms < 5000 }})")
    print("  @@check(valid, {{ this.confidence > 0.5 }})")
    print("  @@assert({{ _.checks.valid }})  // Compound check")
    print()


def explain_cli_commands():
    """Explain baml-cli test commands."""
    print("-" * 60)
    print("CLI Commands for Running Tests")
    print("-" * 60)
    print()
    print("  uv run baml-cli test")
    print("    -> Run all tests in all .baml files")
    print()
    print("  uv run baml-cli test -i 'ClassifyMessage::'")
    print("    -> Run tests for a specific function")
    print()
    print("  uv run baml-cli test -i 'ClassifyMessage::basic_question'")
    print("    -> Run a specific test by name")
    print()
    print("  uv run baml-cli test --parallel 5")
    print("    -> Run tests with 5 parallel workers")
    print()


def show_test_scenarios():
    """List the test scenarios defined in L03_testing.baml."""
    print("-" * 60)
    print("Test Scenarios in L03_testing.baml")
    print("-" * 60)
    print()
    tests = [
        ("basic_question", "Basic test - inputs only, no assertions"),
        ("question_with_assertion", "@@assert for exact enum match"),
        ("complaint_with_check", "@@check for soft validation"),
        ("feedback_multiple_assertions", "Multiple @@assert conditions"),
        ("greeting_with_latency", "Performance test with _.latency_ms"),
        ("ambiguous_message", "Edge case - minimal/unclear input"),
        ("minimal_input", "Edge case - 'ok' as input"),
        ("multiline_complaint", "Multi-line input with #\" \"#"),
        ("greeting_compound_checks", "Compound checks with _.checks.$NAME"),
    ]

    for name, description in tests:
        print(f"  {name}")
        print(f"    -> {description}")
    print()


def demo_programmatic_call():
    """Show that the function also works programmatically."""
    print("-" * 60)
    print("Demo: Direct Function Call (for comparison)")
    print("-" * 60)
    print()
    print("While tests are defined in .baml files, you can also call")
    print("functions directly from Python:")
    print()

    try:
        result: ClassificationResult = b.ClassifyMessage("How do I reset my password?")
        print(f"  Input: 'How do I reset my password?'")
        print(f"  category:   {result.category} (MessageCategory)")
        print(f"  confidence: {result.confidence} (float)")
        print(f"  reasoning:  {result.reasoning}")
        print()
        print("Key Insight: BAML tests and Python calls use the same function.")
        print("Tests are for validation; Python calls are for production use.")
    except Exception as e:
        print(f"  Error: {e}")
        print("  (LiteLLM proxy may not be running)")
    print()


def demo_run_cli_test():
    """Demonstrate running a test via CLI."""
    print("-" * 60)
    print("Demo: Running a Test via CLI")
    print("-" * 60)
    print()
    print("Running: uv run baml-cli test -i 'ClassifyMessage::basic_question'")
    print()

    try:
        result = subprocess.run(
            ["uv", "run", "baml-cli", "test", "-i", "ClassifyMessage::basic_question"],
            capture_output=True,
            text=True,
            timeout=60
        )
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            # Filter out info lines, show relevant output
            lines = result.stderr.strip().split('\n')
            for line in lines:
                if '[BAML ERROR]' in line or not line.startswith('2025-'):
                    print(line)
        print(f"Exit code: {result.returncode}")
    except subprocess.TimeoutExpired:
        print("Test timed out (60s)")
    except FileNotFoundError:
        print("Error: baml-cli not found. Run 'uv sync' to install.")
    print()


def main():
    print("=" * 60)
    print("Level 3: Built-in Testing")
    print("=" * 60)
    print()

    explain_test_syntax()
    explain_available_variables()
    explain_cli_commands()
    show_test_scenarios()

    print("=" * 60)
    print("Hands-On: Try These Commands")
    print("=" * 60)
    print()
    print("1. Run all L03 tests:")
    print("   uv run baml-cli test -i 'ClassifyMessage::'")
    print()
    print("2. Run a specific test:")
    print("   uv run baml-cli test -i 'ClassifyMessage::basic_question'")
    print()
    print("3. Open VSCode and hover over any test block")
    print("   -> Click 'Run Test' in the CodeLens")
    print()

    # Run demos
    user_input = input("Run demos? (y/n): ").strip().lower()
    if user_input == 'y':
        print()
        demo_run_cli_test()
        demo_programmatic_call()

    print("=" * 60)
    print("Level 3 Complete!")
    print("=" * 60)
    print()
    print("Key Learnings:")
    print("1. test { } blocks define tests declaratively in .baml files")
    print("2. @@assert() = hard failure, @@check() = soft tracking")
    print("3. 'this' refers to function result in assertions")
    print("4. _.latency_ms enables performance testing")
    print("5. _.checks.$NAME enables compound assertions")
    print("6. Enum comparisons use string values: this.category == \"QUESTION\"")
    print("7. baml-cli test runs tests from CLI")
    print("8. VSCode playground provides interactive testing")
    print()
    print("Next: Run `/reflect 3` to capture learnings")

    return 0


if __name__ == "__main__":
    exit(main())
