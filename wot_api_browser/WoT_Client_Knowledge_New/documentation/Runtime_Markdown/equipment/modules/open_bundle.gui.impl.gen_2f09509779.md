# open_bundle.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 11:22:18

## Objects

### open_bundle.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/gen/__init__.pyc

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

**Additional Topics:** User Interface, Store and Purchases

### open_bundle.gui.impl.gen.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Store and Purchases

## Relationships

- open_bundle.gui.impl.gen - **IMPORTS** -> open_bundle.gui.impl.gen.view_models (Runtime module namespace reference)
- open_bundle.gui.impl.gen - **IMPORTS** -> open_bundle.gui.impl.gen.resources (Runtime module namespace reference)