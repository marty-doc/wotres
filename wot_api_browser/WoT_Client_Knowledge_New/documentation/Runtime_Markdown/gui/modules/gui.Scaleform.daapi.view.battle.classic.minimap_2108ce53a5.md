# gui.Scaleform.daapi.view.battle.classic.minimap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.classic.minimap
- **Objects:** 128
- **Updated:** 2026-12-02 11:00:41

## Objects

### gui.Scaleform.daapi.view.battle.classic.minimap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "AccountSettings", 
    "BASE_CMD_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_MINIMAP_CONSTS", 
    "BattleReplay", 
    "BigWorld", 
    "ClassicMinimapComponent", 
    "ClassicMinimapPingPlugin", 
    "ClassicTeleportPlugin", 
    "CommandMapping", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "GlobalSettingsPlugin", 
    "IS_DEVELOPMENT", 
    "Keys", 
    "LOG_DEBUG", 
    "MarkerType", 
    "Math", 
    "MessengerEntry", 
    "TeamsOrControlsPointsPlugin", 
    "_ACTIONS", 
    "_BASE_PING_RANGE", 
    "_CLASSIC_MINIMAP_DIMENSIONS", 
    "_C_NAME", 
    "_EMinimapMouseKey", 
    "_LOCATION_PING_RANGE", 
    "_MAX_BASE_SCALE", 
    "_MIN_BASE_SCALE", 
    "_S_NAME", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "common", 
    "component", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_repeatKeyHandlers", 
    "getBaseTeamAndIDFromUniqueID", 
    "getUniqueTeamOrControlPointID", 
    "logging", 
    "minimap_utils", 
    "plugins", 
    "settings", 
    "settings_constants"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.BATTLE_CHAT_COMMAND_NAMES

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

### gui.Scaleform.daapi.view.battle.classic.minimap.BATTLE_MINIMAP_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MODE_ATTENTION_TO", 
    "MODE_GOING_THERE", 
    "SCENARIO_EVENT_ALERT", 
    "SCENARIO_EVENT_EFFECT", 
    "SET_POINT_NUMBER", 
    "SET_STATE", 
    "STATE_ACTIVE", 
    "STATE_ATTACK", 
    "STATE_DEFAULT", 
    "STATE_IDLE", 
    "STATE_NOT_ACTIVE", 
    "STATE_REPLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setupPlugins", 
    "getMinimapDimensions", 
    "hasMinimapGrid"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ClassicMinimapPingPlugin__getNearestBaseForPosition", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_processCommandByPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._ClassicMinimapPingPlugin__getNearestBaseForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inPosition, range_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._getClickPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._getIdByBaseNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._processCommandByPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.classic.minimap.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_AccountSettingsClass", 
    "_GlobalSettingsPlugin__canChangeAlpha", 
    "_GlobalSettingsPlugin__handleKey", 
    "_GlobalSettingsPlugin__handleMinimapCmd", 
    "_GlobalSettingsPlugin__handleRepeatKeyEvent", 
    "_GlobalSettingsPlugin__setSizeByStep", 
    "_GlobalSettingsPlugin__updateAlpha", 
    "_changeSizeSettings", 
    "_currentSizeSettings", 
    "_isVisible", 
    "_saveSettings", 
    "_sizeIndex", 
    "_toogleVisible", 
    "applyNewSize", 
    "setSettings", 
    "start", 
    "stop", 
    "updateSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._AccountSettingsClass

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleMinimapCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleRepeatKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__setSizeByStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, step)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__updateAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._changeSizeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSizeSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._saveSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._toogleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType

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

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_TeamsOrControlsPointsPlugin__addBaseEntry", 
    "_TeamsOrControlsPointsPlugin__addControlPoints", 
    "_TeamsOrControlsPointsPlugin__addPointEntry", 
    "_TeamsOrControlsPointsPlugin__addTeamBasePositions", 
    "_TeamsOrControlsPointsPlugin__addTeamSpawnPoints", 
    "_TeamsOrControlsPointsPlugin__entries", 
    "_TeamsOrControlsPointsPlugin__hasActiveCommit", 
    "_TeamsOrControlsPointsPlugin__markerIDs", 
    "_TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived", 
    "_TeamsOrControlsPointsPlugin__onRemoveCommandReceived", 
    "_TeamsOrControlsPointsPlugin__onReplyFeedbackReceived", 
    "_TeamsOrControlsPointsPlugin__onTeamChanged", 
    "_TeamsOrControlsPointsPlugin__personalTeam", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addBaseEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addControlPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addPointEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamBasePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamSpawnPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, commandID, markerType, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS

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

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._BASE_PING_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

63

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._CLASSIC_MINIMAP_DIMENSIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._C_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap._EMinimapMouseKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "KEY_MBL", 
    "KEY_MBM", 
    "KEY_MBR", 
    "KEY_M_1", 
    "KEY_M_2", 
    "KEY_M_3", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap._EMinimapMouseKey._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.classic.minimap._EMinimapMouseKey"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._LOCATION_PING_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._MAX_BASE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._MIN_BASE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.classic.minimap._S_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.classic.minimap._logger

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

### gui.Scaleform.daapi.view.battle.classic.minimap.g_playerEvents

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

### gui.Scaleform.daapi.view.battle.classic.minimap.getBaseTeamAndIDFromUniqueID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.classic.minimap.getUniqueTeamOrControlPointID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseTeamID, baseID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.classic.minimap.BATTLE_MINIMAP_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._saveSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleRepeatKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleMinimapCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._AccountSettingsClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__updateAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__setSizeByStep (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin._changeSizeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.minimap._EMinimapMouseKey - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap._EMinimapMouseKey - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._EMinimapMouseKey._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._S_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicTeleportPlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._ClassicMinimapPingPlugin__getNearestBaseForPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap._C_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.getActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamBasePositions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addBaseEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamSpawnPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addControlPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.TeamsOrControlsPointsPlugin.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.minimap - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent.getMinimapDimensions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.classic.minimap.ClassicMinimapComponent.hasMinimapGrid (Runtime class dictionary)