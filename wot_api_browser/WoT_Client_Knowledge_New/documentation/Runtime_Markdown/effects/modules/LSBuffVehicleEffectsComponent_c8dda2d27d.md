# LSBuffVehicleEffectsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/LSBuffVehicleEffectsComponent
- **Objects:** 74
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSBuffVehicleEffectsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffVehicleEffectsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "DamageFromShotDecoder", 
    "IBattleSessionProvider", 
    "LSBuffSequencesComponent", 
    "LSBuffVehicleEffectsComponent", 
    "StrParam", 
    "VEHICLE_HIT_EFFECT", 
    "absolute_import", 
    "dependency", 
    "groupComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_activateEffects", 
    "_animators", 
    "_checkNode", 
    "_componentConfigs", 
    "_createGameObject", 
    "_deactivateEffects", 
    "_hasAppearance", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onSniperModeChanged", 
    "_startEffects", 
    "_stopEffects", 
    "_triggerEffects", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._activateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._animators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._checkNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._componentConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._createGameObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._deactivateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._hasAppearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onSniperModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._startEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._stopEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._triggerEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffSequencesComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffSequencesComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DEATH_MODULE", 
    "_START_TRIGGER", 
    "_guiSessionProvider", 
    "_onAvatarReady", 
    "_onShowDamageFromShot", 
    "_onVehicleKilled", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "onDestroy"
  ], 
  "bases": [
    "LSBuffSequencesComponent.LSBuffSequencesComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onShowDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, points, effectsIndex, damageFactor, lastMaterialIsShield)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, victimID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSBuffVehicleEffectsComponent.StrParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSBuffVehicleEffectsComponent.groupComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**specs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.StrParam - **INHERITS** -> xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffVehicleEffectsComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent - **INHERITS** -> LSBuffSequencesComponent.LSBuffSequencesComponent (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onAvatarReady (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent.onDestroy (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onVehicleKilled (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffVehicleEffectsComponent._onShowDamageFromShot (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.IBattleSessionProvider - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.DamageFromShotDecoder - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- LSBuffVehicleEffectsComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **INHERITS** -> last_stand.ls_buff_effect_component_common.LSBuffEffectComponentCommon (Runtime class __bases__)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._triggerEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._componentConfigs (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._activateEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._startEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._createGameObject (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._animators (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAvatarReady (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onAppearanceReady (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._onSniperModeChanged (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._checkNode (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent.onDestroy (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._stopEffects (Runtime class dictionary)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_PROPERTY** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._hasAppearance (Runtime property descriptor)
- LSBuffVehicleEffectsComponent.LSBuffSequencesComponent - **DECLARES_METHOD** -> LSBuffVehicleEffectsComponent.LSBuffSequencesComponent._deactivateEffects (Runtime class dictionary)