# grinch_progression.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 11:00:35

## Objects

### grinch_progression.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/gen/__init__.pyc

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

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.gen.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

## Relationships

- grinch_progression.gui.impl.gen - **IMPORTS** -> grinch_progression.gui.impl.gen.view_models (Runtime module namespace reference)
- grinch_progression.gui.impl.gen - **IMPORTS** -> grinch_progression.gui.impl.gen.resources (Runtime module namespace reference)