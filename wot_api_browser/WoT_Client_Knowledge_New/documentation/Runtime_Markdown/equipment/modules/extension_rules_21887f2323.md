# extension_rules

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/extension_rules
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:57

## Objects

### extension_rules

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/extension_rules.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EXTENSION_RULES_FILE", 
    "READ_METHOD", 
    "ResMgr", 
    "SoftException", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "isExtXML", 
    "prepareRuleParams", 
    "re"
  ]
}

### extension_rules.EXTENSION_RULES_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/extension_rules.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### extension_rules.READ_METHOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INCLUDE", 
    "INCLUDE_BY_PATH", 
    "MERGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### extension_rules.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### extension_rules.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### extension_rules.isExtXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### extension_rules.prepareRuleParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- extension_rules.READ_METHOD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- extension_rules - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- extension_rules - **IMPORTS** -> re (Runtime module namespace reference)
- extension_rules.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)