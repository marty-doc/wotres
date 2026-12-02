# gui.platform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform
- **Objects:** 1
- **Updated:** 2026-12-02 11:14:51

## Objects

### gui.platform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "base", 
    "catalog_service", 
    "product_purchase", 
    "products_fetcher", 
    "wgnp"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.platform - **IMPORTS** -> gui.platform.base (Runtime module namespace reference)
- gui.platform - **IMPORTS** -> gui.platform.product_purchase (Runtime module namespace reference)
- gui.platform - **IMPORTS** -> gui.platform.wgnp (Runtime module namespace reference)
- gui.platform - **IMPORTS** -> gui.platform.products_fetcher (Runtime module namespace reference)
- gui.platform - **IMPORTS** -> gui.platform.catalog_service (Runtime module namespace reference)