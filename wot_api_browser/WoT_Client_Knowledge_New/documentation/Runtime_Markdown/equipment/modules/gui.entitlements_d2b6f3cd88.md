# gui.entitlements

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.entitlements
- **Objects:** 1
- **Updated:** 2026-12-02 11:04:59

## Objects

### gui.entitlements

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/entitlements/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "entitlement_common", 
    "entitlement_model", 
    "entitlements_controller", 
    "entitlements_requester", 
    "tankmen_entitlements_cache"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.entitlements - **IMPORTS** -> gui.entitlements.tankmen_entitlements_cache (Runtime module namespace reference)
- gui.entitlements - **IMPORTS** -> gui.entitlements.entitlements_controller (Runtime module namespace reference)
- gui.entitlements - **IMPORTS** -> gui.entitlements.entitlements_requester (Runtime module namespace reference)
- gui.entitlements - **IMPORTS** -> gui.entitlements.entitlement_model (Runtime module namespace reference)
- gui.entitlements - **IMPORTS** -> gui.entitlements.entitlement_common (Runtime module namespace reference)