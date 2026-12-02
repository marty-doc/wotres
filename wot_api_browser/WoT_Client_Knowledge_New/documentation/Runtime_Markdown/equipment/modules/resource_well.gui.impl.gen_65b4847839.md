# resource_well.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_well.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 11:22:36

## Objects

### resource_well.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/impl/gen/__init__.pyc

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

**Additional Topics:** User Interface, Resources and Configuration

### resource_well.gui.impl.gen.R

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

- resource_well.gui.impl.gen - **IMPORTS** -> resource_well.gui.impl.gen.view_models (Runtime module namespace reference)
- resource_well.gui.impl.gen - **IMPORTS** -> resource_well.gui.impl.gen.resources (Runtime module namespace reference)