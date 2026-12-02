# grinch.cgf.grinch_sounds_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/grinch.cgf.grinch_sounds_manager
- **Objects:** 82
- **Updated:** 2026-12-02 11:00:10

## Objects

### grinch.cgf.grinch_sounds_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/cgf/grinch_sounds_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CallbacksSetByID", 
    "GameplayEnterSoundSystem", 
    "GiftPickupAndDeliverSoundSystem", 
    "GrinchMusicSystem", 
    "IBattleSessionProvider", 
    "IS_CHINA", 
    "LanguageSwitchSystem", 
    "MusicGiftSpawnEvent", 
    "PresentComponent", 
    "WWISE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "sound_helpers", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.CallbackDelayer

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

### grinch.cgf.grinch_sounds_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallbacksSetByID__callbackIDs", 
    "_CallbacksSetByID__funcWrapper", 
    "clear", 
    "delayCallback", 
    "hasDelayedCallbackID", 
    "stopCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID._CallbacksSetByID__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, seconds, function, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.hasDelayedCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### grinch.cgf.grinch_sounds_manager.CallbacksSetByID.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.CallbacksSetByID"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Reactions", 
    "_GRINCH_GAMEPLAY_EXIT", 
    "_GRINCH_VO_PREBATTLE", 
    "_GameplayEnterSoundSystem__onArenaPeriodChange", 
    "_GameplayEnterSoundSystem__playExitSound", 
    "_GameplayEnterSoundSystem__playPrebattleVo", 
    "_GameplayEnterSoundSystem__sessionProvider", 
    "_PREBATTLE_VO_START_TIME", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "_GRINCH_GIFT_DELIVERED", 
    "_GRINCH_GIFT_LOST", 
    "_GRINCH_GIFT_PICKUP", 
    "_GRINCH_GIFT_PICKUP_FULL", 
    "_GiftPickupAndDeliverSoundSystem__onVehicleKilled", 
    "_GiftPickupAndDeliverSoundSystem__sessionProvider", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onVehiclePresentsChanged", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem._GiftPickupAndDeliverSoundSystem__onVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, oldPresents, newPresents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Reactions", 
    "_COUNT_DOWN_DURATION", 
    "_GIFT_SPAWN_EVENT_TIMES", 
    "_GrinchMusicSystem__getUniqueCallbackID", 
    "_GrinchMusicSystem__onArenaPeriodChange", 
    "_GrinchMusicSystem__removeCallbacks", 
    "_GrinchMusicSystem__resetCallbacks", 
    "_GrinchMusicSystem__sessionProvider", 
    "_GrinchMusicSystem__triggerMusicEvent", 
    "_MUSIC_BATTLE_END", 
    "_MUSIC_BATTLE_START", 
    "_MUSIC_RECONNECTED", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__getUniqueCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.GrinchMusicSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### grinch.cgf.grinch_sounds_manager.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Reactions", 
    "_NAME", 
    "_VALUE_CN", 
    "_VALUE_NON_RU", 
    "_getValue", 
    "getLanguageSwitch", 
    "getSwitchGroupName", 
    "onMappingLoaded"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getLanguageSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getSwitchGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### grinch.cgf.grinch_sounds_manager.MusicGiftSpawnEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FIRST", 
    "LAST", 
    "SECOND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.cgf.grinch_sounds_manager.PresentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bigPresent", 
    "category", 
    "editorTitle", 
    "getVehicle", 
    "present", 
    "rotationTarget", 
    "setVehicle", 
    "top", 
    "topY", 
    "topYBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.cgf.grinch_sounds_manager.PresentComponent.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.PresentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.grinch_sounds_manager.PresentComponent.setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.cgf.grinch_sounds_manager.PresentComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.cgf.grinch_sounds_manager._logger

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

## Relationships

- grinch.cgf.grinch_sounds_manager.PresentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.PresentComponent - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.PresentComponent.getVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.PresentComponent - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.PresentComponent.setVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> WWISE (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getLanguageSwitch (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.getSwitchGroupName (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem._getValue (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.LanguageSwitchSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbacksSetByID.hasDelayedCallbackID (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbacksSetByID.delayCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbacksSetByID.clear (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbacksSetByID._CallbacksSetByID__funcWrapper (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbacksSetByID - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbacksSetByID.stopCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__onArenaPeriodChange (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playPrebattleVo (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem._GameplayEnterSoundSystem__playExitSound (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GameplayEnterSoundSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbackDelayer.destroy (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.CallbackDelayer - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem._GiftPickupAndDeliverSoundSystem__onVehicleKilled (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onVehiclePresentsChanged (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.update (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GiftPickupAndDeliverSoundSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__removeCallbacks (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__getUniqueCallbackID (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__onArenaPeriodChange (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__triggerMusicEvent (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.GrinchMusicSystem - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.GrinchMusicSystem._GrinchMusicSystem__resetCallbacks (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.grinch_sounds_manager.MusicGiftSpawnEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> grinch.cgf.sound_helpers (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.cgf.grinch_sounds_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.grinch_sounds_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)