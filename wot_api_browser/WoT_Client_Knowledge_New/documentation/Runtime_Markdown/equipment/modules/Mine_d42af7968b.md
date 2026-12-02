# Mine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Mine
- **Objects:** 83
- **Updated:** 2026-12-02 10:57:00

## Objects

### Mine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/Mine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BREvents", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DETONATION_TIMER_SPEEDUP_TIME", 
    "EntityWorldObject", 
    "IBattleSessionProvider", 
    "Mine", 
    "MineField", 
    "MineFieldSystem", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "getEquipmentById", 
    "loadMines", 
    "logging", 
    "typing"
  ]
}

### Mine.BREvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Mine.BREvents.getSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.BREvents"
}

**Additional Topics:** Sound and Audio, Events and Handlers

### Mine.BREvents.playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.BREvents"
}

**Additional Topics:** Sound and Audio, Events and Handlers

### Mine.BREvents.playSoundPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (eventName, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.BREvents"
}

**Additional Topics:** Sound and Audio, Events and Handlers

### Mine.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### Mine.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### Mine.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### Mine.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### Mine.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Timers and Scheduling

### Mine.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### Mine.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling

### Mine.DETONATION_TIMER_SPEEDUP_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Timers and Scheduling, Vehicle Physics and Movement

### Mine.EntityWorldObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Mine.EntityWorldObject._loadWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Mine.EntityWorldObject._registerWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Mine.EntityWorldObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Mine.EntityWorldObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.EntityWorldObject"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Mine.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### Mine.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Mine.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### Mine.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### Mine.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### Mine.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### Mine.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Mine.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Mine.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Mine.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Mine.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Mine.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Mine.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Mine.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Mine.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Mine.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Mine.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### Mine.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Mine.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### Mine.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### Mine.Mine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Mine__onAvatarReady", 
    "_Mine__onObservedVehicleChanged", 
    "_loadWorldObject", 
    "_registerWorldObject", 
    "battleSession", 
    "fieldID", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_isDetonated", 
    "tick"
  ], 
  "bases": [
    "entity_world_object.EntityWorldObject"
  ]
}

### Mine.Mine._Mine__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

**Additional Topics:** Entities and Components

### Mine.Mine._Mine__onObservedVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observedVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

**Additional Topics:** Vehicles

### Mine.Mine._loadWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

### Mine.Mine._registerWorldObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.fieldID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.Mine"
}

### Mine.Mine.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.set_isDetonated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.Mine"
}

**Additional Topics:** Timers and Scheduling

### Mine.MineField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_MineField__setRTPC", 
    "_MineField__soundObjectName", 
    "_MineField__startTimerSound", 
    "_MineField__timeTillDetonation", 
    "addMine", 
    "destroy", 
    "hasMines", 
    "removeMine"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### Mine.MineField._MineField__setRTPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineField"
}

### Mine.MineField._MineField__soundObjectName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.MineField"
}

**Additional Topics:** Sound and Audio

### Mine.MineField._MineField__startTimerSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineField"
}

**Additional Topics:** Sound and Audio, Timers and Scheduling

### Mine.MineField._MineField__timeTillDetonation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.MineField"
}

### Mine.MineField.addMine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineField"
}

### Mine.MineField.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineField"
}

**Additional Topics:** Damage and Destruction

### Mine.MineField.hasMines

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.MineField"
}

### Mine.MineField.removeMine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineField"
}

### Mine.MineFieldSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MineActivated", 
    "MineIterate", 
    "Reactions", 
    "commonUpdate", 
    "destroy", 
    "onMineAdded", 
    "onMineRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration

### Mine.MineFieldSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineFieldSystem"
}

**Additional Topics:** Platform and System Integration

### Mine.MineFieldSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineFieldSystem"
}

**Additional Topics:** Damage and Destruction, Platform and System Integration

### Mine.MineFieldSystem.onMineAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineFieldSystem"
}

**Additional Topics:** Platform and System Integration

### Mine.MineFieldSystem.onMineRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineFieldSystem"
}

**Additional Topics:** Platform and System Integration

### Mine.MineFieldSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Mine.MineFieldSystem"
}

**Additional Topics:** Platform and System Integration

### Mine._logger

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

**Additional Topics:** Logging and Diagnostics

### Mine.g_playerEvents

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

**Additional Topics:** Events and Handlers

