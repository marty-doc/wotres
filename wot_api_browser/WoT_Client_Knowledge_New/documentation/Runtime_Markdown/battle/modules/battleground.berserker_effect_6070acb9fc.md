# battleground.berserker_effect

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.berserker_effect
- **Objects:** 114
- **Updated:** 2026-12-02 10:57:49

## Objects

### battleground.berserker_effect

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/berserker_effect.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AnimationSequence", 
    "AvatarRelatedComponent", 
    "BattleRoyaleEquipments", 
    "BerserkerEffectComponent", 
    "BerserkerEffectObjectsSystem", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentController", 
    "ComponentDescriptorTyped", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "Loader", 
    "Math", 
    "ResMgr", 
    "SequenceComponent", 
    "TankPartIndexes", 
    "_BerserkerEffectObject", 
    "_TransformationParser", 
    "_VehicleHullEffect", 
    "_VehicleNodeEffect", 
    "_VehicleTurretEffect", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "loadComponentSystem", 
    "logging", 
    "math_utils", 
    "newFakeModel", 
    "viewvalues"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.AvatarRelatedComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.AvatarRelatedComponent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.AvatarRelatedComponent"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.AvatarRelatedComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.AvatarRelatedComponent"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.AvatarRelatedComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.AvatarRelatedComponent"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.BattleRoyaleEquipments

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

**Additional Topics:** Equipment and Consumables, Visual Effects

### battleground.berserker_effect.BerserkerEffectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BerserkerEffectComponent__APPEARANCE_COMPONENT_NAME", 
    "_BerserkerEffectComponent__addEffect", 
    "_BerserkerEffectComponent__destroyEffect", 
    "_BerserkerEffectComponent__dynObjectsCache", 
    "_BerserkerEffectComponent__getLoaders", 
    "_BerserkerEffectComponent__onEffectLoaded", 
    "_BerserkerEffectComponent__onEquipmentComponentUpdated", 
    "_BerserkerEffectComponent__onVehicleUpgradeFinished", 
    "_BerserkerEffectComponent__onVehicleUpgradeStarted", 
    "_BerserkerEffectComponent__sessionProvider", 
    "_initialize", 
    "deactivate"
  ], 
  "bases": [
    "battleground.components.AvatarRelatedComponent"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__addEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Crew and Skills, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectComponent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.BerserkerEffectObjectsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Iterate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration

### battleground.berserker_effect.BerserkerEffectObjectsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.BerserkerEffectObjectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration

### battleground.berserker_effect.ComponentController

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

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.addComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Visual Effects, Equipment and Consumables

### battleground.berserker_effect.ComponentController.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.removeComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentController.touchDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptorName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.ComponentController"
}

**Additional Topics:** Entities and Components, Visual Effects, Equipment and Consumables, User Interface

### battleground.berserker_effect.ComponentDescriptorTyped

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration

### battleground.berserker_effect.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration

### battleground.berserker_effect.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider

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

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Social Features and Communication

### battleground.berserker_effect.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.berserker_effect.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Security and Validation, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Replays and Battle Recording

### battleground.berserker_effect.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Equipment and Consumables, Missions and Objectives

### battleground.berserker_effect.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.Loader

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

**Additional Topics:** Crew and Skills, Visual Effects, Equipment and Consumables

### battleground.berserker_effect.SequenceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SequenceComponent__startUnchecked", 
    "_SequenceComponent__stopUnchecked", 
    "bindAsTerrainEffect", 
    "bindToCompound", 
    "bindToModel", 
    "createTerrainEffect", 
    "deactivate", 
    "destroy", 
    "disable", 
    "enable", 
    "sequenceAnimator", 
    "setTrigger", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent._SequenceComponent__startUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent._SequenceComponent__stopUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.bindAsTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.bindToCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.bindToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.SequenceComponent.createTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.SequenceComponent.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.sequenceAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Animation, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.berserker_effect.SequenceComponent.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.SequenceComponent.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect.TankPartIndexes"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect._BerserkerEffectObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BerserkerEffectObject__finish", 
    "activate", 
    "deactivate", 
    "destroy", 
    "endTime", 
    "hullEffectPlayer", 
    "tick", 
    "turretEffectPlayer", 
    "vehicleId"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._BerserkerEffectObject._BerserkerEffectObject__finish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._BerserkerEffectObject.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._BerserkerEffectObject.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._BerserkerEffectObject.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables

### battleground.berserker_effect._BerserkerEffectObject.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._BerserkerEffectObject.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Timers and Scheduling

### battleground.berserker_effect._BerserkerEffectObject.vehicleId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables

