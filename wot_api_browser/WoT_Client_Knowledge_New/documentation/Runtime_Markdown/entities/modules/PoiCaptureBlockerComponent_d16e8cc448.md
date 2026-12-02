# PoiCaptureBlockerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PoiCaptureBlockerComponent
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:01

## Objects

### PoiCaptureBlockerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PoiCaptureBlockerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "PoiBaseComponent", 
    "PoiBlockReasons", 
    "PoiCaptureBlockerComponent", 
    "PoiCaptureBlockerStateComponent", 
    "_logger", 
    "absolute_import", 
    "fixed_dict", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiBaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_POI_GO_NAME", 
    "_PoiBaseComponent__getPoiGameObject", 
    "_PoiBaseComponent__sessionProvider", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiBaseComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiBaseComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiBlockReasons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DAMAGE", 
    "EQUIPMENT", 
    "OVERTURNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiBlockReasons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiBlockReasons"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PoiCaptureBlockerComponent__getBlockReasons", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_blockReasons"
  ], 
  "bases": [
    "PoiBaseComponent.PoiBaseComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._PoiCaptureBlockerComponent__getBlockReasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.set_blockReasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiCaptureBlockerComponent.PoiCaptureBlockerComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent.PoiCaptureBlockerStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "blockReasons", 
    "id", 
    "poiState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### PoiCaptureBlockerComponent._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- PoiCaptureBlockerComponent - **IMPORTS** -> logging (Runtime module namespace reference)
- PoiCaptureBlockerComponent - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent - **INHERITS** -> PoiBaseComponent.PoiBaseComponent (Runtime class __bases__)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.onDestroy (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._onAvatarReady (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiCaptureBlockerComponent._PoiCaptureBlockerComponent__getBlockReasons (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerComponent - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiCaptureBlockerComponent.set_blockReasons (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiBaseComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiCaptureBlockerComponent.PoiBaseComponent - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiBaseComponent - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiBaseComponent.onDestroy (Runtime class dictionary)
- PoiCaptureBlockerComponent - **IMPORTS** -> helpers.fixed_dict (Runtime module namespace reference)
- PoiCaptureBlockerComponent.PoiBlockReasons - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- PoiCaptureBlockerComponent.PoiBlockReasons - **DECLARES_METHOD** -> PoiCaptureBlockerComponent.PoiBlockReasons._member_type_ (Runtime class dictionary)
- PoiCaptureBlockerComponent.PoiCaptureBlockerStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PoiCaptureBlockerComponent - **IMPORTS** -> CGF (Runtime module namespace reference)