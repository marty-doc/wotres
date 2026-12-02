# VisualScriptCache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VisualScriptCache
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:11

## Objects

### VisualScriptCache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VisualScriptCache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "MultiPlanCache", 
    "VisualScriptCache", 
    "absolute_import"
  ]
}

### VisualScriptCache.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VisualScriptCache.MultiPlanCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "getPlan"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VisualScriptCache.MultiPlanCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptCache.MultiPlanCache"
}

**Additional Topics:** Damage and Destruction

### VisualScriptCache.MultiPlanCache.getPlan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentName, planNamesAndParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptCache.MultiPlanCache"
}

### VisualScriptCache.VisualScriptCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_destroy", 
    "getPlan", 
    "onDestroy", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### VisualScriptCache.VisualScriptCache._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

**Additional Topics:** Damage and Destruction

### VisualScriptCache.VisualScriptCache.getPlan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentName, planNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

### VisualScriptCache.VisualScriptCache.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

**Additional Topics:** Damage and Destruction

### VisualScriptCache.VisualScriptCache.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VisualScriptCache.VisualScriptCache"
}

## Relationships

- VisualScriptCache.MultiPlanCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VisualScriptCache.MultiPlanCache - **DECLARES_METHOD** -> VisualScriptCache.MultiPlanCache.getPlan (Runtime class dictionary)
- VisualScriptCache.MultiPlanCache - **DECLARES_METHOD** -> VisualScriptCache.MultiPlanCache.destroy (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VisualScriptCache.VisualScriptCache - **DECLARES_METHOD** -> VisualScriptCache.VisualScriptCache.getPlan (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache - **DECLARES_METHOD** -> VisualScriptCache.VisualScriptCache.onLeaveWorld (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache - **DECLARES_METHOD** -> VisualScriptCache.VisualScriptCache.onDestroy (Runtime class dictionary)
- VisualScriptCache.VisualScriptCache - **DECLARES_METHOD** -> VisualScriptCache.VisualScriptCache._destroy (Runtime class dictionary)
- VisualScriptCache.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VisualScriptCache - **IMPORTS** -> BigWorld (Runtime module namespace reference)