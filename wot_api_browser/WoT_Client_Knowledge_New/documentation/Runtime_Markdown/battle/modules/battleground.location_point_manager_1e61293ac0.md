# battleground.location_point_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.location_point_manager
- **Objects:** 122
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.location_point_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/location_point_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "COMMAND_NAME_TO_LOCATION_MARKER_SUBTYPE", 
    "CallbackDelayer", 
    "CombatEquipmentManager", 
    "IBattleSessionProvider", 
    "LocationMarkerSubType", 
    "LocationPointData", 
    "LocationPointManager", 
    "MarkerType", 
    "Math", 
    "ResMgr", 
    "_ACTIONS", 
    "_AREA_VISUAL_SECTION", 
    "_CHECK_DISTANCE_CALLBACK_TIME", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_DIR_UP", 
    "_DISTANCE_FOR_MARKER_REMOVAL", 
    "_DYNAMIC_OBJECTS_CONFIG_FILE", 
    "_EquipmentAdapter", 
    "_STUN_AREA_DEFAULTS", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "g_locationPointManager", 
    "logging", 
    "makeCallbackWeak", 
    "namedtuple", 
    "range", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.BATTLE_CHAT_COMMAND_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager.CallbackDelayer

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

### battleground.location_point_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.location_point_manager.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.location_point_manager.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.location_point_manager.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battleground.location_point_manager.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.location_point_manager.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.location_point_manager.CombatEquipmentManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bombsCnt, areaWidth, areaLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Timers and Scheduling

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eq, pos, direction, time, areaUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Events and Handlers, Battle Interface and HUD

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.createEquipmentSelectedArea

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.lastSmokeInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Visual Effects

### battleground.location_point_manager.CombatEquipmentManager.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.onSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smokeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Visual Effects

### battleground.location_point_manager.CombatEquipmentManager.setEquipmentApplicationPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, point, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.setVFXVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.showCarpetBombing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, pos, direction, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.showHittingArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, pos, direction, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.testArtyStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.CombatEquipmentManager.updatePlaneTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planeTrajectory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### battleground.location_point_manager.IBattleSessionProvider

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

### battleground.location_point_manager.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.location_point_manager.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.location_point_manager.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battleground.location_point_manager.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.location_point_manager.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.location_point_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battleground.location_point_manager.LocationMarkerSubType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager.LocationMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationMarkerSubType"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager.LocationPointData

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

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_LocationPointManager__addVisualisationArea", 
    "_LocationPointManager__checkDistanceForRepliersCB", 
    "_LocationPointManager__createArea", 
    "_LocationPointManager__getAreaParamsConfig", 
    "_LocationPointManager__onPrereqsLoaded", 
    "_LocationPointManager__onRemoveCommandReceived", 
    "_LocationPointManager__onReplyFeedbackReceived", 
    "_LocationPointManager__removeMarkedArea", 
    "activate", 
    "addLocationPoint", 
    "deactivate", 
    "getLocationPointData", 
    "getRepliablePoints", 
    "loadPrerequisites", 
    "markedAreas", 
    "sessionProvider", 
    "setGUIVisible"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__addVisualisationArea

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__checkDistanceForRepliersCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__createArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, visualisationParams, areaIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__getAreaParamsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.location_point_manager.LocationPointManager._LocationPointManager__onPrereqsLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager._LocationPointManager__removeMarkedArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.addLocationPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.getLocationPointData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.getRepliablePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currPlayerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.loadPrerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.markedAreas

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.LocationPointManager.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.MarkerType"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.MarkerType"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager._ACTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battleground.location_point_manager._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.location_point_manager._CHECK_DISTANCE_CALLBACK_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.location_point_manager._DEFAULT_ACTIVE_COMMAND_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._DISTANCE_FOR_MARKER_REMOVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager._DYNAMIC_OBJECTS_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.location_point_manager._EquipmentAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_EquipmentAdapter(areaWidth, areaLength, areaVisual, areaColor, areaMarker)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager._EquipmentAdapter._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._EquipmentAdapter._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _EquipmentAdapter object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._EquipmentAdapter._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _EquipmentAdapter object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._EquipmentAdapter.areaColor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._EquipmentAdapter.areaLength

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._EquipmentAdapter.areaMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.location_point_manager._EquipmentAdapter.areaVisual

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._EquipmentAdapter.areaWidth

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager._logger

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

