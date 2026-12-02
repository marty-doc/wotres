# AvatarInputHandler.vehicles_selection_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.vehicles_selection_mode
- **Objects:** 151
- **Updated:** 2026-12-02 10:56:43

## Objects

### AvatarInputHandler.vehicles_selection_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/vehicles_selection_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "ISettingsCore", 
    "Math", 
    "RotatingCoursorCamera", 
    "TankPartIndexes", 
    "VEHICLE_SELECTION_BLOCK_DELAY", 
    "VehiclesSelectionControlMode", 
    "_CameraManager", 
    "_CameraMover", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "cameras", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "keys_handlers", 
    "logging", 
    "math", 
    "math_utils", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.IControlMode.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.vehicles_selection_mode.IControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.resetGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.IControlMode"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RotatingCoursorCamera__createCamera", 
    "aimingSystem", 
    "clampDistance", 
    "destroy", 
    "handleMouseEvent", 
    "move", 
    "pivotDistance", 
    "setup", 
    "sourceMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera._RotatingCoursorCamera__createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.clampDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Camera and View, Entities and Components

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rotations, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.pivotDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPosition, initialRotations, distanceToTarget)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.sourceMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.TankPartIndexes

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

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.TankPartIndexes"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.VEHICLE_SELECTION_BLOCK_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehiclesSelectionControlMode__dynamicObjectsCache", 
    "_VehiclesSelectionControlMode__guiSessionProvider", 
    "_VehiclesSelectionControlMode__onArenaPeriodChanged", 
    "_VehiclesSelectionControlMode__onLockedState", 
    "_VehiclesSelectionControlMode__updateArenaPeriod", 
    "alwaysReceiveKeyEvents", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "moveCameraToDefault", 
    "onRecreateDevice"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.moveCameraToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.vehicles_selection_mode._CameraManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CAMERA_TRANSITION_DURATION", 
    "_CameraManager__CAMERA_PITCH", 
    "_CameraManager__CAM_CHANGING_SETTINGS", 
    "_CameraManager__MIN_CAMERA_DISTANCE", 
    "_CameraManager__locateCameraOnAllVehicles", 
    "_CameraManager__onSettingsChanged", 
    "_CameraManager__onVehicleEnteredWorld", 
    "_CameraManager__sessionProvider", 
    "_CameraManager__setCamera", 
    "_CameraManager__settingsCore", 
    "camera", 
    "handleMouseEvent", 
    "moveCameraToDefault", 
    "reset", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__locateCameraOnAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onVehicleEnteredWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Events and Handlers, Controls and Input, Camera and View, Entities and Components

### AvatarInputHandler.vehicles_selection_mode._CameraManager.moveCameraToDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraManager"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CameraMover__TICK_DELAY", 
    "_CameraMover__getNewValueForParameter", 
    "_CameraMover__getYawTotalChange", 
    "_CameraMover__tick", 
    "startMovementTo", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getNewValueForParameter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, timePassed, totalTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getYawTotalChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startYaw, finalYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraMover.startMovementTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, finalYaw, finalPitch, pivotDistance, transtitionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._CameraMover.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.vehicles_selection_mode._CameraMover"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.vehicles_selection_mode._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onArenaPeriodChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__updateArenaPeriod (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.moveCameraToDefault (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode._VehiclesSelectionControlMode__onLockedState (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.VehiclesSelectionControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.vehicles_selection_mode.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.TankPartIndexes - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.TankPartIndexes.getName (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> AvatarInputHandler.keys_handlers (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.setup (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.move (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.sourceMatrix (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera._RotatingCoursorCamera__createCamera (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.pivotDistance (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.RotatingCoursorCamera.clampDistance (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode._CameraMover - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode._CameraMover - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraMover.stop (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getYawTotalChange (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__tick (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraMover.startMovementTo (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraMover - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraMover._CameraMover__getNewValueForParameter (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onSettingsChanged (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager.moveCameraToDefault (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager.stop (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__onVehicleEnteredWorld (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager.reset (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__locateCameraOnAllVehicles (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager.start (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_PROPERTY** -> AvatarInputHandler.vehicles_selection_mode._CameraManager.camera (Runtime property descriptor)
- AvatarInputHandler.vehicles_selection_mode._CameraManager - **DECLARES_METHOD** -> AvatarInputHandler.vehicles_selection_mode._CameraManager._CameraManager__setCamera (Runtime class dictionary)
- AvatarInputHandler.vehicles_selection_mode.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)