# battle_royale.abilities.shot_passion

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.abilities.shot_passion
- **Objects:** 79
- **Updated:** 2026-12-02 10:57:32

## Objects

### battle_royale.abilities.shot_passion

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/abilities/shot_passion.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Any", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "EventsSubscriber", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "Math", 
    "ShotPassionComponent", 
    "ShotPassionNodeComponent", 
    "ShotPassionSystem", 
    "TankNodeNames", 
    "TankPartNames", 
    "UpgradeInProgressComponent", 
    "VehicleShotPassionComponent", 
    "_GUN_LENGTH_RANGES", 
    "_NODE_NAME_IDX", 
    "absolute_import", 
    "dependency", 
    "getEffectSuffixForGunLength", 
    "loadAppearancePrefab", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.BattleRoyaleEquipments

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.ComponentProperty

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### battle_royale.abilities.shot_passion.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber"
}

**Additional Topics:** Events and Handlers

### battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Localization and Text

### battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### battle_royale.abilities.shot_passion.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battle_royale.abilities.shot_passion.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battle_royale.abilities.shot_passion.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battle_royale.abilities.shot_passion.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battle_royale.abilities.shot_passion.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_royale.abilities.shot_passion.List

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

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.List"
}

**Additional Topics:** Equipment and Consumables

### battle_royale.abilities.shot_passion.ShotPassionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode", 
    "turretNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.ShotPassionNodeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectTemplate", 
    "group", 
    "maxAnimationStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### battle_royale.abilities.shot_passion.ShotPassionSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Reactions", 
    "ShotPassionAccess", 
    "ShotPassionNodeAccess", 
    "UpgradeDeactivated", 
    "VehicleShotPassionActivated", 
    "_ShotPassionSystem__guiSessionProvider", 
    "_ShotPassionSystem__launch", 
    "_ShotPassionSystem__onEquipmentComponentUpdated", 
    "_ShotPassionSystem__setupPostLoadVFX", 
    "_ShotPassionSystem__setupVFX", 
    "endShotPassion", 
    "getEffectGO", 
    "inBattleUpgradeCompleted", 
    "onMappingUnloaded", 
    "update", 
    "visualizeShotPassion"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__launch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleShotPassionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupPostLoadVFX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeGO, stage, appearance, nodeType, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupVFX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeGO, queue, stage, appearance, nodeType, nodeAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem.endShotPassion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem.getEffectGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem.inBattleUpgradeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPassionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.ShotPassionSystem.visualizeShotPassion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPassionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battle_royale.abilities.shot_passion.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### battle_royale.abilities.shot_passion.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### battle_royale.abilities.shot_passion.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_royale.abilities.shot_passion.UpgradeInProgressComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EQUIPMENT_NAME", 
    "_VehicleShotPassionComponent__MARKER_ID", 
    "_VehicleShotPassionComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_updateTimer", 
    "getInfo", 
    "set_stage"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent._getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent._updateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent.set_stage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battle_royale.abilities.shot_passion.getEffectSuffixForGunLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rangeMap, appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_royale.abilities.shot_passion.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_royale.abilities.shot_passion.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.abilities.shot_passion.ShotPassionComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.shot_passion.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.shot_passion.List - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.List._gorg (Runtime class dictionary)
- battle_royale.abilities.shot_passion - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.shot_passion.UpgradeInProgressComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion - **IMPORTS** -> CGF (Runtime module namespace reference)
- battle_royale.abilities.shot_passion.ShotPassionNodeComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion - **IMPORTS** -> Math (Runtime module namespace reference)
- battle_royale.abilities.shot_passion.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent - **INHERITS** -> VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.VehicleShotPassionComponent.getInfo (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.VehicleShotPassionComponent.set_stage (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.VehicleShotPassionComponent._updateTimer (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.VehicleShotPassionComponent._getDuration (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty - **DECLARES_PROPERTY** -> battle_royale.abilities.shot_passion.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.shot_passion - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battle_royale.abilities.shot_passion - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.shot_passion - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.abilities.shot_passion.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.TankPartNames - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- battle_royale.abilities.shot_passion.TankPartNames - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.TankPartNames.getIdx (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupVFX (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem.getEffectGO (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem.update (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem.endShotPassion (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem.visualizeShotPassion (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__launch (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem.onMappingUnloaded (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupPostLoadVFX (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem - **DECLARES_METHOD** -> battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale.abilities.shot_passion - **IMPORTS** -> GenericComponents (Runtime module namespace reference)