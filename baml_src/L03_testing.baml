// Level 3: Built-in Testing
// Goal: Test BAML functions without code using test blocks
//
// Key Concepts:
// - test { } blocks define tests declaratively in .baml files
// - @@assert() - hard assertion, test fails if false
// - @@check() - soft check, records result without failing
// - Variables: this, _.result, _.latency_ms, _.checks.$NAME

// =============================================================================
// ENUM - Simple classification categories for testing
// =============================================================================

enum MessageCategory {
  QUESTION @description("User is asking a question")
  COMPLAINT @description("User is expressing dissatisfaction or frustration")
  FEEDBACK @description("User is providing suggestions or feedback")
  GREETING @description("User is saying hello, goodbye, or pleasantries")
  OTHER @description("Does not fit other categories")
}

// =============================================================================
// CLASS - Result structure with testable fields
// =============================================================================

class ClassificationResult {
  category MessageCategory @description("The primary category of the message")
  confidence float @description("Confidence score from 0.0 to 1.0")
  reasoning string @description("Brief explanation of why this category was chosen")
}

// =============================================================================
// FUNCTION - Simple classifier ideal for testing demonstrations
// =============================================================================

function ClassifyMessage(message: string) -> ClassificationResult {
  client LiteLLMHaiku

  prompt #"
    {{ _.role("user") }}
    Classify the following customer message into one of these categories:
    - QUESTION: User is asking something
    - COMPLAINT: User is unhappy or dissatisfied
    - FEEDBACK: User is providing suggestions
    - GREETING: User is saying hello/goodbye
    - OTHER: Doesn't fit above categories

    Provide a confidence score (0.0-1.0) and brief reasoning.

    Message: {{ message }}

    {{ ctx.output_format }}
  "#
}

// =============================================================================
// TESTS - Demonstrating BAML testing features
// =============================================================================

// -----------------------------------------------------------------------------
// Test 1: Basic test - just inputs, no assertions (simplest form)
// This test always passes if the function returns valid output
// -----------------------------------------------------------------------------
test basic_question {
  functions [ClassifyMessage]
  args {
    message "How do I reset my password?"
  }
}

// -----------------------------------------------------------------------------
// Test 2: Test with @@assert - validate exact enum value
// HARD assertion - test fails if condition is false
// -----------------------------------------------------------------------------
test question_with_assertion {
  functions [ClassifyMessage]
  args {
    message "What are your business hours?"
  }
  @@assert({{ this.category == "QUESTION" }})
}

// -----------------------------------------------------------------------------
// Test 3: Soft check with @@check - records result but doesn't fail test
// Useful for tracking metrics without blocking CI/CD
// -----------------------------------------------------------------------------
test complaint_with_check {
  functions [ClassifyMessage]
  args {
    message "This product broke after one day! I want a refund!"
  }
  @@check(is_complaint, {{ this.category == "COMPLAINT" }})
  @@check(has_confidence, {{ this.confidence > 0.5 }})
}

// -----------------------------------------------------------------------------
// Test 4: Multiple assertions - all must pass
// Demonstrates combining structural and value checks
// -----------------------------------------------------------------------------
test feedback_multiple_assertions {
  functions [ClassifyMessage]
  args {
    message "You should add a dark mode feature, it would really help at night."
  }
  @@assert({{ this.category == "FEEDBACK" }})
  @@assert({{ this.confidence > 0.0 }})
  @@assert({{ this.confidence <= 1.0 }})
  @@assert({{ this.reasoning|length > 0 }})
}

// -----------------------------------------------------------------------------
// Test 5: Latency assertion - performance testing
// Uses _.latency_ms built-in variable for response time checks
// -----------------------------------------------------------------------------
test greeting_with_latency {
  functions [ClassifyMessage]
  args {
    message "Hello! Good morning!"
  }
  @@check(is_greeting, {{ this.category == "GREETING" }})
  @@assert({{ _.latency_ms < 10000 }})
}

// -----------------------------------------------------------------------------
// Test 6: Edge case - ambiguous/minimal input
// Tests how the model handles unclear messages
// -----------------------------------------------------------------------------
test ambiguous_message {
  functions [ClassifyMessage]
  args {
    message "."
  }
  @@check(has_category, {{ this.category != null }})
  @@check(has_reasoning, {{ this.reasoning|length > 0 }})
}

// -----------------------------------------------------------------------------
// Test 7: Edge case - very short input
// Tests model's handling of minimal content
// -----------------------------------------------------------------------------
test minimal_input {
  functions [ClassifyMessage]
  args {
    message "ok"
  }
  @@check(categorized, {{ this.category != null }})
  @@check(has_reasoning, {{ this.reasoning|length > 0 }})
}

// -----------------------------------------------------------------------------
// Test 8: Multi-line message with special characters
// Demonstrates #" "# block string syntax in test args
// -----------------------------------------------------------------------------
test multiline_complaint {
  functions [ClassifyMessage]
  args {
    message #"
      I am extremely frustrated with your service!

      First, the delivery was late by 3 days.
      Second, the product was damaged.
      Third, nobody answered my calls.

      This is unacceptable!!!
    "#
  }
  @@assert({{ this.category == "COMPLAINT" }})
  @@check(high_confidence, {{ this.confidence >= 0.7 }})
}

// -----------------------------------------------------------------------------
// Test 9: Compound check - reference previous checks with _.checks.$NAME
// Demonstrates building complex validations from simple checks
// -----------------------------------------------------------------------------
test greeting_compound_checks {
  functions [ClassifyMessage]
  args {
    message "Hi there, hope you're having a great day!"
  }
  @@check(valid_category, {{ this.category != null }})
  @@check(valid_confidence, {{ this.confidence >= 0.0 and this.confidence <= 1.0 }})
  @@check(valid_reasoning, {{ this.reasoning|length > 0 }})
  @@assert({{ _.checks.valid_category and _.checks.valid_confidence and _.checks.valid_reasoning }})
}
