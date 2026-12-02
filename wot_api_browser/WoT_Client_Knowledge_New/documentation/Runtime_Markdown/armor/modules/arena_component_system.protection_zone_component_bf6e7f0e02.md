# arena_component_system.protection_zone_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/arena_component_system.protection_zone_component
- **Objects:** 17
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.protection_zone_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/protection_zone_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientArenaComponent", 
    "Event", 
    "ProtectionZoneComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ClientArenaComponent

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

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### arena_component_system.protection_zone_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.protection_zone_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Entities and Components

### arena_component_system.protection_zone_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Entities and Components, Equipment and Consumables

### arena_component_system.protection_zone_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.protection_zone_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### arena_component_system.protection_zone_component.ProtectionZoneComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addProtectionZone", 
    "getOwningTeamForZone", 
    "getProtectionZoneById", 
    "isPlayerInProtectedZone", 
    "isProtectionZoneActive", 
    "playerInProtectedZone", 
    "protectionZones", 
    "removeProtectionZone", 
    "setProtectionZoneActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.addProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.getOwningTeamForZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.getProtectionZoneById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.isPlayerInProtectedZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.isProtectionZoneActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.playerInProtectedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID, hasPlayerEntered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.protectionZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.removeProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.protection_zone_component.ProtectionZoneComponent.setProtectionZoneActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- arena_component_system.protection_zone_component.ProtectionZoneComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.getProtectionZoneById (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.addProtectionZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.isPlayerInProtectedZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.setProtectionZoneActive (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.removeProtectionZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.playerInProtectedZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_PROPERTY** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.protectionZones (Runtime property descriptor)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.getOwningTeamForZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ProtectionZoneComponent.isProtectionZoneActive (Runtime class dictionary)
- arena_component_system.protection_zone_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_component_system.protection_zone_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.protection_zone_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.protection_zone_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)