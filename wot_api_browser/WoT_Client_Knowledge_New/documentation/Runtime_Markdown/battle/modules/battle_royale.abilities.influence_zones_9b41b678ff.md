# battle_royale.abilities.influence_zones

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.influence_zones
- **Objects:** 67
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.influence_zones

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/influence_zones.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AreaAbilityVisualizer", 
    "CGF", 
    "CombatMarker", 
    "CombatSelectedArea", 
    "ComponentProperty", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "InfluenceZone", 
    "InfluenceZoneEquipmentComponent", 
    "InfluenceZoneMultiVisualizer", 
    "InfluenceZoneTerrainArea", 
    "InfluenceZoneVisualizationSystem", 
    "List", 
    "Math", 
    "ZonePrefabLoader", 
    "absolute_import", 
    "dependency", 
    "math", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.AreaAbilityVisualizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "areaTransform", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.CombatMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "areaRadius", 
    "disappearanceRadius", 
    "distanceFieldColor", 
    "domain", 
    "editorTitle", 
    "group", 
    "offset", 
    "reverseDisappearing", 
    "shape"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD, Maps and Environment

### battle_royale.abilities.influence_zones.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Social Features and Communication

### battle_royale.abilities.influence_zones.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Maps and Environment, Social Features and Communication

### battle_royale.abilities.influence_zones.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Security and Validation, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Replays and Battle Recording

### battle_royale.abilities.influence_zones.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment, Missions and Objectives

### battle_royale.abilities.influence_zones.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.InfluenceZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "radius", 
    "setupEquipment", 
    "userVisible", 
    "zoneRadius", 
    "zonesCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent.setupEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Maps and Environment

### battle_royale.abilities.influence_zones.InfluenceZoneMultiVisualizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "influencePrefab", 
    "rotateFromCenter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.InfluenceZoneTerrainArea

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "domain", 
    "dropOffset", 
    "editorTitle", 
    "fullZoneVisual", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment, Equipment and Consumables

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "CUT_OFF_DISTANCE", 
    "InfluenceZoneActivated", 
    "Reactions", 
    "TerrainAreaActivated", 
    "TerrainAreaDeactivated", 
    "ZonePrefabLoaderActivated", 
    "ZonePrefabLoaderDeactivated", 
    "onInfluenceZoneSpawn", 
    "terrainAreaDestroy", 
    "terrainAreaInit", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.onInfluenceZoneSpawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, influenceZone, go, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, terrainArea)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem"
}

**Additional Topics:** Maps and Environment, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transform, influenceZoneEquipment, terrainArea)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem"
}

**Additional Topics:** Maps and Environment, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration

### battle_royale.abilities.influence_zones.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.List"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALLY_MARKER_POSTFIX", 
    "ENEMY_MARKER_POSTFIX", 
    "_ZonePrefabLoader__getPrefabPath", 
    "_ZonePrefabLoader__guiSessionProvider", 
    "_ZonePrefabLoader__loadGameObject", 
    "_ZonePrefabLoader__multipositionSpawn", 
    "_ZonePrefabLoader__onUpdateObservedVehicleData", 
    "_ZonePrefabLoader__removeGameObject", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__getPrefabPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment, zoneTeamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, File System and Packages, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__loadGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefabPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__multipositionSpawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootUUID, spaceID, multivisualizer, influenceZone, equipment, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__onUpdateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment, Vehicles

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__removeGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.ZonePrefabLoader.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Maps and Environment

### battle_royale.abilities.influence_zones.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- battle_royale.abilities.influence_zones - **IMPORTS** -> CombatSelectedArea (Runtime module namespace reference)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__loadGameObject (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader.activate (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__removeGameObject (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__getPrefabPath (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__multipositionSpawn (Runtime class dictionary)
- battle_royale.abilities.influence_zones.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.influence_zones.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.influence_zones.List - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.List._gorg (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneMultiVisualizer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.CombatMarker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.AreaAbilityVisualizer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZone - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent.setupEquipment (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.onInfluenceZoneSpawn (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaInit (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaDestroy (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.update (Runtime class dictionary)
- battle_royale.abilities.influence_zones - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.influence_zones.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.influence_zones - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battle_royale.abilities.influence_zones - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.influence_zones - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.influence_zones - **IMPORTS** -> Math (Runtime module namespace reference)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneTerrainArea - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones - **IMPORTS** -> math (Runtime module namespace reference)