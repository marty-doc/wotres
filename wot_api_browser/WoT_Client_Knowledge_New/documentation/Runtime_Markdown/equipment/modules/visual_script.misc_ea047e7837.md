# visual_script.misc

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.misc
- **Objects:** 17
- **Updated:** 2026-12-02 11:23:33

## Objects

### visual_script.misc

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/misc.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ASPECT", 
    "BLOCK_MODE", 
    "DeferredQueue", 
    "EDITOR_CUSTOM_ICON", 
    "EDITOR_TYPE", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "VisualScriptTag", 
    "_readVisualScriptAspect", 
    "absolute_import", 
    "errorVScript", 
    "makePlanPath", 
    "readVisualScriptPlan", 
    "readVisualScriptPlanParams", 
    "readVisualScriptPlans", 
    "readVisualScriptSection", 
    "typing", 
    "warningVScript"
  ]
}

### visual_script.misc.ASPECT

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

### visual_script.misc.BLOCK_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CAN_BE_CONST_EXPR", 
    "DEPRECATED", 
    "DEV", 
    "HIDE_FROM_LIB", 
    "NONE", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### visual_script.misc.DeferredQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "SINGLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### visual_script.misc.EDITOR_CUSTOM_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "EVENT_DELAYED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.misc.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.misc.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.misc.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### visual_script.misc.VisualScriptTag

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

visualScript

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### visual_script.misc._readVisualScriptAspect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, aspect, commonParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.misc.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.misc.makePlanPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (planName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### visual_script.misc.readVisualScriptPlan

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.misc.readVisualScriptPlanParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.misc.readVisualScriptPlans

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.misc.readVisualScriptSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### visual_script.misc.warningVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- visual_script.misc.EDITOR_CUSTOM_ICON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.misc.BLOCK_MODE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.misc.DeferredQueue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.misc.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.misc - **IMPORTS** -> typing (Runtime module namespace reference)
- visual_script.misc.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)