### Mine.getEquipmentById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Mine.loadMines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Mine.BREvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Mine.BREvents - **DECLARES_METHOD** -> Mine.BREvents.playSound (Runtime class dictionary)
- Mine.BREvents - **DECLARES_METHOD** -> Mine.BREvents.getSoundObject (Runtime class dictionary)
- Mine.BREvents - **DECLARES_METHOD** -> Mine.BREvents.playSoundPos (Runtime class dictionary)
- Mine - **IMPORTS** -> logging (Runtime module namespace reference)
- Mine.MineFieldSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- Mine.MineFieldSystem - **DECLARES_METHOD** -> Mine.MineFieldSystem.commonUpdate (Runtime class dictionary)
- Mine.MineFieldSystem - **DECLARES_METHOD** -> Mine.MineFieldSystem.periodUpdate (Runtime class dictionary)
- Mine.MineFieldSystem - **DECLARES_METHOD** -> Mine.MineFieldSystem.onMineRemoved (Runtime class dictionary)
- Mine.MineFieldSystem - **DECLARES_METHOD** -> Mine.MineFieldSystem.destroy (Runtime class dictionary)
- Mine.MineFieldSystem - **DECLARES_METHOD** -> Mine.MineFieldSystem.onMineAdded (Runtime class dictionary)
- Mine - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- Mine - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Mine - **IMPORTS** -> CGF (Runtime module namespace reference)
- Mine.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- Mine.CallbackDelayer - **DECLARES_METHOD** -> Mine.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- Mine.CallbackDelayer - **DECLARES_METHOD** -> Mine.CallbackDelayer.delayCallback (Runtime class dictionary)
- Mine.CallbackDelayer - **DECLARES_METHOD** -> Mine.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- Mine.CallbackDelayer - **DECLARES_METHOD** -> Mine.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- Mine.CallbackDelayer - **DECLARES_METHOD** -> Mine.CallbackDelayer.destroy (Runtime class dictionary)
- Mine.CallbackDelayer - **DECLARES_METHOD** -> Mine.CallbackDelayer.stopCallback (Runtime class dictionary)
- Mine - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- Mine.Mine - **INHERITS** -> entity_world_object.EntityWorldObject (Runtime class __bases__)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine._Mine__onObservedVehicleChanged (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine.onEnterWorld (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine._loadWorldObject (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine._Mine__onAvatarReady (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine._registerWorldObject (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine.set_isDetonated (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine.onLeaveWorld (Runtime class dictionary)
- Mine.Mine - **DECLARES_METHOD** -> Mine.Mine.tick (Runtime class dictionary)
- Mine.Mine - **DECLARES_PROPERTY** -> Mine.Mine.fieldID (Runtime property descriptor)
- Mine - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Mine.MineField - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- Mine.MineField - **DECLARES_PROPERTY** -> Mine.MineField._MineField__timeTillDetonation (Runtime property descriptor)
- Mine.MineField - **DECLARES_METHOD** -> Mine.MineField.addMine (Runtime class dictionary)
- Mine.MineField - **DECLARES_PROPERTY** -> Mine.MineField.hasMines (Runtime property descriptor)
- Mine.MineField - **DECLARES_METHOD** -> Mine.MineField.removeMine (Runtime class dictionary)
- Mine.MineField - **DECLARES_METHOD** -> Mine.MineField._MineField__setRTPC (Runtime class dictionary)
- Mine.MineField - **DECLARES_PROPERTY** -> Mine.MineField._MineField__soundObjectName (Runtime property descriptor)
- Mine.MineField - **DECLARES_METHOD** -> Mine.MineField.destroy (Runtime class dictionary)
- Mine.MineField - **DECLARES_METHOD** -> Mine.MineField._MineField__startTimerSound (Runtime class dictionary)
- Mine - **IMPORTS** -> typing (Runtime module namespace reference)
- Mine.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_PROPERTY** -> Mine.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_PROPERTY** -> Mine.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_PROPERTY** -> Mine.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.start (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.exit (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_PROPERTY** -> Mine.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.stop (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_PROPERTY** -> Mine.IBattleSessionProvider.shared (Runtime property descriptor)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_PROPERTY** -> Mine.IBattleSessionProvider.invitations (Runtime property descriptor)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Mine.IBattleSessionProvider - **DECLARES_METHOD** -> Mine.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Mine.EntityWorldObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Mine.EntityWorldObject - **DECLARES_METHOD** -> Mine.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- Mine.EntityWorldObject - **DECLARES_METHOD** -> Mine.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- Mine.EntityWorldObject - **DECLARES_METHOD** -> Mine.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- Mine.EntityWorldObject - **DECLARES_METHOD** -> Mine.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- Mine - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)