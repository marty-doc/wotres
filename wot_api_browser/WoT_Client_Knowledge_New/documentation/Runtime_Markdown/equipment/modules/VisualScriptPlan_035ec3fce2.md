# VisualScriptPlan

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VisualScriptPlan
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:11

## Objects

### VisualScriptPlan

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VisualScriptPlan.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "VisualScriptPlan", 
    "absolute_import"
  ]
}

### VisualScriptPlan.VisualScriptPlan

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onDestroy"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VisualScriptPlan.VisualScriptPlan.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptPlan.VisualScriptPlan"
}

**Additional Topics:** Damage and Destruction

## Relationships

- VisualScriptPlan.VisualScriptPlan - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptPlan.VisualScriptPlan - **DECLARES_METHOD** -> VisualScriptPlan.VisualScriptPlan.onDestroy (Runtime class dictionary)
- VisualScriptPlan - **IMPORTS** -> BigWorld (Runtime module namespace reference)