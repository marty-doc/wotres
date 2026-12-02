# battleground.bot_drop_object

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.bot_drop_object
- **Objects:** 84
- **Updated:** 2026-12-02 10:57:49

## Objects

### battleground.bot_drop_object

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/bot_drop_object.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AirdropType", 
    "AnimationSequence", 
    "BattleReplay", 
    "BigWorld", 
    "BotAirdrop", 
    "CGF", 
    "CallbackDelayer", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "ISelfAssembler", 
    "Math", 
    "SequenceComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_replayEvents", 
    "logging", 
    "makeCallbackWeak", 
    "partial", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.AirdropType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ALTITUDE_CORRECTING", 
    "END_ANIMATION_TIME_CORRECTING", 
    "TYPE_TO_EQUIPMENT", 
    "_BotAirdrop__createDeliveryEffect", 
    "_BotAirdrop__createMarkerArea", 
    "_BotAirdrop__deliveryEffect", 
    "_BotAirdrop__deliveryPosition", 
    "_BotAirdrop__deliveryTime", 
    "_BotAirdrop__dynamicObjectsCache", 
    "_BotAirdrop__getEffect", 
    "_BotAirdrop__getEquipmentDescr", 
    "_BotAirdrop__markerArea", 
    "_BotAirdrop__on3dEffectLoaded", 
    "_BotAirdrop__onDeliverEffectLoaded", 
    "_BotAirdrop__onReplayTimeWarpStart", 
    "_BotAirdrop__plannedAnimDuration", 
    "_BotAirdrop__removeDeliveryEffect", 
    "_BotAirdrop__removeMarkerArea", 
    "_BotAirdrop__sessionProvider", 
    "_BotAirdrop__teamID", 
    "_BotAirdrop__yawAxis", 
    "destroy", 
    "owner", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__createDeliveryEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__createMarkerArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, equipmentDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEquipmentDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__on3dEffectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentDescr, effectP, position, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__onDeliverEffectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectP, position, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__onReplayTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeDeliveryEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeMarkerArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.bot_drop_object.BotAirdrop.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.bot_drop_object.BotAirdrop.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.bot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.bot_drop_object.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.bot_drop_object.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.bot_drop_object.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battleground.bot_drop_object.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.bot_drop_object.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.bot_drop_object.IBattleDynamicObjectsCache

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

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.bot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.bot_drop_object.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider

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

### battleground.bot_drop_object.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.bot_drop_object.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.bot_drop_object.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.bot_drop_object.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battleground.bot_drop_object.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.bot_drop_object.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.bot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battleground.bot_drop_object.ISelfAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "assembleOnLoad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.ISelfAssembler.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.ISelfAssembler"
}

**Additional Topics:** Equipment and Consumables

### battleground.bot_drop_object.SequenceComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent._SequenceComponent__startUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.bindAsTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.bindToCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.bindToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.createTerrainEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.sequenceAnimator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.setTrigger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object.SequenceComponent.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.bot_drop_object.SequenceComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.bot_drop_object._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battleground.bot_drop_object.g_replayEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

### battleground.bot_drop_object.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.bot_drop_object.partial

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

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.bot_drop_object - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- battleground.bot_drop_object.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.bot_drop_object.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.bot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.bot_drop_object.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.bot_drop_object.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.bot_drop_object.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.bot_drop_object.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.bot_drop_object.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.bot_drop_object.CallbackDelayer - **DECLARES_METHOD** -> battleground.bot_drop_object.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.bot_drop_object - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- battleground.bot_drop_object.AirdropType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.bot_drop_object.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.bot_drop_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.bot_drop_object - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.bot_drop_object - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.bot_drop_object - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.bot_drop_object - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battleground.bot_drop_object.ISelfAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.ISelfAssembler - **DECLARES_METHOD** -> battleground.bot_drop_object.ISelfAssembler.assembleOnLoad (Runtime class dictionary)
- battleground.bot_drop_object - **EXPOSES_RUNTIME_INSTANCE** -> ReplayEvents._ReplayEvents (Instance found in module global namespace)
- battleground.bot_drop_object.BotAirdrop - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.bot_drop_object.BotAirdrop - **INHERITS** -> battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__on3dEffectLoaded (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeDeliveryEffect (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__createMarkerArea (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEffect (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__onReplayTimeWarpStart (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__onDeliverEffectLoaded (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__getEquipmentDescr (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__removeMarkerArea (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop.start (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop._BotAirdrop__createDeliveryEffect (Runtime class dictionary)
- battleground.bot_drop_object.BotAirdrop - **DECLARES_METHOD** -> battleground.bot_drop_object.BotAirdrop.destroy (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.bot_drop_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.bot_drop_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.bot_drop_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.bot_drop_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.bot_drop_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.bot_drop_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.bot_drop_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.bot_drop_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.enable (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.stop (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.disable (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_PROPERTY** -> battleground.bot_drop_object.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.unbind (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.start (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.destroy (Runtime class dictionary)
- battleground.bot_drop_object.SequenceComponent - **DECLARES_METHOD** -> battleground.bot_drop_object.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.bot_drop_object - **IMPORTS** -> BigWorld (Runtime module namespace reference)