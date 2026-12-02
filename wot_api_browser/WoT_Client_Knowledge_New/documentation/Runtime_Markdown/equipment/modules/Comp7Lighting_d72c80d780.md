# Comp7Lighting

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Comp7Lighting
- **Objects:** 12
- **Updated:** 2026-12-02 10:56:47

## Objects

### Comp7Lighting

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/Comp7Lighting.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "Comp7Lighting", 
    "Comp7LightingTriggers", 
    "Enum", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "math_utils"
  ]
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7Lighting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "setTrigger"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7Lighting.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Comp7Lighting"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7Lighting.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Comp7Lighting"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7Lighting.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Comp7Lighting"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7Lighting.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Comp7Lighting"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7LightingTriggers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "FLYBY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Comp7LightingTriggers._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Comp7LightingTriggers"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Enum"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "Comp7Lighting.Enum"
}

**Additional Topics:** Graphics and Rendering

### Comp7Lighting._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics, Graphics and Rendering

## Relationships

- Comp7Lighting.Comp7Lighting - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Comp7Lighting.Comp7Lighting - **DECLARES_METHOD** -> Comp7Lighting.Comp7Lighting.onLeaveWorld (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting - **DECLARES_METHOD** -> Comp7Lighting.Comp7Lighting.prerequisites (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting - **DECLARES_METHOD** -> Comp7Lighting.Comp7Lighting.onEnterWorld (Runtime class dictionary)
- Comp7Lighting.Comp7Lighting - **DECLARES_METHOD** -> Comp7Lighting.Comp7Lighting.setTrigger (Runtime class dictionary)
- Comp7Lighting - **IMPORTS** -> logging (Runtime module namespace reference)
- Comp7Lighting - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- Comp7Lighting.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Comp7Lighting.Enum - **DECLARES_METHOD** -> Comp7Lighting.Enum._member_type_ (Runtime class dictionary)
- Comp7Lighting.Enum - **DECLARES_METHOD** -> Comp7Lighting.Enum._convert (Runtime class dictionary)
- Comp7Lighting - **IMPORTS** -> math_utils (Runtime module namespace reference)
- Comp7Lighting - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- Comp7Lighting.Comp7LightingTriggers - **INHERITS** -> enum.Enum (Runtime class __bases__)
- Comp7Lighting.Comp7LightingTriggers - **DECLARES_METHOD** -> Comp7Lighting.Comp7LightingTriggers._member_type_ (Runtime class dictionary)
- Comp7Lighting - **IMPORTS** -> BigWorld (Runtime module namespace reference)