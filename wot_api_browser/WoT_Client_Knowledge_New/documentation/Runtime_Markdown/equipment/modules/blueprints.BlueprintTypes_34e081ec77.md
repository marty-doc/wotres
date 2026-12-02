# blueprints.BlueprintTypes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/blueprints.BlueprintTypes
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:51

## Objects

### blueprints.BlueprintTypes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/blueprints/BlueprintTypes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BlueprintTypes", 
    "absolute_import", 
    "singleton"
  ]
}

### blueprints.BlueprintTypes.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### blueprints.BlueprintTypes.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- blueprints.BlueprintTypes - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)