# battleground.airdrops

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.airdrops
- **Objects:** 68
- **Updated:** 2026-12-02 10:57:49

## Objects

### battleground.airdrops

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/airdrops.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AirdropType", 
    "Airdrops", 
    "AirdropsComponent", 
    "BotAirdrop", 
    "ClientArenaComponent", 
    "IBattleSessionProvider", 
    "PlaneLootAirdrop", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.AirdropType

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

### battleground.airdrops.Airdrops

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Airdrops__sessionProvider", 
    "scheduleBot", 
    "scheduleLoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.Airdrops.scheduleBot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.Airdrops"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.airdrops.Airdrops.scheduleLoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dropID, position, serverTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.Airdrops"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.airdrops.AirdropsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "battleground.airdrops.Airdrops"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.airdrops.BotAirdrop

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

### battleground.airdrops.BotAirdrop._BotAirdrop__createDeliveryEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.airdrops.BotAirdrop._BotAirdrop__createMarkerArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, equipmentDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.airdrops.BotAirdrop._BotAirdrop__getEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.airdrops.BotAirdrop._BotAirdrop__getEquipmentDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.BotAirdrop._BotAirdrop__on3dEffectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentDescr, effectP, position, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.airdrops.BotAirdrop._BotAirdrop__onDeliverEffectLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectP, position, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.airdrops.BotAirdrop._BotAirdrop__onReplayTimeWarpStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.airdrops.BotAirdrop._BotAirdrop__removeDeliveryEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.airdrops.BotAirdrop._BotAirdrop__removeMarkerArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.airdrops.BotAirdrop.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.airdrops.BotAirdrop.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.ClientArenaComponent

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

### battleground.airdrops.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### battleground.airdrops.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### battleground.airdrops.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.airdrops.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### battleground.airdrops.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.airdrops.IBattleSessionProvider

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

### battleground.airdrops.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.airdrops.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.airdrops.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battleground.airdrops.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.airdrops.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battleground.airdrops.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.airdrops.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.airdrops.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battleground.airdrops.PlaneLootAirdrop

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DESCEND_TIME", 
    "DROP_ALTITUDE", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "POST_DELIVERY_CARGO_LIFETIME", 
    "_PlaneLootAirdrop__dropCrate", 
    "_PlaneLootAirdrop__dynamicObjectsCache", 
    "_PlaneLootAirdrop__killCargo", 
    "_PlaneLootAirdrop__launchPlane", 
    "_PlaneLootAirdrop__onCargoLoad", 
    "_PlaneLootAirdrop__processFlightEnd", 
    "_PlaneLootAirdrop__sessionProvider", 
    "destroy", 
    "domain", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__killCargo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cargo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### battleground.airdrops.PlaneLootAirdrop.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.airdrops.PlaneLootAirdrop.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.airdrops - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.airdrops.BotAirdrop - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.airdrops.BotAirdrop - **INHERITS** -> battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__on3dEffectLoaded (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__removeDeliveryEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__createMarkerArea (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__getEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__onReplayTimeWarpStart (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__onDeliverEffectLoaded (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__getEquipmentDescr (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__removeMarkerArea (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop.start (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop._BotAirdrop__createDeliveryEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop - **DECLARES_METHOD** -> battleground.airdrops.BotAirdrop.destroy (Runtime class dictionary)
- battleground.airdrops.Airdrops - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.airdrops.Airdrops - **DECLARES_METHOD** -> battleground.airdrops.Airdrops.scheduleBot (Runtime class dictionary)
- battleground.airdrops.Airdrops - **DECLARES_METHOD** -> battleground.airdrops.Airdrops.scheduleLoot (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.airdrops.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.airdrops.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.airdrops.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.airdrops.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.airdrops.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.airdrops.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.airdrops.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.airdrops.AirdropsComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- battleground.airdrops.AirdropsComponent - **INHERITS** -> battleground.airdrops.Airdrops (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop - **INHERITS** -> battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__killCargo (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop.start (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop.destroy (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop - **DECLARES_METHOD** -> battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad (Runtime class dictionary)
- battleground.airdrops.AirdropType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.airdrops.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- battleground.airdrops.ClientArenaComponent - **DECLARES_METHOD** -> battleground.airdrops.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent - **DECLARES_METHOD** -> battleground.airdrops.ClientArenaComponent.destroy (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent - **DECLARES_METHOD** -> battleground.airdrops.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent - **DECLARES_METHOD** -> battleground.airdrops.ClientArenaComponent.update (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent - **DECLARES_METHOD** -> battleground.airdrops.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)