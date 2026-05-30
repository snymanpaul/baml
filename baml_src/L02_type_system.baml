// Level 2: Type System
// Goal: Master BAML's complete type system

// =============================================================================
// ENUMS - Constrained value sets
// =============================================================================

// Basic enum - LLM must output one of these exact values
enum ProductCategory {
  ELECTRONICS
  CLOTHING
  FOOD
  HOME
  OTHER
}

// Enum with descriptions - helps LLM understand when to use each value
enum Availability {
  IN_STOCK @description("Product is available for immediate purchase")
  LOW_STOCK @description("Less than 5 items remain in inventory")
  OUT_OF_STOCK @description("Product is currently unavailable")
  PREORDER @description("Available for pre-order, not yet released")
}

// =============================================================================
// CLASS - Structured output with all type features
// =============================================================================

class Product {
  // PRIMITIVES - Basic types
  name string @description("Product name")
  price float @description("Price in USD")
  quantity int @description("Current stock count")
  isActive bool @description("Whether product is currently listed for sale")

  // OPTIONAL FIELDS - May be None if not mentioned in text
  description string? @description("Product description if provided")
  rating float? @description("Average customer rating 1-5 if reviewed")

  // ENUMS - Constrained to defined values
  category ProductCategory
  availability Availability

  // ARRAYS - List of values
  tags string[] @description("Product tags or keywords")

  // LITERAL TYPES - Union of exact string values
  condition "new" | "used" | "refurbished" @description("Product condition")

  // UNION TYPES - Field can be different types
  // discount can be: int (e.g., 10 for 10%), string (e.g., "BOGO", "clearance"), or null
  discount int | string | null @description("Discount: percentage as int, promo code as string, or null if none")
}

// =============================================================================
// FUNCTION - Extract structured Product from text
// =============================================================================

function ExtractProduct(text: string) -> Product {
  client LiteLLMHaiku

  prompt #"
    {{ _.role("user") }}
    Extract product information from the following text.
    If information is not provided, use reasonable defaults:
    - quantity: 0 if not mentioned
    - isActive: true unless stated otherwise
    - tags: empty array if none mentioned
    - discount: use int for percentage (e.g., "20% off" → 20), string for promo codes (e.g., "BOGO"), null if no discount

    Text to analyze:
    {{ text }}

    {{ ctx.output_format }}
  "#
}

// =============================================================================
// TESTS - Verify extraction works correctly
// =============================================================================

// Test 1: Full product with all fields present
test electronics_full {
  functions [ExtractProduct]
  args {
    text "iPhone 15 Pro - $999.99, brand new condition. Category: Electronics. In stock with 42 units available. Tags: smartphone, apple, mobile, 5G. Rated 4.8 stars. Premium flagship smartphone with titanium design."
  }
}

// Test 2: Product with optional fields missing (no description, no rating)
test clothing_minimal {
  functions [ExtractProduct]
  args {
    text "Blue Cotton T-Shirt, $24.99. Clothing. Low stock (3 left). Refurbished. Tags: casual, summer."
  }
}

// Test 3: Out of stock product (no discount - null)
test food_out_of_stock {
  functions [ExtractProduct]
  args {
    text "Organic Maple Syrup - $15.00, used condition. Food category. Currently out of stock. No tags."
  }
}

// Test 4: Product with percentage discount (int union type)
test discount_percentage {
  functions [ExtractProduct]
  args {
    text "Gaming Headset - $79.99, 25% off! Brand new. Electronics. In stock (15 available). Tags: gaming, audio, wireless."
  }
}

// Test 5: Product with promo code discount (string union type)
test discount_promo_code {
  functions [ExtractProduct]
  args {
    text "Winter Jacket - $149.99, new condition. Clothing. Use code WINTERBOGO for buy-one-get-one. Low stock. Tags: outerwear, winter."
  }
}
