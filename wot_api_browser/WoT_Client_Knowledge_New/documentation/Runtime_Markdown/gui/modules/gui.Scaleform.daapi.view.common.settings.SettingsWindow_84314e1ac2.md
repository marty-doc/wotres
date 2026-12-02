# gui.Scaleform.daapi.view.common.settings.SettingsWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.settings.SettingsWindow
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:56

## Objects

### gui.Scaleform.daapi.view.common.settings.SettingsWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "APPLY_METHOD", 
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "COLOR_SETTINGS_TAB_IDX", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "IAnonymizerController", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "INewbieBattleHintsController", 
    "ISettingsCore", 
    "LIMITED_UI_KEY", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "LimitedUILogItem", 
    "LimitedUILogScreenParent", 
    "LimitedUILogger", 
    "LuiRuleTypes", 
    "MISC_GUI_SETTINGS", 
    "NewbieHintsSettingsTooltipsUILogger", 
    "NewbieHintsSettingsUILogger", 
    "PROTO_TYPE", 
    "R", 
    "RES_ICONS", 
    "SETTINGS", 
    "SETTINGS_DIALOGS", 
    "SETTINGS_GROUP", 
    "SFViewLoadParams", 
    "SettingsParams", 
    "SettingsWindow", 
    "SettingsWindowMeta", 
    "Sound", 
    "VIEW_ALIAS", 
    "VOIP", 
    "WGC", 
    "_PAGES", 
    "_PAGES_INDICES", 
    "_delayCall", 
    "_g_lastTabIdx", 
    "_getLastTabIndex", 
    "_setLastTabIndex", 
    "absolute_import", 
    "backport", 
    "decorators", 
    "dependency", 
    "events", 
    "flashObject2Dict", 
    "functools", 
    "g_eventBus", 
    "g_guiResetters", 
    "getNewSettings", 
    "graphics", 
    "icons", 
    "invalidateSettings", 
    "makeHtmlString", 
    "proto_getter", 
    "server_settings", 
    "settings_constants", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.APPLY_METHOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DELAYED", 
    "NEXT_BATTLE", 
    "NORMAL", 
    "RESTART"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings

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

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.COLOR_SETTINGS_TAB_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

colorSettingsTabIdx

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isAnonymized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isRestricted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.getDisplayCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.isUserSettingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.resetHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore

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

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LIMITED_UI_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LIMITED_UI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DISABLE_LIMITED_UI_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogItem._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogItem"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogScreenParent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "SETTINGS_WINDOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogScreenParent._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogScreenParent"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickOnce"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogger.handleClickOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, parentScreen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.LuiRuleTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.MISC_GUI_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

