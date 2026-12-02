# arena_component_system.epic_sector_warning_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_component_system.epic_sector_warning_component
- **Objects:** 123
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.epic_sector_warning_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/epic_sector_warning_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AAD", 
    "ADJACENT_MAPPED_STATES_TO_EDGE_STATE", 
    "BigWorld", 
    "BorderVisual", 
    "CallbackDelayer", 
    "ClientArenaComponent", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicSectorWarningComponent", 
    "Event", 
    "LOG_WARNING", 
    "MAPPED_SECTOR_STATE", 
    "MAX_NUM_NODES", 
    "SECTOR_EDGE_STATE", 
    "SECTOR_STATE", 
    "SECTOR_STATE_TO_MAPPED_STATE", 
    "SectorBorderVisualisation", 
    "Vector2", 
    "Vector3", 
    "WARNING_TYPE", 
    "_ProtectionZoneSetting", 
    "_SectorGroupEdge", 
    "_SectorGroupNode", 
    "_SectorWarning", 
    "absolute_import", 
    "copysign", 
    "decomposeEdgeId", 
    "defaultdict", 
    "g_playerEvents", 
    "getArena", 
    "getPlayerTeam", 
    "lmap", 
    "makeEdgeId", 
    "math", 
    "partial", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.AAD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.AAD.toVector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.AAD"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.BorderVisual

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BorderVisual__DEFAULT_DASH_COLOR", 
    "_BorderVisual__DEFAULT_DASH_SIZE", 
    "_BorderVisual__getDashesParams", 
    "create", 
    "destroy", 
    "showState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.BorderVisual._BorderVisual__getDashesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.BorderVisual.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.BorderVisual.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.BorderVisual.showState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.BorderVisual"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.CallbackDelayer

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

### arena_component_system.epic_sector_warning_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.epic_sector_warning_component.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.epic_sector_warning_component.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.epic_sector_warning_component.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.epic_sector_warning_component.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.epic_sector_warning_component.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_component_system.epic_sector_warning_component.ClientArenaComponent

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

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_component_system.epic_sector_warning_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EPIC_BATTLE_TEAM_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_EpicSectorWarningComponent__calcEdgeLine", 
    "_EpicSectorWarningComponent__getNodeGeometry", 
    "_EpicSectorWarningComponent__onAvatarReady", 
    "_EpicSectorWarningComponent__onPlayerInProtectionZone", 
    "_EpicSectorWarningComponent__onPlayerSectorGroupChanged", 
    "_EpicSectorWarningComponent__onProtectionZoneActive", 
    "_EpicSectorWarningComponent__onProtectionZoneAdded", 
    "_EpicSectorWarningComponent__onSectorAdded", 
    "_EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged", 
    "_EpicSectorWarningComponent__onSectorGroupUpdated", 
    "_EpicSectorWarningComponent__showEdgeState", 
    "_EpicSectorWarningComponent__showWarning", 
    "_EpicSectorWarningComponent__startCountdownTimer", 
    "_EpicSectorWarningComponent__tick", 
    "_EpicSectorWarningComponent__updateProtectionZone", 
    "activate", 
    "deactivate", 
    "destroy", 
    "edges", 
    "getEdgeByID", 
    "getEdgeIdsByNodeId", 
    "protectionZones", 
    "warnings"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeIdA, nodeIdB)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, isInZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newNodeID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, position, bound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector, sectorGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupId, oldTime, newTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, state, center, bounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromNodeId, toNodeId, warningType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, isInZone, isZoneActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.edges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeIdsByNodeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.protectionZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.warnings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.MAPPED_SECTOR_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BAD", 
    "GOOD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.MAX_NUM_NODES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.SECTOR_EDGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DANGER", 
    "NONE", 
    "SAFE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.SECTOR_STATE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TEAM_BORDER_DIRS", 
    "destroy", 
    "showProtectionZone", 
    "showSectorBorder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.SectorBorderVisualisation"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, edgeState, owningTeam, protectionZones)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.SectorBorderVisualisation"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showSectorBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeId, edgeState, edges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.SectorBorderVisualisation"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### arena_component_system.epic_sector_warning_component.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### arena_component_system.epic_sector_warning_component.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### arena_component_system.epic_sector_warning_component.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### arena_component_system.epic_sector_warning_component.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "arena_component_system.epic_sector_warning_component.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.WARNING_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BOMBING", 
    "NONE", 
    "PROTECTED", 
    "SAFE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component._ProtectionZoneSetting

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

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component._SectorGroupEdge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getEdgePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component._SectorGroupEdge.getEdgePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component._SectorGroupEdge"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component._SectorGroupNode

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component._SectorWarning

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.copysign

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

copysign(x, y)

Return x with the sign of y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.decomposeEdgeId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (edgeId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.defaultdict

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

### arena_component_system.epic_sector_warning_component.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.epic_sector_warning_component.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_component_system.epic_sector_warning_component.getArena

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.getPlayerTeam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.epic_sector_warning_component.makeEdgeId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_component_system.epic_sector_warning_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Logging and Diagnostics

## Relationships

- arena_component_system.epic_sector_warning_component.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.defaultdict - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.defaultdict.copy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.AAD.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.AAD - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.AAD.toVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.set (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.flatDistTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.distTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.pitch (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.distSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.cross2D (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.scale (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.angle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.setVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.yaw (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.getVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.isZero (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.lengthSquared (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.tuple (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.normalise (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.setPitchYaw (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.isReference (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.z (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.list (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.signedAngle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.flatDistSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.length (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.y (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector3.x (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector3 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector3.dot (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.CallbackDelayer.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.CallbackDelayer - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._SectorWarning - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.activate (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeByID (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.warnings (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__tick (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.getEdgeIdsByNodeId (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.deactivate (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.protectionZones (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.edges (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.BorderVisual - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.BorderVisual.showState (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.BorderVisual.create (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.BorderVisual._BorderVisual__getDashesParams (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.BorderVisual - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.BorderVisual.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.SECTOR_EDGE_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showProtectionZone (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.SectorBorderVisualisation - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.SectorBorderVisualisation.showSectorBorder (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.WARNING_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.MAPPED_SECTOR_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._ProtectionZoneSetting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component - **IMPORTS** -> weakref (Runtime module namespace reference)
- arena_component_system.epic_sector_warning_component._SectorGroupEdge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component._SectorGroupEdge - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component._SectorGroupEdge.getEdgePoints (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component - **IMPORTS** -> math (Runtime module namespace reference)
- arena_component_system.epic_sector_warning_component - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- arena_component_system.epic_sector_warning_component._SectorGroupNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.set (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.flatDistTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector2.y (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.tuple (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector2.length (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.normalise (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector2.lengthSquared (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.distSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.distTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector2.x (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.angle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_PROPERTY** -> arena_component_system.epic_sector_warning_component.Vector2.isReference (Runtime property descriptor)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.cross2D (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.getVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.scale (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.setVector (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.list (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.setPitchYaw (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.signedAngle (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.flatDistSqrTo (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component.Vector2 - **DECLARES_METHOD** -> arena_component_system.epic_sector_warning_component.Vector2.dot (Runtime class dictionary)
- arena_component_system.epic_sector_warning_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- arena_component_system.epic_sector_warning_component - **IMPORTS** -> Event (Runtime module namespace reference)