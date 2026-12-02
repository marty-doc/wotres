# one_time_gift.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 11:22:09

## Objects

### one_time_gift.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/impl/gen/__init__.pyc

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

### one_time_gift.gui.impl.gen.R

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

- one_time_gift.gui.impl.gen - **IMPORTS** -> one_time_gift.gui.impl.gen.view_models (Runtime module namespace reference)
- one_time_gift.gui.impl.gen - **IMPORTS** -> one_time_gift.gui.impl.gen.resources (Runtime module namespace reference)