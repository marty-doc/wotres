# battle_modifiers.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:28

## Objects

### battle_modifiers.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "R", 
    "absolute_import", 
    "resources", 
    "view_models"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers.gui.impl.gen.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- battle_modifiers.gui.impl.gen - **IMPORTS** -> battle_modifiers.gui.impl.gen.view_models (Runtime module namespace reference)
- battle_modifiers.gui.impl.gen - **IMPORTS** -> battle_modifiers.gui.impl.gen.resources (Runtime module namespace reference)