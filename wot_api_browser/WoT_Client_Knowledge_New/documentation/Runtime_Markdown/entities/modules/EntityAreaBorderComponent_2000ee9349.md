# EntityAreaBorderComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/EntityAreaBorderComponent
- **Objects:** 109
- **Updated:** 2026-12-02 10:56:50

## Objects

### EntityAreaBorderComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/EntityAreaBorderComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "EntityAreaBorderComponent", 
    "GameEvent", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "Vector3", 
    "absolute_import", 
    "cached_property", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "settings_constants"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.DynamicScriptComponent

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

### EntityAreaBorderComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EVENT_BUS_SCOPE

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "COLOR_BLINDNESS_MATERIAL_PARAM_NAME", 
    "DRAW_TYPE_NORMAL", 
    "STRIPES_ENABLED_MATERIAL_PARAM_NAME", 
    "_onArenaBorderTypeChanged", 
    "_onAvatarReady", 
    "_onSettingsChanged", 
    "getClosestPoint", 
    "getDimensions", 
    "isBorderVisible", 
    "onDestroy", 
    "polygonCenter", 
    "sessionProvider", 
    "set_isVisible", 
    "settingsCore", 
    "updateBorderVisibility", 
    "updateColorBlindness", 
    "updateDrawStyle"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent._onArenaBorderTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

### EntityAreaBorderComponent.EntityAreaBorderComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.EntityAreaBorderComponent.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, searchRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.getDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.isBorderVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.set_isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.updateBorderVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Detection and Visibility, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.updateColorBlindness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.EntityAreaBorderComponent.updateDrawStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.EntityAreaBorderComponent"
}

**Additional Topics:** BigWorld Engine, Vehicle Customization, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.GameEvent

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

### EntityAreaBorderComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Visual Effects, Equipment and Consumables

### EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, BigWorld Engine, Equipment and Consumables

### EntityAreaBorderComponent.ISettingsCore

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** User Interface, BigWorld Engine, Equipment and Consumables, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.ISettingsCore"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Resources and Configuration

### EntityAreaBorderComponent.Vector3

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

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Store and Purchases

### EntityAreaBorderComponent.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Controls and Input

### EntityAreaBorderComponent.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Controls and Input

### EntityAreaBorderComponent.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Store and Purchases

### EntityAreaBorderComponent.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "EntityAreaBorderComponent.Vector3"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### EntityAreaBorderComponent.cached_property

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- EntityAreaBorderComponent.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- EntityAreaBorderComponent.cached_property - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EntityAreaBorderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.set (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.flatDistTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.distTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.pitch (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.distSqrTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.cross2D (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.scale (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.angle (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.setVector (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.yaw (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.getVector (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.isZero (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.lengthSquared (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.tuple (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.normalise (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.setPitchYaw (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.isReference (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.z (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.list (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.signedAngle (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.flatDistSqrTo (Runtime class dictionary)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.length (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.y (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.Vector3.x (Runtime property descriptor)
- EntityAreaBorderComponent.Vector3 - **DECLARES_METHOD** -> EntityAreaBorderComponent.Vector3.dot (Runtime class dictionary)
- EntityAreaBorderComponent.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent._onSettingsChanged (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.getDimensions (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.updateBorderVisibility (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent._onAvatarReady (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.updateDrawStyle (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.onDestroy (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent._onArenaBorderTypeChanged (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.EntityAreaBorderComponent.isBorderVisible (Runtime property descriptor)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.updateColorBlindness (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.getClosestPoint (Runtime class dictionary)
- EntityAreaBorderComponent.EntityAreaBorderComponent - **DECLARES_METHOD** -> EntityAreaBorderComponent.EntityAreaBorderComponent.set_isVisible (Runtime class dictionary)
- EntityAreaBorderComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- EntityAreaBorderComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.start (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- EntityAreaBorderComponent.IBattleSessionProvider - **DECLARES_METHOD** -> EntityAreaBorderComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.clearStorages (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.ISettingsCore.isReady (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.revertSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.applySetting (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.fini (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.applyStorages (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.ISettingsCore.interfaceScale (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.packSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.isSettingChanged (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.clear (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.ISettingsCore.serverSettings (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.init (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.previewSetting (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.getSetting (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.getApplyMethod (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.ISettingsCore.storages (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_PROPERTY** -> EntityAreaBorderComponent.ISettingsCore.options (Runtime property descriptor)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.applySettings (Runtime class dictionary)
- EntityAreaBorderComponent.ISettingsCore - **DECLARES_METHOD** -> EntityAreaBorderComponent.ISettingsCore.confirmChanges (Runtime class dictionary)
- EntityAreaBorderComponent - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)