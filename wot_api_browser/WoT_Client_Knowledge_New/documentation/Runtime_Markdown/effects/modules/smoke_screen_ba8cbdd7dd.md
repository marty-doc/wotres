# smoke_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/smoke_screen
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:49

## Objects

### smoke_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/smoke_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "DebugGizmo", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "Math", 
    "ResMgr", 
    "SmokeScreen", 
    "_DEFAULT_SMOKE_COLOR", 
    "_DEFAULT_SMOKE_INTENSITY", 
    "_SHOW_DEBUG_SMOKE", 
    "_SmokeDebugVisualization", 
    "_logger", 
    "absolute_import", 
    "division", 
    "effectsFromSection", 
    "logging", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen.DebugGizmo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "attachTo", 
    "attachToMatrix", 
    "attachToPosition", 
    "setMatrix", 
    "visible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen.DebugGizmo.attachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.DebugGizmo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen.DebugGizmo.attachToMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.DebugGizmo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen.DebugGizmo.attachToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.DebugGizmo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen.DebugGizmo.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.DebugGizmo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen.DebugGizmo.visible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.DebugGizmo"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Resources and Configuration

### smoke_screen.SmokeScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SmokeScreen__loadSmokeScreen", 
    "_SmokeScreen__stopSmokeScreen", 
    "activeVignetteEquipmentID", 
    "enableSmokePostEffect", 
    "renderSettings", 
    "stop", 
    "vignetteEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen.SmokeScreen._SmokeScreen__loadSmokeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.SmokeScreen"
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen.SmokeScreen._SmokeScreen__stopSmokeScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.SmokeScreen"
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen.SmokeScreen.enableSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.SmokeScreen"
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen.SmokeScreen.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen.SmokeScreen"
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen._DEFAULT_SMOKE_INTENSITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.08

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### smoke_screen._SHOW_DEBUG_SMOKE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen._SmokeDebugVisualization

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SmokeDebugVisualization__mkMatrix", 
    "_SmokeDebugVisualization__onUpdate", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__mkMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radius, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen._SmokeDebugVisualization"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen._SmokeDebugVisualization"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen._SmokeDebugVisualization.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "smoke_screen._SmokeDebugVisualization"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### smoke_screen._logger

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

### smoke_screen.effectsFromSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- smoke_screen - **IMPORTS** -> logging (Runtime module namespace reference)
- smoke_screen - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- smoke_screen._SmokeDebugVisualization - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- smoke_screen._SmokeDebugVisualization - **DECLARES_METHOD** -> smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__onUpdate (Runtime class dictionary)
- smoke_screen._SmokeDebugVisualization - **DECLARES_METHOD** -> smoke_screen._SmokeDebugVisualization._SmokeDebugVisualization__mkMatrix (Runtime class dictionary)
- smoke_screen._SmokeDebugVisualization - **DECLARES_METHOD** -> smoke_screen._SmokeDebugVisualization.stop (Runtime class dictionary)
- smoke_screen - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- smoke_screen - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- smoke_screen.SmokeScreen - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- smoke_screen.SmokeScreen - **DECLARES_METHOD** -> smoke_screen.SmokeScreen.stop (Runtime class dictionary)
- smoke_screen.SmokeScreen - **DECLARES_METHOD** -> smoke_screen.SmokeScreen._SmokeScreen__loadSmokeScreen (Runtime class dictionary)
- smoke_screen.SmokeScreen - **DECLARES_METHOD** -> smoke_screen.SmokeScreen._SmokeScreen__stopSmokeScreen (Runtime class dictionary)
- smoke_screen.SmokeScreen - **DECLARES_METHOD** -> smoke_screen.SmokeScreen.enableSmokePostEffect (Runtime class dictionary)
- smoke_screen - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- smoke_screen - **IMPORTS** -> Math (Runtime module namespace reference)
- smoke_screen.DebugGizmo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- smoke_screen.DebugGizmo - **DECLARES_METHOD** -> smoke_screen.DebugGizmo.attachToMatrix (Runtime class dictionary)
- smoke_screen.DebugGizmo - **DECLARES_METHOD** -> smoke_screen.DebugGizmo.setMatrix (Runtime class dictionary)
- smoke_screen.DebugGizmo - **DECLARES_METHOD** -> smoke_screen.DebugGizmo.attachToPosition (Runtime class dictionary)
- smoke_screen.DebugGizmo - **DECLARES_METHOD** -> smoke_screen.DebugGizmo.visible (Runtime class dictionary)
- smoke_screen.DebugGizmo - **DECLARES_METHOD** -> smoke_screen.DebugGizmo.attachTo (Runtime class dictionary)