### battleground.location_point_manager.g_locationPointManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.location_point_manager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.range"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.range"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.location_point_manager.range"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.range"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.range"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.range"
}

**Additional Topics:** Equipment and Consumables

### battleground.location_point_manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battleground.location_point_manager.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battleground.location_point_manager - **EXPOSES_RUNTIME_INSTANCE** -> battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- battleground.location_point_manager.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.location_point_manager.CallbackDelayer - **DECLARES_METHOD** -> battleground.location_point_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer - **DECLARES_METHOD** -> battleground.location_point_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer - **DECLARES_METHOD** -> battleground.location_point_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer - **DECLARES_METHOD** -> battleground.location_point_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer - **DECLARES_METHOD** -> battleground.location_point_manager.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer - **DECLARES_METHOD** -> battleground.location_point_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_METHOD** -> battleground.location_point_manager._EquipmentAdapter._make (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_PROPERTY** -> battleground.location_point_manager._EquipmentAdapter.areaLength (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_METHOD** -> battleground.location_point_manager._EquipmentAdapter._asdict (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_PROPERTY** -> battleground.location_point_manager._EquipmentAdapter.areaVisual (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_METHOD** -> battleground.location_point_manager._EquipmentAdapter._replace (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_PROPERTY** -> battleground.location_point_manager._EquipmentAdapter.areaColor (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_PROPERTY** -> battleground.location_point_manager._EquipmentAdapter.areaWidth (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter - **DECLARES_PROPERTY** -> battleground.location_point_manager._EquipmentAdapter.areaMarker (Runtime property descriptor)
- battleground.location_point_manager.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battleground.location_point_manager.MarkerType - **DECLARES_METHOD** -> battleground.location_point_manager.MarkerType._member_type_ (Runtime class dictionary)
- battleground.location_point_manager.MarkerType - **DECLARES_METHOD** -> battleground.location_point_manager.MarkerType.getEnumValueByName (Runtime class dictionary)
- battleground.location_point_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.getActionName (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.isUnitChatAction (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS - **DECLARES_METHOD** -> battleground.location_point_manager._ACTIONS.isBattleChatAction (Runtime class dictionary)
- battleground.location_point_manager - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- battleground.location_point_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.location_point_manager.LocationPointManager - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__getAreaParamsConfig (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.activate (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.getRepliablePoints (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.setGUIVisible (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__onReplyFeedbackReceived (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__checkDistanceForRepliersCB (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.getLocationPointData (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_PROPERTY** -> battleground.location_point_manager.LocationPointManager.markedAreas (Runtime property descriptor)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__onPrereqsLoaded (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.loadPrerequisites (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__createArea (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.addLocationPoint (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager.deactivate (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__onRemoveCommandReceived (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__addVisualisationArea (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager - **DECLARES_METHOD** -> battleground.location_point_manager.LocationPointManager._LocationPointManager__removeMarkedArea (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_PROPERTY** -> battleground.location_point_manager.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager.handleKey (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- battleground.location_point_manager.LocationPointData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- battleground.location_point_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.location_point_manager.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- battleground.location_point_manager.range - **DECLARES_METHOD** -> battleground.location_point_manager.range.count (Runtime class dictionary)
- battleground.location_point_manager.range - **DECLARES_METHOD** -> battleground.location_point_manager.range.index (Runtime class dictionary)
- battleground.location_point_manager.range - **DECLARES_PROPERTY** -> battleground.location_point_manager.range.stop (Runtime property descriptor)
- battleground.location_point_manager.range - **DECLARES_PROPERTY** -> battleground.location_point_manager.range.start (Runtime property descriptor)
- battleground.location_point_manager.range - **DECLARES_PROPERTY** -> battleground.location_point_manager.range.step (Runtime property descriptor)
- battleground.location_point_manager.range - **DECLARES_METHOD** -> battleground.location_point_manager.range._newrange__getitem_slice (Runtime class dictionary)
- battleground.location_point_manager - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.location_point_manager.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.location_point_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.location_point_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.location_point_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.location_point_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.location_point_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.location_point_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.location_point_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.location_point_manager.LocationMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battleground.location_point_manager.LocationMarkerSubType - **DECLARES_METHOD** -> battleground.location_point_manager.LocationMarkerSubType._member_type_ (Runtime class dictionary)
- battleground.location_point_manager.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)