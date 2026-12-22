from .light_validator import validate_ingredients

_ALLOWED = ["earth", "air", "fire", "water"]


def light_spell_allowed_ingredients() -> list[str]:
    return _ALLOWED


def light_spell_record(spell_name: str, ingredients: str) -> str:
    validation = validate_ingredients(ingredients)
    if validation.endswith(" - VALID"):
        return f"Spell recorded: {spell_name} ({validation})"
    return f"Spell rejected: {spell_name} ({validation})"
