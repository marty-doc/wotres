# gui.collection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.collection
- **Objects:** 1
- **Updated:** 2026-12-02 11:04:51

## Objects

### gui.collection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "account_settings", 
    "collections_constants", 
    "collections_helpers", 
    "entitlements_cache", 
    "loggers", 
    "resources", 
    "sounds"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.collection - **IMPORTS** -> gui.collection.loggers (Runtime module namespace reference)
- gui.collection - **IMPORTS** -> gui.collection.entitlements_cache (Runtime module namespace reference)
- gui.collection - **IMPORTS** -> gui.collection.collections_constants (Runtime module namespace reference)
- gui.collection - **IMPORTS** -> gui.collection.account_settings (Runtime module namespace reference)
- gui.collection - **IMPORTS** -> gui.collection.collections_helpers (Runtime module namespace reference)
- gui.collection - **IMPORTS** -> gui.collection.sounds (Runtime module namespace reference)
- gui.collection - **IMPORTS** -> gui.collection.resources (Runtime module namespace reference)