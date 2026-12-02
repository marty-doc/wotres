# VisualScriptOverrides

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VisualScriptOverrides
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:11

## Objects

### VisualScriptOverrides

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VisualScriptOverrides.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "VisualScriptOverrides", 
    "absolute_import", 
    "copy"
  ]
}

### VisualScriptOverrides.VisualScriptOverrides

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VisualScriptOverrides.VisualScriptOverrides.updateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planDefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptOverrides.VisualScriptOverrides"
}

### VisualScriptOverrides.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- VisualScriptOverrides.VisualScriptOverrides - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptOverrides.VisualScriptOverrides - **DECLARES_METHOD** -> VisualScriptOverrides.VisualScriptOverrides.updateParams (Runtime class dictionary)
- VisualScriptOverrides - **IMPORTS** -> BigWorld (Runtime module namespace reference)