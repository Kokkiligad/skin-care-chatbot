print("✅ LOOKUP CHATBOT LOADED")

INGREDIENT_DICT = {
    "hyaluronic acid": "hydration",
    "sodium hyaluronate": "hydration",
    "niacinamide": "brightening",
    "vitamin b3": "brightening",
    "vitamin c": "brightening",
    "ascorbic acid": "brightening",
    "l-ascorbic acid": "brightening",
    "salicylic acid": "acne reduction",
    "bha": "acne reduction",
    "retinol": "anti-aging",
    "retinyl palmitate": "anti-aging",
    "glycolic acid": "exfoliation",
    "aha": "exfoliation",
    "ceramides": "barrier repair",
    "panthenol": "soothing",
    "zinc oxide": "uv protection",
    "titanium dioxide": "uv protection",
    "azelaic acid": "acne reduction",
    "alpha arbutin": "brightening"
}

GUIDANCE_DICT = {
    "hydration": "Use daily to keep skin moisturized.",
    "brightening": "Helps even skin tone and reduce dullness.",
    "acne reduction": "Use carefully, preferably at night.",
    "anti-aging": "Apply at night and use sunscreen during the day.",
    "exfoliation": "Use 2-3 times per week to avoid irritation.",
    "barrier repair": "Restores and protects the skin barrier.",
    "soothing": "Calms redness and irritation.",
    "uv protection": "Use during the daytime for sun protection."
}

def analyze_input(text):
    text = text.lower().strip()

    # Exact match
    if text in INGREDIENT_DICT:
        effect = INGREDIENT_DICT[text]
        return {
            "effect": effect,
            "guidance": GUIDANCE_DICT.get(effect)
        }

    # Partial match (smart fallback)
    for key in INGREDIENT_DICT:
        if key in text:
            effect = INGREDIENT_DICT[key]
            return {
                "effect": effect,
                "guidance": GUIDANCE_DICT.get(effect)
            }

    return {
        "effect": "Unknown",
        "guidance": "Ingredient not found in database."
    }
