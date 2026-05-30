"""
Level 2: Type System
====================

Goal: Master BAML's complete type system

Key Concepts:
- Primitive types: string, int, float, bool
- Arrays: type[] syntax -> Python list
- Optional fields: type? syntax -> None when absent
- Enums: Constrained value sets -> Python Enum
- Literal types: "new" | "used" | "refurbished" -> exact string values
- Union types: int | string -> Python Union[int, str]
- @description(): Helps LLM understand field purpose

Prerequisites:
- LiteLLM proxy running: cd ../litellm-proxy && docker compose up -d
- BAML client generated: baml-cli generate
"""

import sys
sys.path.insert(0, '..')

from baml_client import b
from baml_client.types import Product, ProductCategory, Availability


def demo_full_product():
    """Demo 1: Product with all fields present."""
    print("-" * 50)
    print("Demo 1: Full Product (all fields present)")
    print("-" * 50)

    text = """
    iPhone 15 Pro - $999.99, brand new condition.
    Category: Electronics. In stock with 42 units available.
    Tags: smartphone, apple, mobile, 5G.
    Rated 4.8 stars.
    Premium flagship smartphone with titanium design.
    """

    print(f"Input text: {text.strip()[:80]}...")
    print()

    result: Product = b.ExtractProduct(text)

    print("Extracted Product:")
    print(f"  name:        {result.name} (string)")
    print(f"  price:       {result.price} (float)")
    print(f"  quantity:    {result.quantity} (int)")
    print(f"  isActive:    {result.isActive} (bool)")
    print(f"  description: {result.description} (string? - optional)")
    print(f"  rating:      {result.rating} (float? - optional)")
    print(f"  category:    {result.category} (enum: {result.category.value})")
    print(f"  availability:{result.availability} (enum: {result.availability.value})")
    print(f"  tags:        {result.tags} (string[])")
    print(f"  condition:   {result.condition} (literal: 'new'|'used'|'refurbished')")
    print()

    # Demonstrate type safety
    print("Type Safety Demonstrations:")
    print(f"  result.category == ProductCategory.ELECTRONICS: {result.category == ProductCategory.ELECTRONICS}")
    print(f"  result.availability == Availability.IN_STOCK: {result.availability == Availability.IN_STOCK}")
    print(f"  result.rating is not None: {result.rating is not None}")
    print(f"  len(result.tags): {len(result.tags)}")
    print()

    return result


def demo_optional_fields():
    """Demo 2: Product with optional fields missing."""
    print("-" * 50)
    print("Demo 2: Minimal Product (optional fields missing)")
    print("-" * 50)

    text = """
    Blue Cotton T-Shirt, $24.99.
    Clothing. Low stock (3 left). Refurbished.
    Tags: casual, summer.
    """

    print(f"Input text: {text.strip()}")
    print()

    result: Product = b.ExtractProduct(text)

    print("Extracted Product:")
    print(f"  name:        {result.name}")
    print(f"  price:       {result.price}")
    print(f"  quantity:    {result.quantity}")
    print(f"  description: {result.description}  <- None (not in text)")
    print(f"  rating:      {result.rating}  <- None (not in text)")
    print(f"  category:    {result.category.value}")
    print(f"  availability:{result.availability.value}")
    print(f"  condition:   {result.condition}")
    print()

    # Demonstrate optional field handling
    print("Optional Field Handling:")
    print(f"  result.description is None: {result.description is None}")
    print(f"  result.rating is None: {result.rating is None}")
    print()

    return result


def demo_enum_values():
    """Demo 3: Show all enum values available."""
    print("-" * 50)
    print("Demo 3: Enum Values (type-safe constraints)")
    print("-" * 50)

    print("ProductCategory values:")
    for cat in ProductCategory:
        print(f"  - {cat.name} = {cat.value}")
    print()

    print("Availability values:")
    for avail in Availability:
        print(f"  - {avail.name} = {avail.value}")
    print()

    print("Key Insight: Enums constrain LLM output to valid values only.")
    print("SAP (Schema-Aligned Parsing) will map similar outputs to these values.")
    print()


def demo_union_types():
    """Demo 4: Union types - field can be different types."""
    print("-" * 50)
    print("Demo 4: Union Types (int | string | null)")
    print("-" * 50)

    # Test 1: Percentage discount (int)
    text_percentage = """
    Gaming Headset - $79.99, 25% off! Brand new.
    Electronics. In stock (15 available). Tags: gaming, audio.
    """
    print("Test A - Percentage discount:")
    print(f"  Input: '25% off'")
    result1: Product = b.ExtractProduct(text_percentage)
    print(f"  discount = {result1.discount} (type: {type(result1.discount).__name__})")
    print()

    # Test 2: Promo code discount (string)
    text_promo = """
    Winter Jacket - $149.99, new condition. Clothing.
    Use code WINTERBOGO for buy-one-get-one. Low stock. Tags: outerwear.
    """
    print("Test B - Promo code discount:")
    print(f"  Input: 'Use code WINTERBOGO'")
    result2: Product = b.ExtractProduct(text_promo)
    print(f"  discount = {result2.discount} (type: {type(result2.discount).__name__})")
    print()

    # Test 3: No discount (null)
    text_no_discount = """
    Organic Maple Syrup - $15.00, used condition. Food. Out of stock.
    """
    print("Test C - No discount:")
    print(f"  Input: (no discount mentioned)")
    result3: Product = b.ExtractProduct(text_no_discount)
    print(f"  discount = {result3.discount} (type: {type(result3.discount).__name__})")
    print()

    print("Key Insight: Union types allow a field to hold different types.")
    print("Python represents this as Union[int, str] or Optional[Union[int, str]].")
    print("Use isinstance() to check the actual type at runtime.")
    print()


def main():
    print("=" * 60)
    print("Level 2: Type System - BAML's Complete Type System")
    print("=" * 60)
    print()

    try:
        # Run all demos
        demo_full_product()
        demo_optional_fields()
        demo_enum_values()
        demo_union_types()

    except Exception as e:
        print(f"Error: {e}")
        print()
        print("Make sure LiteLLM proxy is running:")
        print("  cd ../litellm-proxy && docker compose up -d")
        return 1

    print("=" * 60)
    print("Level 2 Complete!")
    print("=" * 60)
    print()
    print("Key Learnings:")
    print("1. Primitives: string, int, float, bool map directly to Python")
    print("2. Arrays: type[] becomes Python list")
    print("3. Optional: type? returns None when not extracted")
    print("4. Enums: Type-safe Python Enum with .name and .value")
    print("5. Literals: Exact string values, validated by BAML")
    print("6. Unions: int | string becomes Python Union[int, str]")
    print("7. @description(): Guides LLM extraction accuracy")
    print()
    print("Next: Run `/reflect 2` to capture learnings")

    return 0


if __name__ == "__main__":
    exit(main())
