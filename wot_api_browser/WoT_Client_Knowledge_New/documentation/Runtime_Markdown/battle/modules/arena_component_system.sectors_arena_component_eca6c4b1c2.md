# arena_component_system.sectors_arena_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.sectors_arena_component
- **Objects:** 56
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_component_system.sectors_arena_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/sectors_arena_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ClientArenaComponent", 
    "EPIC_BATTLE_TEAM_ID", 
    "Event", 
    "LOG_WARNING", 
    "Math", 
    "PlayerGroup", 
    "SECTOR_STATE", 
    "SectorGroup", 
    "SectorsArenaComponent", 
    "absolute_import", 
    "defaultdict"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.ClientArenaComponent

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

### arena_component_system.sectors_arena_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.sectors_arena_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.sectors_arena_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sectors_arena_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.sectors_arena_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sectors_arena_component.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.sectors_arena_component.PlayerGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addSector", 
    "destroy", 
    "id", 
    "sectors"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.PlayerGroup.addSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.PlayerGroup.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sectors_arena_component.PlayerGroup.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.PlayerGroup.sectors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.PlayerGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SECTOR_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IDInPlayerGroup", 
    "_SectorGroup__getWayPointsForSector", 
    "addSector", 
    "calculateSectorBoundaries", 
    "center", 
    "destroy", 
    "endOfTransitionPeriod", 
    "getBound", 
    "getClosestWayPointPosition", 
    "getWaypointsForTeam", 
    "id", 
    "isInSector", 
    "numSubSectors", 
    "playerGroup", 
    "sectors", 
    "state", 
    "updateSector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.IDInPlayerGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup._SectorGroup__getWayPointsForSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.addSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.calculateSectorBoundaries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.center

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sectors_arena_component.SectorGroup.endOfTransitionPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.getBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.getClosestWayPointPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType, team, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.getWaypointsForTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.id

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.isInSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.numSubSectors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.playerGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.sectors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorGroup.updateSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_SectorsArenaComponent__activateWaypointsForPlayer", 
    "addSector", 
    "currentPlayerSectorId", 
    "destroy", 
    "getActiveWaypointSectorGroupForPlayer", 
    "getActiveWaypointSectorGroupForPlayerGroup", 
    "getAllSectorsForPlayerGroup", 
    "getClosestWayPointForSectorAndTeam", 
    "getNeighbouringSectorIdsByOwnSectorId", 
    "getSectorById", 
    "getSectorGroupById", 
    "getWayPointBorderMarkerRepetitionRules", 
    "playerGroups", 
    "playerSectorGroupChanged", 
    "removeSector", 
    "sectorGroups", 
    "sectors", 
    "setWayPointBorderMarkerRepetitionRules", 
    "updateSector", 
    "updateSectorTransitionTime"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.addSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.currentPlayerSectorId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerGroupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getAllSectorsForPlayerGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getClosestWayPointForSectorAndTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID, arenaType, teamID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ownSectorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorGroupById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_component_system.sectors_arena_component.SectorsArenaComponent.playerGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.playerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed, physicalSector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.removeSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.sectorGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.sectors

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID, rule)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSector

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSectorTransitionTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector, oldTime, newTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.SectorsArenaComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### arena_component_system.sectors_arena_component.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.sectors_arena_component.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.sectors_arena_component.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- arena_component_system.sectors_arena_component.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- arena_component_system.sectors_arena_component.defaultdict - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.defaultdict.copy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getClosestWayPointForSectorAndTeam (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.removeSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getAllSectorsForPlayerGroup (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.sectorGroups (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getNeighbouringSectorIdsByOwnSectorId (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSectorTransitionTime (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.playerGroups (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.addSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.sectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayer (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorById (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.playerSectorGroupChanged (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.updateSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.currentPlayerSectorId (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getActiveWaypointSectorGroupForPlayerGroup (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent._SectorsArenaComponent__activateWaypointsForPlayer (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.getSectorGroupById (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorsArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorsArenaComponent.setWayPointBorderMarkerRepetitionRules (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.sectors_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.sectors_arena_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.calculateSectorBoundaries (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.addSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.id (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.endOfTransitionPeriod (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.center (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.sectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.isInSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.getClosestWayPointPosition (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.getBound (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.IDInPlayerGroup (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.updateSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.state (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup.getWaypointsForTeam (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.numSubSectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.SectorGroup._SectorGroup__getWayPointsForSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.SectorGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.SectorGroup.playerGroup (Runtime property descriptor)
- arena_component_system.sectors_arena_component - **IMPORTS** -> Event (Runtime module namespace reference)
- arena_component_system.sectors_arena_component - **IMPORTS** -> Math (Runtime module namespace reference)
- arena_component_system.sectors_arena_component.PlayerGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.sectors_arena_component.PlayerGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.PlayerGroup.addSector (Runtime class dictionary)
- arena_component_system.sectors_arena_component.PlayerGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.PlayerGroup.sectors (Runtime property descriptor)
- arena_component_system.sectors_arena_component.PlayerGroup - **DECLARES_METHOD** -> arena_component_system.sectors_arena_component.PlayerGroup.destroy (Runtime class dictionary)
- arena_component_system.sectors_arena_component.PlayerGroup - **DECLARES_PROPERTY** -> arena_component_system.sectors_arena_component.PlayerGroup.id (Runtime property descriptor)