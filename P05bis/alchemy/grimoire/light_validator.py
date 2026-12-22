def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    text = ingredients.lower()
    valid = any(item in text for item in allowed)
    return f"{ingredients} - {'VALID' if valid else 'INVALID'}"
