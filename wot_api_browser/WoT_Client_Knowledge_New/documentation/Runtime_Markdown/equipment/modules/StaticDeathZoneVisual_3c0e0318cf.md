# StaticDeathZoneVisual

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/StaticDeathZoneVisual
- **Objects:** 153
- **Updated:** 2026-12-02 10:57:06

## Objects

### StaticDeathZoneVisual

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/StaticDeathZoneVisual.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameEvent", 
    "GuiColorsLoader", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "StaticDeathZoneVisual", 
    "Vector3", 
    "Vector4", 
    "_BordersHelper", 
    "_BordersHelperCircle", 
    "_DrawType", 
    "absolute_import", 
    "dependency", 
    "division", 
    "enum", 
    "g_eventBus", 
    "math", 
    "settings_constants"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Maps and Environment

### StaticDeathZoneVisual.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, Maps and Environment

### StaticDeathZoneVisual.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, Maps and Environment

### StaticDeathZoneVisual.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Event"
}

**Additional Topics:** Events and Handlers, Maps and Environment

### StaticDeathZoneVisual.GameEvent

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

**Additional Topics:** Events and Handlers, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Social Features and Communication

### StaticDeathZoneVisual.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Maps and Environment, Social Features and Communication

### StaticDeathZoneVisual.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Security and Validation, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Replays and Battle Recording

### StaticDeathZoneVisual.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Maps and Environment, Missions and Objectives

### StaticDeathZoneVisual.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZoneVisual.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Maps and Environment, Vehicles

### StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Maps and Environment, Vehicles

### StaticDeathZoneVisual.ISettingsCore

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

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** User Interface, Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.ISettingsCore"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.StaticDeathZoneVisual

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_StaticDeathZoneVisual__getCurrentColor", 
    "_StaticDeathZoneVisual__onSettingsChanged", 
    "_drawBorders", 
    "_hideBorders", 
    "_onArenaBorderTypeChanged", 
    "_onAvatarReady", 
    "_onEntityActiveChanged", 
    "_removeBorders", 
    "_spaceID", 
    "_updateBorderDrawType", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "getDimensions", 
    "getPolygon", 
    "hide", 
    "onDestroy", 
    "onHideDeathZone", 
    "onShowDeathZone", 
    "resize", 
    "sessionProvider", 
    "settingsCore", 
    "show"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, colorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment, Resources and Configuration, XML and Game Configuration

### StaticDeathZoneVisual.StaticDeathZoneVisual._drawBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._hideBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._onArenaBorderTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Entities and Components, Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._onEntityActiveChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._removeBorders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** BigWorld Engine, Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual._updateBorderDrawType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDrawType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPointInverted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.getDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.getPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Damage and Destruction, Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.onHideDeathZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.onShowDeathZone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.resize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, size, rotation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.StaticDeathZoneVisual.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.StaticDeathZoneVisual"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment, Store and Purchases

### StaticDeathZoneVisual.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Controls and Input, Maps and Environment

### StaticDeathZoneVisual.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Controls and Input, Maps and Environment

### StaticDeathZoneVisual.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment, Store and Purchases

### StaticDeathZoneVisual.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector3"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment, Store and Purchases

### StaticDeathZoneVisual.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Controls and Input, Maps and Environment

### StaticDeathZoneVisual.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Controls and Input, Maps and Environment

### StaticDeathZoneVisual.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment, Store and Purchases

### StaticDeathZoneVisual.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StaticDeathZoneVisual.Vector4"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "bounds", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "init", 
    "polygon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelper.bounds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelper.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelper.getClosestPointInverted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelper.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, center, size, rotation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelper.polygon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZoneVisual._BordersHelper"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelperCircle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EPSILON", 
    "getClosestPoint", 
    "getClosestPointInverted", 
    "init"
  ], 
  "bases": [
    "StaticDeathZoneVisual._BordersHelper"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelperCircle.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._BordersHelperCircle"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelperCircle.getClosestPointInverted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._BordersHelperCircle"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._BordersHelperCircle.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, center, size, rotation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._BordersHelperCircle"
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._DrawType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "NORMAL", 
    "STRIPES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZoneVisual._DrawType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZoneVisual._DrawType"
}

**Additional Topics:** Localization and Text, Maps and Environment

## Relationships