### battleground.berserker_effect._TransformationParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TransformationParser__DEFAULT_SECTION", 
    "_TransformationParser__dynObjectsCache", 
    "_TransformationParser__sessionProvider", 
    "_TransformationParser__vehicleTransformations", 
    "getTransform", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._TransformationParser.getTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehName, vehPartName, moduleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._TransformationParser"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._TransformationParser.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._TransformationParser"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.berserker_effect._VehicleHullEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TANK_PART_INDEX", 
    "_getModuleName"
  ], 
  "bases": [
    "battleground.berserker_effect._VehicleNodeEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect._VehicleHullEffect._getModuleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleHullEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.berserker_effect._VehicleNodeEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TANK_PART_INDEX", 
    "_VehicleNodeEffect__getTransform", 
    "_getModuleName", 
    "activate", 
    "deactivate", 
    "finished", 
    "setVehicleId"
  ], 
  "bases": [
    "battleground.components.SequenceComponent"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.berserker_effect._VehicleNodeEffect._VehicleNodeEffect__getTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.berserker_effect._VehicleNodeEffect._getModuleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.berserker_effect._VehicleNodeEffect.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.berserker_effect._VehicleNodeEffect.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.berserker_effect._VehicleNodeEffect.finished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.berserker_effect._VehicleNodeEffect.setVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

**Additional Topics:** Vehicles, Visual Effects, Equipment and Consumables, XML and Game Configuration

### battleground.berserker_effect._VehicleTurretEffect

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_TANK_PART_INDEX", 
    "_getModuleName"
  ], 
  "bases": [
    "battleground.berserker_effect._VehicleNodeEffect"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Turrets and Guns, Vehicles

### battleground.berserker_effect._VehicleTurretEffect._getModuleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.berserker_effect._VehicleTurretEffect"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Turrets and Guns, Vehicles

### battleground.berserker_effect._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Logging and Diagnostics

### battleground.berserker_effect.loadComponentSystem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.berserker_effect.newFakeModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Equipment and Consumables

### battleground.berserker_effect.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

## Relationships

- battleground.berserker_effect.BattleRoyaleEquipments - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.ComponentController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.reset (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.activate (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.addComponent (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.deactivate (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.registerComponent (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.removeComponent (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.destroy (Runtime class dictionary)
- battleground.berserker_effect.ComponentController - **DECLARES_METHOD** -> battleground.berserker_effect.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect - **INHERITS** -> battleground.components.SequenceComponent (Runtime class __bases__)
- battleground.berserker_effect._VehicleNodeEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleNodeEffect._VehicleNodeEffect__getTransform (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleNodeEffect.setVehicleId (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleNodeEffect.deactivate (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleNodeEffect._getModuleName (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect - **DECLARES_PROPERTY** -> battleground.berserker_effect._VehicleNodeEffect.finished (Runtime property descriptor)
- battleground.berserker_effect._VehicleNodeEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleNodeEffect.activate (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **INHERITS** -> battleground.components.AvatarRelatedComponent (Runtime class __bases__)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__addEffect (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent.deactivate (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._initialize (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished (Runtime class dictionary)
- battleground.berserker_effect._VehicleHullEffect - **INHERITS** -> battleground.berserker_effect._VehicleNodeEffect (Runtime class __bases__)
- battleground.berserker_effect._VehicleHullEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleHullEffect._getModuleName (Runtime class dictionary)
- battleground.berserker_effect - **IMPORTS** -> helpers.CallbackDelayer (Runtime module namespace reference)
- battleground.berserker_effect - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- battleground.berserker_effect - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battleground.berserker_effect.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.TankPartIndexes - **DECLARES_METHOD** -> battleground.berserker_effect.TankPartIndexes.getName (Runtime class dictionary)
- battleground.berserker_effect - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.berserker_effect - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.berserker_effect._VehicleTurretEffect - **INHERITS** -> battleground.berserker_effect._VehicleNodeEffect (Runtime class __bases__)
- battleground.berserker_effect._VehicleTurretEffect - **DECLARES_METHOD** -> battleground.berserker_effect._VehicleTurretEffect._getModuleName (Runtime class dictionary)
- battleground.berserker_effect - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.berserker_effect._TransformationParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect._TransformationParser - **DECLARES_METHOD** -> battleground.berserker_effect._TransformationParser.parse (Runtime class dictionary)
- battleground.berserker_effect._TransformationParser - **DECLARES_METHOD** -> battleground.berserker_effect._TransformationParser.getTransform (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectObjectsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- battleground.berserker_effect.BerserkerEffectObjectsSystem - **DECLARES_METHOD** -> battleground.berserker_effect.BerserkerEffectObjectsSystem.update (Runtime class dictionary)
- battleground.berserker_effect - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.berserker_effect._BerserkerEffectObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_METHOD** -> battleground.berserker_effect._BerserkerEffectObject.activate (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_PROPERTY** -> battleground.berserker_effect._BerserkerEffectObject.vehicleId (Runtime property descriptor)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_METHOD** -> battleground.berserker_effect._BerserkerEffectObject.deactivate (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_PROPERTY** -> battleground.berserker_effect._BerserkerEffectObject.endTime (Runtime property descriptor)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_METHOD** -> battleground.berserker_effect._BerserkerEffectObject._BerserkerEffectObject__finish (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_METHOD** -> battleground.berserker_effect._BerserkerEffectObject.destroy (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject - **DECLARES_METHOD** -> battleground.berserker_effect._BerserkerEffectObject.tick (Runtime class dictionary)
- battleground.berserker_effect - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- battleground.berserker_effect.Loader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.ComponentDescriptorTyped - **INHERITS** -> components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.berserker_effect.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.berserker_effect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.berserker_effect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.berserker_effect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.berserker_effect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.berserker_effect.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.berserker_effect.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.berserker_effect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.enable (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.stop (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.disable (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_PROPERTY** -> battleground.berserker_effect.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.unbind (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.start (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.destroy (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent - **DECLARES_METHOD** -> battleground.berserker_effect.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.berserker_effect - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.berserker_effect - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battleground.berserker_effect.AvatarRelatedComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- battleground.berserker_effect.AvatarRelatedComponent - **DECLARES_METHOD** -> battleground.berserker_effect.AvatarRelatedComponent.activate (Runtime class dictionary)
- battleground.berserker_effect.AvatarRelatedComponent - **DECLARES_METHOD** -> battleground.berserker_effect.AvatarRelatedComponent.deactivate (Runtime class dictionary)
- battleground.berserker_effect.AvatarRelatedComponent - **DECLARES_METHOD** -> battleground.berserker_effect.AvatarRelatedComponent._initialize (Runtime class dictionary)