# comp7_light.gui.impl.gen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.gen
- **Objects:** 2
- **Updated:** 2026-12-02 10:58:38

## Objects

### comp7_light.gui.impl.gen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/gen/__init__.pyc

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

### comp7_light.gui.impl.gen.R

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

- comp7_light.gui.impl.gen - **IMPORTS** -> comp7_light.gui.impl.gen.view_models (Runtime module namespace reference)
- comp7_light.gui.impl.gen - **IMPORTS** -> comp7_light.gui.impl.gen.resources (Runtime module namespace reference)