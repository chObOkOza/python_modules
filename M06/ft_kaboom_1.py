print("=== Kaboom 1 ===", flush=True)
print("Access to alchemy/grimoire/dark_spellbook.py directly", flush=True)
print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION", flush=True)

from alchemy.grimoire.dark_spellbook import (  # noqa: E402,F401
    dark_spell_record,
)
