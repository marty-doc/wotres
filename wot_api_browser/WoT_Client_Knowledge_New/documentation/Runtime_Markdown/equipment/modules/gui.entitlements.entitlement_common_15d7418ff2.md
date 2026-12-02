# gui.entitlements.entitlement_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.entitlements.entitlement_common
- **Objects:** 3
- **Updated:** 2026-12-02 11:04:59

## Objects

### gui.entitlements.entitlement_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/entitlements/entitlement_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ENTITLEMENTS", 
    "LOOT_BOX_COUNTER_ENTITLEMENT", 
    "_CONSUMERS", 
    "dependency", 
    "iterConsumers", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.entitlements.entitlement_common.LOOT_BOX_COUNTER_ENTITLEMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

loot_box_counter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.entitlements.entitlement_common.iterConsumers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.entitlements.entitlement_common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.entitlements.entitlement_common - **IMPORTS** -> typing (Runtime module namespace reference)