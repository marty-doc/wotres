# visual_script_client.contexts.vehicle_context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/visual_script_client.contexts.vehicle_context
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:36

## Objects

### visual_script_client.contexts.vehicle_context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/visual_script_client/contexts/vehicle_context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ASPECT", 
    "SLOT_TYPE", 
    "VScriptContext", 
    "VehicleContextClient", 
    "absolute_import", 
    "vse_get_property", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.ASPECT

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.SLOT_TYPE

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VScriptContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VScriptContext._is_sub_class_of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cls_name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VScriptContext._vse_aspect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VScriptContext.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VScriptContext.triggerEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.contexts.vehicle_context.VScriptContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VehicleContextClient

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "getSelf"
  ], 
  "bases": [
    "visual_script.context.VScriptContext"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VehicleContextClient.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.contexts.vehicle_context.VehicleContextClient"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.VehicleContextClient.getSelf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args_, **kwargs_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script_client.contexts.vehicle_context.VehicleContextClient"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### visual_script_client.contexts.vehicle_context.vse_get_property

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

## Relationships

- visual_script_client.contexts.vehicle_context.VScriptContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.VScriptContext - **DECLARES_METHOD** -> visual_script_client.contexts.vehicle_context.VScriptContext.triggerEvent (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VScriptContext - **DECLARES_PROPERTY** -> visual_script_client.contexts.vehicle_context.VScriptContext._vse_aspect (Runtime property descriptor)
- visual_script_client.contexts.vehicle_context.VScriptContext - **DECLARES_METHOD** -> visual_script_client.contexts.vehicle_context.VScriptContext.destroy (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VScriptContext - **DECLARES_METHOD** -> visual_script_client.contexts.vehicle_context.VScriptContext._is_sub_class_of (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context - **IMPORTS** -> weakref (Runtime module namespace reference)
- visual_script_client.contexts.vehicle_context.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.VehicleContextClient - **INHERITS** -> visual_script.context.VScriptContext (Runtime class __bases__)
- visual_script_client.contexts.vehicle_context.VehicleContextClient - **DECLARES_METHOD** -> visual_script_client.contexts.vehicle_context.VehicleContextClient.destroy (Runtime class dictionary)
- visual_script_client.contexts.vehicle_context.VehicleContextClient - **DECLARES_METHOD** -> visual_script_client.contexts.vehicle_context.VehicleContextClient.getSelf (Runtime class dictionary)