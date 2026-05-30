// Level 1: Hello World
// Goal: Understand basic BAML structure - class, function, prompt

// Define a simple output schema
class Greeting {
  message string @description("A friendly greeting message")
  mood string @description("The mood of the greeting: happy, neutral, or excited")
}

// Create a function that returns structured output
function SayHello(name: string) -> Greeting {
  // Use LiteLLM proxy client (same as aws_agent_1)
  client LiteLLMHaiku

  prompt #"
    {{ _.role("user") }}
    Generate a friendly greeting for {{ name }}.

    {{ ctx.output_format }}
  "#
}

// Test the function - run with `baml-cli test` or VSCode playground
test hello_paul {
  functions [SayHello]
  args {
    name "Paul"
  }
}

test hello_world {
  functions [SayHello]
  args {
    name "World"
  }
}
