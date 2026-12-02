# arena_component_system.sector_base_arena_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.sector_base_arena_component
- **Objects:** 30
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_component_system.sector_base_arena_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/sector_base_arena_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientArenaComponent", 
    "Event", 
    "ID_TO_BASENAME", 
    "LOG_ERROR", 
    "SectorBaseArenaComponent", 
    "_MISSION_SECTOR_ID_MAPPING", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.ClientArenaComponent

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

### arena_component_system.sector_base_arena_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.sector_base_arena_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.sector_base_arena_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sector_base_arena_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.sector_base_arena_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sector_base_arena_component.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState", 
    "addSectorBase", 
    "destroy", 
    "getBaseBySectorId", 
    "getCapturedBaseIDs", 
    "getCapturedSectorBaseIdsByLane", 
    "getDistanceToSectorBase", 
    "getNonCapturedSectorBaseIdsByLane", 
    "getNumCapturedBasesByLane", 
    "getNumNonCapturedActiveBasesByLane", 
    "getNumNonCapturedBasesByLane", 
    "getSectorBaseById", 
    "getSectorBasePlayerAction", 
    "getSectorForSectorBase", 
    "removeSectorBase", 
    "sectorBaseActiveStateChanged", 
    "sectorBaseCaptured", 
    "sectorBasePlayerAction", 
    "sectorBasePointsUpdated", 
    "sectorBases", 
    "stepSectorBasePlayerAction"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane, isCaptured)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.addSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getBaseBySectorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedBaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getDistanceToSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId, playerPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumCapturedBasesByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedBasesByLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lane)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBaseById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBasePlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorForSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.removeSectorBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePlayerAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBaseId, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBases

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.stepSectorBasePlayerAction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePointsUpdated (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedBaseIDs (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.stepSectorBasePlayerAction (Runtime property descriptor)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorForSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBases (Runtime property descriptor)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBaseById (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.addSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getBaseBySectorId (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.removeSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseActiveStateChanged (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseCaptured (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getDistanceToSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.sector_base_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sector_base_arena_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.sector_base_arena_component - **IMPORTS** -> Event (Runtime module namespace reference)