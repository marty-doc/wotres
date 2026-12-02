# grinch.arena_components.GrinchVisualStateGOStorage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.arena_components.GrinchVisualStateGOStorage
- **Objects:** 11
- **Updated:** 2026-12-02 11:00:07

## Objects

### grinch.arena_components.GrinchVisualStateGOStorage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/arena_components/GrinchVisualStateGOStorage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ClientArenaComponent", 
    "GrinchVisualStateGOStorage", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent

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

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "retrieveGO", 
    "storeGO"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.retrieveGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGameObjectId, componentName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.storeGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGameObjectId, componentName, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

## Relationships

- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.destroy (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.storeGO (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.GrinchVisualStateGOStorage.retrieveGO (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.destroy (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.update (Runtime class dictionary)
- grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent - **DECLARES_METHOD** -> grinch.arena_components.GrinchVisualStateGOStorage.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)