misc_gui_settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_currentTooltip", 
    "_onHideTooltip", 
    "_onShowTooltip", 
    "_tooltipIdMapping", 
    "appLoader", 
    "finalize", 
    "initialize", 
    "tooltipMgr"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger._onHideTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger._onShowTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger.tooltipMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onSettingsChanged", 
    "resetButtonClicked", 
    "settingsCore"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger.onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger.resetButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 820, 
  "attribute_names": [
    "AIM_ARMORFLASHLIGHT_COLORSCHEMAS", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_ENABLED_LABEL", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_FILL_LABEL", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN1", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN2", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN3", 
    "AIM_ARMORFLASHLIGHT_OPACITY", 
    "AIM_ARMORFLASHLIGHT_PERFORMANCEIMPACT", 
    "AIM_ARMORFLASHLIGHT_RESOLUTIONSCALING", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_HIGH", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_LOW", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_MEDIUM", 
    "AIM_CASSETTE", 
    "AIM_CENTRALTAG", 
    "AIM_CENTRALTAG_TYPE0", 
    "AIM_CENTRALTAG_TYPE1", 
    "AIM_CENTRALTAG_TYPE10", 
    "AIM_CENTRALTAG_TYPE11", 
    "AIM_CENTRALTAG_TYPE12", 
    "AIM_CENTRALTAG_TYPE13", 
    "AIM_CENTRALTAG_TYPE2", 
    "AIM_CENTRALTAG_TYPE3", 
    "AIM_CENTRALTAG_TYPE4", 
    "AIM_CENTRALTAG_TYPE5", 
    "AIM_CENTRALTAG_TYPE6", 
    "AIM_CENTRALTAG_TYPE7", 
    "AIM_CENTRALTAG_TYPE8", 
    "AIM_CENTRALTAG_TYPE9", 
    "AIM_CONDITION", 
    "AIM_GUNTAG", 
    "AIM_GUNTAG_TYPE0", 
    "AIM_GUNTAG_TYPE1", 
    "AIM_GUNTAG_TYPE10", 
    "AIM_GUNTAG_TYPE11", 
    "AIM_GUNTAG_TYPE12", 
    "AIM_GUNTAG_TYPE13", 
    "AIM_GUNTAG_TYPE14", 
    "AIM_GUNTAG_TYPE2", 
    "AIM_GUNTAG_TYPE3", 
    "AIM_GUNTAG_TYPE4", 
    "AIM_GUNTAG_TYPE5", 
    "AIM_GUNTAG_TYPE6", 
    "AIM_GUNTAG_TYPE7", 
    "AIM_GUNTAG_TYPE8", 
    "AIM_GUNTAG_TYPE9", 
    "AIM_MIXING", 
    "AIM_MIXING_TYPE0", 
    "AIM_MIXING_TYPE1", 
    "AIM_MIXING_TYPE2", 
    "AIM_MIXING_TYPE3", 
    "AIM_MIXING_TYPE4", 
    "AIM_MIXING_TYPE5", 
    "AIM_MIXING_TYPE6", 
    "AIM_NET", 
    "AIM_NET_TYPE0", 
    "AIM_NET_TYPE1", 
    "AIM_NET_TYPE2", 
    "AIM_NET_TYPE3", 
    "AIM_RELOADER", 
    "AIM_RELOADERTIMER", 
    "AIM_SPG_AIMENTRANCEMODE", 
    "AIM_SPG_AIMENTRANCEMODE_LAST", 
    "AIM_SPG_AIMENTRANCEMODE_STRATEGIC", 
    "AIM_SPG_AIMENTRANCEMODE_TRAJECTORY", 
    "AIM_SPG_AUTOCHANGEAIMMODE", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_BODY", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_HEADER", 
    "AIM_SPG_SCROLLSMOOTHINGENABLED", 
    "AIM_SPG_SHOTSRESULTINDICATOR", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_BODY", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSCALEWIDGET", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_BODY", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSTRATEGICCAMMODE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_ALT", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_BASE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_BODY", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_HEADER", 
    "AIM_X2", 
    "AIM_ZOOMINDICATOR", 
    "ALTERNATIVEVOICES_LABELS", 
    "ALTERNATIVEVOICES_LABELS_VOICEBATTLE", 
    "APPLY_BUTTON", 
    "AUTODETECTBUTTON", 
    "AUTODETECTBUTTON_DESCRIPTION", 
    "BATTLECOMM_ENABLECOMMENDATIONS", 
    "BATTLECOMM_SHOWCALLOUTMESSAGES", 
    "BATTLECOMM_SHOWCOMMINPLAYERLIST", 
    "BATTLECOMM_SHOWLOCATIONMARKERS", 
    "BATTLECOMM_SHOWMARKERS", 
    "BATTLECOMM_SHOWSTICKYMARKERS", 
    "BORDERLESSSIZE", 
    "BORDERLESSSIZE_DESCRIPTION", 
    "CANCEL_BUTTON", 
    "CHAT_CENSORSHIPMESSAGES", 
    "CHAT_CHATCONTACTSLISTONLY", 
    "CHAT_DISABLEBATTLECHAT", 
    "CHAT_ENABLESTORECHANNELSWINDOWS", 
    "CHAT_ENABLESTOREMANAGEMENTWINDOWS", 
    "CHAT_INVITESFROMFRIENDSONLY", 
    "CHAT_RECEIVECLANINVITESNOTIFICATIONS", 
    "CHAT_RECEIVEFRIENDSHIPREQUEST", 
    "CHAT_RECEIVEINVITESINBATTLE", 
    "CHAT_REMOVESPAM", 
    "CHAT_SHOWDATEMESSAGE", 
    "CHAT_SHOWJOINLEAVEMESSAGES", 
    "CHAT_SHOWTIMEMESSAGE", 
    "COLORCORRECTION", 
    "COLORCORRECTIONBTN_LABEL", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_BRIGHTNESS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_CONTRAST", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_SATURATION", 
    "COLORSETTINGS_TAB_DEFAULT", 
    "COLORSETTINGS_TAB_FILTERS", 
    "COLORSETTINGS_TAB_FILTERS_INTENSITY", 
    "COLORSETTINGS_VIEW_AFTER", 
    "COLORSETTINGS_VIEW_BEFORE", 
    "COLORSETTINGS_VIEW_CLOSEBTN", 
    "COLORSETTINGS_VIEW_DESCRIPTION", 
    "COLORSETTINGS_VIEW_HEADER", 
    "COLORSETTINGS_VIEW_RESETBTN", 
    "COLORSETTINGS_VIEW_SUBTITLE", 
    "CURSORTITLE", 
    "CURSOR_ARCADETITLE", 
    "CURSOR_ARMORFLASHLIGHT", 
    "CURSOR_ARTYTITLE", 
    "CURSOR_CONTOURIMPENETRABLEZONE", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURLABEL", 
    "CURSOR_CONTOURPENETRABLEZONE", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURTITLE", 
    "CURSOR_CONTOUR_TYPE0", 
    "CURSOR_CONTOUR_TYPE0_TOOLTIP", 
    "CURSOR_CONTOUR_TYPE1", 
    "CURSOR_CONTOUR_TYPE1_TOOLTIP", 
    "CURSOR_OVERLAPCONTOUR", 
    "CURSOR_OVERLAPCONTOURLABEL", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_ATTENTION", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_BODY", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_HEADER", 
    "CURSOR_SERVERAIM", 
    "CURSOR_SNIPPERTITLE", 
    "CUSTOM_AA_MODE", 
    "CUSTOM_AA_MODE_DESCRIPTION", 
    "DEFAULTBTN", 
    "DEFAULTNAMEPREFIX", 
    "DRR_AUTOSCALER_ENABLED", 
    "DRR_AUTOSCALER_ENABLED_DESCRIPTION", 
    "DYNAMICCAMERA", 
    "DYNAMICFOV", 
    "DYNAMICFOV_DESCRIPTION", 
    "DYNAMICRENDERER", 
    "DYNAMICRENDERER_DESCRIPTION", 
    "EDGEDETECTAA", 
    "EFFECTS_QUALITY", 
    "EFFECTS_QUALITY_DESCRIPTION", 
    "FAR_PLANE", 
    "FAR_PLANE_DESCRIPTION", 
    "FEEDBACK", 
    "FEEDBACK_TAB_BATTLEBORDERMAP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ALLSITUATIONALPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ASSISTSTUN", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTURE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTUREDROP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYBURNING", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYCRITICALHIT", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTION", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTIONDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYHPDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYKILL", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYRAMATTACK", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYTRACKDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_EVENTNAME", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDCRITS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_SHOWINBATTLE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_VEHICLEINFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_WORLDCOLLISION", 
    "FEEDBACK_TAB_BATTLEEVENTS_INFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_BATTLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_CREWPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_INFORMATION", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_NEGATIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_POSITIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_VISIBLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BORDERMAP_HIDEBORDERWARNING", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALT", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYS", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYSHIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_DOTTED", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYPEBORDER_WALL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_ALLYLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKDAMAGECOUNTTF", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKEDLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_BLOCKEDVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_CRITLABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_CRITVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGELABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGEMODULE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_INDICATOR_DAMAGEVALUE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_ANIMATION", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_DAMAGE", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_DYNAMICINDICATOR", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_ITEMS_TANKNAME", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_ALL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_SHOWALLIES", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_SHOWCRITS", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_PRESETS_WITHOUTCRIT", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPELABEL", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPE_EXTENDED", 
    "FEEDBACK_TAB_DAMAGEINDICATOR_TYPE_STANDARD", 
    "FEEDBACK_TAB_DAMAGELOGPANEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_ASSISTSTUN", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DAMAGEASSIST", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DAMAGEDONE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILSLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_ALWAYS", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_BYALT", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_DETAILS_HIDE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONSLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONS_BOTTOM", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTPOSITIONS_TOPBOTTOM", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_BOTH", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_EVENTTYPESLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_NEGATIVE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_EVENTTYPES_POSITIVE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_NEGATIVE_VALUE4", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_POSITIVE_VALUE4", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SCREENALERT", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYASSIST", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYASSISTSTUN", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYBLOCK", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMARYDAMAGE", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_SUMMLABEL", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE1", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE2", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE3", 
    "FEEDBACK_TAB_DAMAGELOGPANEL_TOTAL_VALUE4", 
    "FEEDBACK_TAB_DETAILSINFOBLOCK", 
    "FEEDBACK_TAB_EVENTSINFO", 
    "FEEDBACK_TAB_QUESTSPROGRESS", 
    "FEEDBACK_TAB_QUESTSPROGRESS_BATTLESCORELABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_CONDITIONSLABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_ENABLETIERGROUPING", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPBAR", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPDIFFERENCE", 
    "FEEDBACK_TAB_QUESTSPROGRESS_SHOWHPVALUES", 
    "FEEDBACK_TAB_QUESTSPROGRESS_STANDARDCONDITIONS_SHOWALL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_STANDARDCONDITIONS_SHOWPROGRESS", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPELABEL", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_ALTERNATIVE", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_HIDDEN", 
    "FEEDBACK_TAB_QUESTSPROGRESS_TYPE_STANDARD", 
    "FEEDBACK_TAB_RIBBONS_ARMORVALUE", 
    "FEEDBACK_TAB_RIBBONS_ASSISTSPOTVALUE", 
    "FEEDBACK_TAB_RIBBONS_ASSISTSTUN", 
    "FEEDBACK_TAB_RIBBONS_ASSISTTRACKVALUE", 
    "FEEDBACK_TAB_RIBBONS_BURNVALUE", 
    "FEEDBACK_TAB_RIBBONS_CAPTUREVALUE", 
    "FEEDBACK_TAB_RIBBONS_CRITVALUE", 
    "FEEDBACK_TAB_RIBBONS_DAMAGEVALUE", 
    "FEEDBACK_TAB_RIBBONS_DEFENCEVALUE", 
    "FEEDBACK_TAB_RIBBONS_RAMVALUE", 
    "FEEDBACK_TAB_RIBBONS_VISIBLEITEMSCOUNT", 
    "FLORA_QUALITY", 
    "FLORA_QUALITY_DESCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.getGraphicsSettingsOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.sounds_acoustictype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.sounds_physicsquality_options

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.sounds_sounddevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS_DIALOGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONTROLS_WRONG_NOTIFICATION", 
    "LIMITED_UI_OFF_NOTIFICATION", 
    "MINIMAP_ALPHA_NOTIFICATION", 
    "SOUND_MODE_INVALID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS_GROUP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AIM_SETTINGS", 
    "CONTROLS_SETTINGS", 
    "FEEDBACK_SETTINGS", 
    "GAME_SETTINGS", 
    "GRAPHICS_SETTINGS", 
    "MARKERS_SETTINGS", 
    "SOUND_SETTINGS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SettingsParams__settingsDiffPreprocessing", 
    "apply", 
    "getAimSettings", 
    "getApplyMethod", 
    "getBattleBorderMapSettings", 
    "getBattleEventsSettings", 
    "getControlsSettings", 
    "getDamageIndicatorSettings", 
    "getDamageLogSettings", 
    "getFeedbackSettings", 
    "getGameSettings", 
    "getGraphicsSettings", 
    "getMarkersSettings", 
    "getMonitorSettings", 
    "getQuestsProgressAndScorePanelSettings", 
    "getSituationalPerksSettings", 
    "getSoundSettings", 
    "lobbyContext", 
    "preview", 
    "revert", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams._SettingsParams__settingsDiffPreprocessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, restartApproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getAimSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getBattleBorderMapSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getBattleEventsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getControlsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getDamageIndicatorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getDamageLogSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getFeedbackSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getGameSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getGraphicsSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getMarkersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getMonitorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getQuestsProgressAndScorePanelSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getSituationalPerksSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getSoundSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.preview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_SettingsWindow__apply", 
    "_SettingsWindow__applyLimitedUISetting", 
    "_SettingsWindow__commitSettings", 
    "_SettingsWindow__getSettings", 
    "_SettingsWindow__getSettingsParam", 
    "_SettingsWindow__isGraphicsPresetApplied", 
    "_SettingsWindow__onServerSettingChanged", 
    "_SettingsWindow__onSettingsChanged", 
    "_SettingsWindow__refreshSettings", 
    "_SettingsWindow__restartGame", 
    "_SettingsWindow__setColorGradingTechnique", 
    "_SettingsWindow__setLimitedUISettingVisibility", 
    "_SettingsWindow__setPhysicsSoundVisibility", 
    "_SettingsWindow__updateInterfaceScale", 
    "_SettingsWindow__updateNewSettingsCounters", 
    "_applySettings", 
    "_dispose", 
    "_populate", 
    "_update", 
    "altBulbPreview", 
    "altVoicesPreview", 
    "anonymizerController", 
    "applySettings", 
    "artyBulbPreview", 
    "autodetectAcousticType", 
    "autodetectPhysicsSoundQuality", 
    "autodetectQuality", 
    "bwProto", 
    "canSelectAcousticType", 
    "canSelectPhysicsSoundQuality", 
    "isSoundModeValid", 
    "limitedUIController", 
    "lobbyContext", 
    "onCounterTargetVisited", 
    "onRecreateDevice", 
    "onSettingsChange", 
    "onTabSelected", 
    "onWindowClose", 
    "openColorSettings", 
    "openGammaWizard", 
    "restartNewbieBattleHints", 
    "settingsCore", 
    "showWarningDialog", 
    "startVOIPTest", 
    "stopAltBulbPreview", 
    "stopArtyBulbPreview", 
    "stopVoicesPreview", 
    "updateCaptureDevices"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__apply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__applyLimitedUISetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__commitSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__getSettingsParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__isGraphicsPresetApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__refreshSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__restartGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__setColorGradingTechnique

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__updateInterfaceScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__updateNewSettingsCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.altBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sampleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.altVoicesPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.artyBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sampleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.autodetectAcousticType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.autodetectPhysicsSoundQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.autodetectQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.canSelectAcousticType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.canSelectPhysicsSoundQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.isSoundModeValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onCounterTargetVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName, subTabName, controlsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.openColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.openGammaWizard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.restartNewbieBattleHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.showWarningDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.startVOIPTest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVoiceTestStarted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.stopAltBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.stopArtyBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.stopVoicesPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.updateCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "altBulbPreview", 
    "altVoicesPreview", 
    "applySettings", 
    "artyBulbPreview", 
    "as_ConfirmationOfApplicationS", 
    "as_confirmWarningDialogS", 
    "as_disableControlS", 
    "as_isPresetAppliedS", 
    "as_onPhysicsSoundQualityApplyS", 
    "as_onSoundSpeakersPresetApplyS", 
    "as_openTabS", 
    "as_setCaptureDevicesS", 
    "as_setColorGradingTechniqueS", 
    "as_setCountersDataS", 
    "as_setDataS", 
    "as_setDisabledTabsOverlayS", 
    "as_setFeedbackDataProviderS", 
    "as_setGraphicsPresetS", 
    "as_showLimitedUISettingS", 
    "as_showPhysicsSoundSettingsS", 
    "as_updateVideoSettingsS", 
    "autodetectAcousticType", 
    "autodetectPhysicsSoundQuality", 
    "autodetectQuality", 
    "canSelectAcousticType", 
    "canSelectPhysicsSoundQuality", 
    "isSoundModeValid", 
    "onCounterTargetVisited", 
    "onSettingsChange", 
    "onTabSelected", 
    "openColorSettings", 
    "openGammaWizard", 
    "restartNewbieBattleHints", 
    "showWarningDialog", 
    "startVOIPTest", 
    "updateCaptureDevices"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.altBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sampleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.artyBulbPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sampleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_confirmWarningDialogS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOk, dialogID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_onPhysicsSoundQualityApplyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isApply)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_onSoundSpeakersPresetApplyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isApply)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_openTabS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setColorGradingTechniqueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setCountersDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countersData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setDisabledTabsOverlayS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndexes, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setFeedbackDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setGraphicsPresetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_showLimitedUISettingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.autodetectAcousticType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.autodetectPhysicsSoundQuality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.canSelectAcousticType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.isSoundModeValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.onCounterTargetVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewId, subViewId, controlsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controlID, controlVal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.onTabSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.showWarningDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dialogID, settings, isCloseWnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.startVOIPTest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVoiceTestStarted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.updateCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._g_lastTabIdx

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._getLastTabIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.invalidateSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName, subTabName, controlIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS_GROUP - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LuiRuleTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.APPLY_METHOD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> VOIP (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger.finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger.tooltipMgr (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger._onShowTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsTooltipsUILogger._onHideTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.sounds_sounddevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.getGraphicsSettingsOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.sounds_physicsquality_options (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS.sounds_acoustictype (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogScreenParent - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogScreenParent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogScreenParent._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SETTINGS_DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__applyLimitedUISetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.showWarningDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.altBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.autodetectAcousticType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.startVOIPTest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.openGammaWizard (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.stopArtyBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__setColorGradingTechnique (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.stopVoicesPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.updateCaptureDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.stopAltBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__commitSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onCounterTargetVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.artyBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.canSelectAcousticType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.isSoundModeValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__isGraphicsPresetApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__updateNewSettingsCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.altVoicesPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__restartGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__getSettingsParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__refreshSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.canSelectPhysicsSoundQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__updateInterfaceScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.restartNewbieBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.autodetectQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.openColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.autodetectPhysicsSoundQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindow.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogItem - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogItem._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> Sound (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.resetHistory (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.INewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.LimitedUILogger.handleClickOnce (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> WGC (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams._SettingsParams__settingsDiffPreprocessing (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getGraphicsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getQuestsProgressAndScorePanelSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getControlsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getDamageLogSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getSoundSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getAimSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getDamageIndicatorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getMarkersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.revert (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getBattleEventsSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getMonitorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getFeedbackSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getSituationalPerksSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.preview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getGameSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsParams.getBattleBorderMapSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> helpers.server_settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> gui.shared.utils.graphics (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger.onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.NewbieHintsSettingsUILogger.resetButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.startVOIPTest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_onPhysicsSoundQualityApplyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.onSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.altBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.autodetectAcousticType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_onSoundSpeakersPresetApplyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setGraphicsPresetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_openTabS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.updateCaptureDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.isSoundModeValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_showLimitedUISettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setDisabledTabsOverlayS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.onCounterTargetVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.artyBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.canSelectAcousticType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.autodetectPhysicsSoundQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.showWarningDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setCountersDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setFeedbackDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_confirmWarningDialogS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setColorGradingTechniqueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.altVoicesPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.restartNewbieBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_isPresetAppliedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_disableControlS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.canSelectPhysicsSoundQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_ConfirmationOfApplicationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.openColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.autodetectQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_updateVideoSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_showPhysicsSoundSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.as_setCaptureDevicesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SettingsWindowMeta.openGammaWizard (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.settings.SettingsWindow.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)