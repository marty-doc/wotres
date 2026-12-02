# advent_calendar_ho.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:22

## Objects

### advent_calendar_ho.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/gen/__init__.pyc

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

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.gen.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

## Relationships

- advent_calendar_ho.gui.impl.gen - **IMPORTS** -> advent_calendar_ho.gui.impl.gen.view_models (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.gen - **IMPORTS** -> advent_calendar_ho.gui.impl.gen.resources (Runtime module namespace reference)