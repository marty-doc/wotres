# arena_component_system.destructible_entity_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/arena_component_system.destructible_entity_component
- **Objects:** 25
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.destructible_entity_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/destructible_entity_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientArenaComponent", 
    "DestructibleEntitiesComponent", 
    "Event", 
    "absolute_import", 
    "division", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.ClientArenaComponent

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

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Equipment and Consumables

### arena_component_system.destructible_entity_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.destructible_entity_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Damage and Destruction

### arena_component_system.destructible_entity_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Battle Logic, BigWorld Engine, Equipment and Consumables

### arena_component_system.destructible_entity_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.destructible_entity_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Equipment and Consumables

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addDestructibleEntity", 
    "destroy", 
    "destructibleEntities", 
    "getDestroyedEntityIds", 
    "getDestructibleEntity", 
    "getDestructibleEntityAndDestructibleIDByEntityID", 
    "getNearestDestructibleEntityID", 
    "getNumDestroyedEntities", 
    "getNumDestructibleEntities", 
    "getTotalRemainingHealthPercentage", 
    "removeDestructibleEntity", 
    "updateDestructibleEntityActiveState", 
    "updateDestructibleEntityDestructionState", 
    "updateDestructibleEntityFeedback", 
    "updateDestructibleEntityHealth"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.addDestructibleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destructibleEntities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestroyedEntityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNearestDestructibleEntityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestroyedEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestructibleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.removeDestructibleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityFeedback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity, eventID, gunInstallationIndex, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destEntity, newHealth, attackerID, attackReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.destructible_entity_component.DestructibleEntitiesComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### arena_component_system.destructible_entity_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

### arena_component_system.destructible_entity_component.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

## Relationships

- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestroyedEntityIds (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityHealth (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getTotalRemainingHealthPercentage (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.addDestructibleEntity (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityActiveState (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestroyedEntities (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityFeedback (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNumDestructibleEntities (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getNearestDestructibleEntityID (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.updateDestructibleEntityDestructionState (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntity (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_PROPERTY** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destructibleEntities (Runtime property descriptor)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.getDestructibleEntityAndDestructibleIDByEntityID (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.destroy (Runtime class dictionary)
- arena_component_system.destructible_entity_component.DestructibleEntitiesComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.DestructibleEntitiesComponent.removeDestructibleEntity (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.destructible_entity_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.destructible_entity_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.destructible_entity_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.destructible_entity_component - **IMPORTS** -> Event (Runtime module namespace reference)