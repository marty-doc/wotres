# story_mode.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 11:22:55

## Objects

### story_mode.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/gen/__init__.pyc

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

### story_mode.gui.impl.gen.R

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

- story_mode.gui.impl.gen - **IMPORTS** -> story_mode.gui.impl.gen.view_models (Runtime module namespace reference)
- story_mode.gui.impl.gen - **IMPORTS** -> story_mode.gui.impl.gen.resources (Runtime module namespace reference)