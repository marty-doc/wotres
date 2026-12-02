# visual_script.contexts.cgf_context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.contexts.cgf_context
- **Objects:** 24
- **Updated:** 2026-12-02 11:23:32

## Objects

### visual_script.contexts.cgf_context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/contexts/cgf_context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "CGFGameObjectContext", 
    "GameObjectWrapper", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "SLOT_TYPE", 
    "VScriptContext", 
    "absolute_import", 
    "createContext", 
    "dependencyImporter", 
    "getCurrentAspect", 
    "getPlanTags", 
    "vse_event_out", 
    "vse_get_property", 
    "weakref"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.ASPECT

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

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getArena", 
    "getSelf", 
    "onGameObjectClick", 
    "onGameObjectHoverIn", 
    "onGameObjectHoverOut", 
    "onTriggerEvent"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext.getArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext"
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.CGFGameObjectContext.onTriggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.CGFGameObjectContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.contexts.cgf_context.GameObjectWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Localization and Text

### visual_script.contexts.cgf_context.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Localization and Text

### visual_script.contexts.cgf_context.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.VScriptContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_is_sub_class_of", 
    "_vse_aspect", 
    "destroy", 
    "triggerEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.VScriptContext._is_sub_class_of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cls_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.VScriptContext._vse_aspect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext"
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.VScriptContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext"
}

**Additional Topics:** Damage and Destruction, Localization and Text

### visual_script.contexts.cgf_context.VScriptContext.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.contexts.cgf_context.VScriptContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.contexts.cgf_context.createContext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (go)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.getCurrentAspect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.getPlanTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### visual_script.contexts.cgf_context.vse_event_out

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Localization and Text

### visual_script.contexts.cgf_context.vse_get_property

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- visual_script.contexts.cgf_context.VScriptContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.VScriptContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script.contexts.cgf_context.VScriptContext - **DECLARES_PROPERTY** -> visual_script.contexts.cgf_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script.contexts.cgf_context.VScriptContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script.contexts.cgf_context.VScriptContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script.contexts.cgf_context - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script.contexts.cgf_context.GameObjectWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectClick (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.CGFGameObjectContext.onTriggerEvent (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.CGFGameObjectContext.getArena (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.CGFGameObjectContext.getSelf (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverOut (Runtime class dictionary)
- visual_script.contexts.cgf_context.CGFGameObjectContext - **DECLARES_METHOD** -> visual_script.contexts.cgf_context.CGFGameObjectContext.onGameObjectHoverIn (Runtime class dictionary)
- visual_script.contexts.cgf_context - **IMPORTS** -> BigWorld (Runtime module namespace reference)