- StaticDeathZoneVisual.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.set (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.flatDistTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.distTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.pitch (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.distSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.cross2D (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.scale (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.angle (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.setVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.yaw (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.getVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.isZero (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.lengthSquared (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.tuple (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.normalise (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.setPitchYaw (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.isReference (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.z (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.list (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.signedAngle (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.flatDistSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.length (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.y (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector3.x (Runtime property descriptor)
- StaticDeathZoneVisual.Vector3 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector3.dot (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_METHOD** -> StaticDeathZoneVisual.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_METHOD** -> StaticDeathZoneVisual.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_METHOD** -> StaticDeathZoneVisual.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.DynamicScriptComponent.keyName (Runtime property descriptor)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_METHOD** -> StaticDeathZoneVisual.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StaticDeathZoneVisual.DynamicScriptComponent - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.DynamicScriptComponent._isValid (Runtime property descriptor)
- StaticDeathZoneVisual - **IMPORTS** -> enum (Runtime module namespace reference)
- StaticDeathZoneVisual.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.set (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.flatDistTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.y (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.tuple (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.length (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.normalise (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.lengthSquared (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.distSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.distTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.x (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.isReference (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.cross2D (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.getVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.scale (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.z (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.setVector (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.list (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.Vector4.w (Runtime property descriptor)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.setPitchYaw (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.flatDistSqrTo (Runtime class dictionary)
- StaticDeathZoneVisual.Vector4 - **DECLARES_METHOD** -> StaticDeathZoneVisual.Vector4.dot (Runtime class dictionary)
- StaticDeathZoneVisual.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- StaticDeathZoneVisual._BordersHelperCircle - **INHERITS** -> StaticDeathZoneVisual._BordersHelper (Runtime class __bases__)
- StaticDeathZoneVisual._BordersHelperCircle - **DECLARES_METHOD** -> StaticDeathZoneVisual._BordersHelperCircle.init (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelperCircle - **DECLARES_METHOD** -> StaticDeathZoneVisual._BordersHelperCircle.getClosestPoint (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelperCircle - **DECLARES_METHOD** -> StaticDeathZoneVisual._BordersHelperCircle.getClosestPointInverted (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual._BordersHelper - **DECLARES_METHOD** -> StaticDeathZoneVisual._BordersHelper.init (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper - **DECLARES_PROPERTY** -> StaticDeathZoneVisual._BordersHelper.polygon (Runtime property descriptor)
- StaticDeathZoneVisual._BordersHelper - **DECLARES_METHOD** -> StaticDeathZoneVisual._BordersHelper.getClosestPointInverted (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper - **DECLARES_METHOD** -> StaticDeathZoneVisual._BordersHelper.getClosestPoint (Runtime class dictionary)
- StaticDeathZoneVisual._BordersHelper - **DECLARES_PROPERTY** -> StaticDeathZoneVisual._BordersHelper.bounds (Runtime property descriptor)
- StaticDeathZoneVisual.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.clearStorages (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.ISettingsCore.isReady (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.revertSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.applySetting (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.fini (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.applyStorages (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.ISettingsCore.interfaceScale (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.packSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.isSettingChanged (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.clear (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.ISettingsCore.serverSettings (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.init (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.previewSetting (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.getSetting (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.getApplyMethod (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.ISettingsCore.storages (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.ISettingsCore.options (Runtime property descriptor)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.applySettings (Runtime class dictionary)
- StaticDeathZoneVisual.ISettingsCore - **DECLARES_METHOD** -> StaticDeathZoneVisual.ISettingsCore.confirmChanges (Runtime class dictionary)
- StaticDeathZoneVisual - **IMPORTS** -> math (Runtime module namespace reference)
- StaticDeathZoneVisual._DrawType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- StaticDeathZoneVisual._DrawType - **DECLARES_METHOD** -> StaticDeathZoneVisual._DrawType._member_type_ (Runtime class dictionary)
- StaticDeathZoneVisual.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- StaticDeathZoneVisual.Event - **DECLARES_METHOD** -> StaticDeathZoneVisual.Event.clear (Runtime class dictionary)
- StaticDeathZoneVisual - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- StaticDeathZoneVisual - **IMPORTS** -> gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- StaticDeathZoneVisual.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.IBattleSessionProvider.dynamic (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.IBattleSessionProvider.battleCache (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.start (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.exit (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.stop (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.IBattleSessionProvider.shared (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.IBattleSessionProvider.invitations (Runtime property descriptor)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.getCtx (Runtime class dictionary)
- StaticDeathZoneVisual.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZoneVisual.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- StaticDeathZoneVisual - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- StaticDeathZoneVisual - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.show (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.onShowDeathZone (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.getDimensions (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._hideBorders (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._updateBorderDrawType (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._removeBorders (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.getPolygon (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPointInverted (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.resize (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_PROPERTY** -> StaticDeathZoneVisual.StaticDeathZoneVisual._spaceID (Runtime property descriptor)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.hide (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._onAvatarReady (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.onHideDeathZone (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._onEntityActiveChanged (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.onDestroy (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._drawBorders (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._onArenaBorderTypeChanged (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual.getClosestPoint (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__getCurrentColor (Runtime class dictionary)
- StaticDeathZoneVisual.StaticDeathZoneVisual - **DECLARES_METHOD** -> StaticDeathZoneVisual.StaticDeathZoneVisual._StaticDeathZoneVisual__onSettingsChanged (Runtime class dictionary)