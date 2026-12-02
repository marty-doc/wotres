# gui.limited_ui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.limited_ui
- **Objects:** 1
- **Updated:** 2026-12-02 11:14:22

## Objects

### gui.limited_ui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/limited_ui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "lui_controller", 
    "lui_rules_storage", 
    "lui_tokens_storage", 
    "lui_tutorial_hints"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.limited_ui - **IMPORTS** -> gui.limited_ui.lui_tutorial_hints (Runtime module namespace reference)
- gui.limited_ui - **IMPORTS** -> gui.limited_ui.lui_rules_storage (Runtime module namespace reference)
- gui.limited_ui - **IMPORTS** -> gui.limited_ui.lui_controller (Runtime module namespace reference)
- gui.limited_ui - **IMPORTS** -> gui.limited_ui.lui_tokens_storage (Runtime module namespace reference)