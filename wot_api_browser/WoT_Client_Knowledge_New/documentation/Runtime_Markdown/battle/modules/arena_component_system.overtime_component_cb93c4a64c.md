# arena_component_system.overtime_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.overtime_component
- **Objects:** 27
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.overtime_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/overtime_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_SYNC_OBJECTS", 
    "BigWorld", 
    "CallbackDelayer", 
    "ClientArenaComponent", 
    "Event", 
    "OvertimeComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.ARENA_SYNC_OBJECTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.overtime_component.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.overtime_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.overtime_component.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.overtime_component.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.overtime_component.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.overtime_component.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.overtime_component.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.overtime_component.ClientArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.overtime_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.overtime_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.overtime_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.overtime_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.overtime_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.overtime_component.OvertimeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_OvertimeComponent__endOvertime", 
    "_OvertimeComponent__onDataChanged", 
    "_OvertimeComponent__onDurationUpdated", 
    "_OvertimeComponent__onEndTimeUpdated", 
    "_OvertimeComponent__startOvertime", 
    "activate", 
    "deactivate", 
    "destroy", 
    "duration", 
    "endTime", 
    "isActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__endOvertime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDurationUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onEndTimeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__startOvertime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.overtime_component.OvertimeComponent.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.overtime_component.OvertimeComponent.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- arena_component_system.overtime_component.OvertimeComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.overtime_component.OvertimeComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent.activate (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent.deactivate (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_PROPERTY** -> arena_component_system.overtime_component.OvertimeComponent.endTime (Runtime property descriptor)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_PROPERTY** -> arena_component_system.overtime_component.OvertimeComponent.isActive (Runtime property descriptor)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__endOvertime (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_PROPERTY** -> arena_component_system.overtime_component.OvertimeComponent.duration (Runtime property descriptor)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent.destroy (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDurationUpdated (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onEndTimeUpdated (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__startOvertime (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDataChanged (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- arena_component_system.overtime_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.overtime_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.overtime_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.overtime_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.overtime_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.overtime_component.CallbackDelayer.destroy (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.overtime_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.overtime_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.overtime_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.overtime_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_component_system.overtime_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)