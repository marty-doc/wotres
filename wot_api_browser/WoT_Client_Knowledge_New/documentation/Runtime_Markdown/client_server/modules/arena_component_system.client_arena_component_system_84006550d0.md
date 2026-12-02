# arena_component_system.client_arena_component_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/arena_component_system.client_arena_component_system
- **Objects:** 38
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.client_arena_component_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/client_arena_component_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_SYNC_OBJECT_NAMES", 
    "ARENA_UPDATE", 
    "ArenaSyncObject", 
    "ClientArenaComponent", 
    "ClientArenaComponentSystem", 
    "Component", 
    "ComponentController", 
    "Event", 
    "LOG_ERROR", 
    "absolute_import", 
    "pickle", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ARENA_UPDATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AVATAR_READY", 
    "BASE_CAPTURED", 
    "BASE_POINTS", 
    "COMBAT_EQUIPMENT_USED", 
    "FLAG_STATE_CHANGED", 
    "FLAG_TEAMS", 
    "FOG_OF_WAR", 
    "INTERACTIVE_STATS", 
    "OWN_VEHICLE_INSIDE_RP", 
    "OWN_VEHICLE_LOCKED_FOR_RP", 
    "PERIOD", 
    "RADAR_INFO_RECEIVED", 
    "RESOURCE_POINT_STATE_CHANGED", 
    "SETTINGS", 
    "STATISTICS", 
    "SYNC_OBJECTS", 
    "SYNC_OBJECTS_DIFF", 
    "TEAM_KILLER", 
    "VEHICLE_ADDED", 
    "VEHICLE_DESCR", 
    "VEHICLE_KILLED", 
    "VEHICLE_LIST", 
    "VEHICLE_RECOVERED", 
    "VEHICLE_STATISTICS", 
    "VEHICLE_UPDATED", 
    "VIEW_POINTS"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ArenaSyncObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT_TYPE_DELIMITER", 
    "_ArenaSyncObject__processChangeList", 
    "_ArenaSyncObject__processDiffPath", 
    "addCallback", 
    "getData", 
    "removeCallback", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processChangeList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject"
}

**Additional Topics:** Platform and System Integration, Battle Logic, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processDiffPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diffpath, changeList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject"
}

**Additional Topics:** Platform and System Integration, Battle Logic, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_system.ArenaSyncObject.addCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncEntryID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject"
}

### arena_component_system.client_arena_component_system.ArenaSyncObject.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ArenaSyncObject.removeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncEntryID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject"
}

### arena_component_system.client_arena_component_system.ArenaSyncObject.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject"
}

### arena_component_system.client_arena_component_system.ClientArenaComponent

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent"
}

### arena_component_system.client_arena_component_system.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_system.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent"
}

### arena_component_system.client_arena_component_system.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClientArenaComponentSystem__onFullSyncObjectReceived", 
    "_ClientArenaComponentSystem__onSyncObjectUpdateReceived", 
    "addSyncDataObjectCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataObjectCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.addSyncDataObjectCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.removeSyncDataObjectCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.Component

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.Component.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.Component"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.Component.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.Component"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.Component.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.Component"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_system.ComponentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Damage and Destruction, Equipment and Consumables

### arena_component_system.client_arena_component_system.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_system.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- arena_component_system.client_arena_component_system.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.reset (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.activate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.addComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.deactivate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.registerComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.removeComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ComponentController.touchDescriptor (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processDiffPath (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ArenaSyncObject.removeCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ArenaSyncObject.synchronize (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processChangeList (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ArenaSyncObject.getData (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ArenaSyncObject.addCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.Component - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_system.Component - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.Component.activate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.Component - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.Component.deactivate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.Component - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.Component.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system - **IMPORTS** -> weakref (Runtime module namespace reference)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem.removeSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem.update (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem.addSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_system.ClientArenaComponentSystem.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- arena_component_system.client_arena_component_system - **IMPORTS** -> Event (Runtime module namespace reference)