# gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow
- **Objects:** 279
- **Updated:** 2026-12-02 11:01:42

## Objects

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/BattleSessionWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AccountSettings", 
    "AssignLegacyCtx", 
    "BattleSessionSetPlayerStateCtx", 
    "BattleSessionWindow", 
    "BattleSessionWindowMeta", 
    "BigWorld", 
    "CLAN_PREBATTLE_SORTING_KEY", 
    "EVENT_BUS_SCOPE", 
    "IWebController", 
    "KickPlayerCtx", 
    "MENU", 
    "OBSERVERS_BONUS_TYPES", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "PREBATTLE_PLAYERS_SORT_TYPES", 
    "PREBATTLE_PROPERTY_NAME", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SYSTEM_MESSAGES", 
    "SystemMessages", 
    "TOOLTIPS", 
    "_R_SORT", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "constants", 
    "dependency", 
    "events", 
    "formatters", 
    "functions", 
    "functools", 
    "getAccountDatabaseID", 
    "getPlayerID", 
    "i18n", 
    "logging", 
    "makeHtmlString", 
    "nations", 
    "prb_getters", 
    "safeCancelCallback", 
    "text_styles", 
    "time_utils", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AssignLegacyCtx__errorString", 
    "_AssignLegacyCtx__pID", 
    "_AssignLegacyCtx__roster", 
    "getLastErrorString", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster", 
    "onResponseReceived", 
    "setErrorString"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "NATION_ICON_PATH", 
    "START_TIME_SYNC_PERIOD", 
    "_BattleSessionWindow__SORTINGS_AND_KEYS", 
    "_BattleSessionWindow__cancelTimerCallback", 
    "_BattleSessionWindow__checkObserversCondition", 
    "_BattleSessionWindow__checkPlayersCondition", 
    "_BattleSessionWindow__clearSyncStartTimeCallback", 
    "_BattleSessionWindow__compareVehicleLimits", 
    "_BattleSessionWindow__doRequestToAssignMember", 
    "_BattleSessionWindow__doRequestToUnassignMember", 
    "_BattleSessionWindow__getPlayersMaxCount", 
    "_BattleSessionWindow__getUnassignedPlayerByAccID", 
    "_BattleSessionWindow__getWinnerIfDraw", 
    "_BattleSessionWindow__handleBSWindowHide", 
    "_BattleSessionWindow__handleSetPrebattleCoolDown", 
    "_BattleSessionWindow__isCurrentPlayerInAssigned", 
    "_BattleSessionWindow__makeMinMaxString", 
    "_BattleSessionWindow__setSorting", 
    "_BattleSessionWindow__setStaticData", 
    "_BattleSessionWindow__showAttackDirection", 
    "_BattleSessionWindow__showTimer", 
    "_BattleSessionWindow__syncStartTime", 
    "_BattleSessionWindow__updateCommonRequirements", 
    "_BattleSessionWindow__updateLimits", 
    "_BattleSessionWindow__webCtrl", 
    "_dispose", 
    "_getPlayerTeam", 
    "_handleCurrentVehicleChanged", 
    "_makeAccountsData", 
    "_populate", 
    "_setRosterList", 
    "_showActionErrorMessage", 
    "canKickPlayer", 
    "canMoveToAssigned", 
    "canMoveToUnassigned", 
    "canSendInvite", 
    "isLeaveBtnEnabled", 
    "isPlayerReady", 
    "isReadyBtnEnabled", 
    "onCantMoveS", 
    "onPlayerStateChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived", 
    "requestToAssignMember", 
    "requestToKickPlayer", 
    "requestToLeave", 
    "requestToReady", 
    "requestToUnassignMember", 
    "setSelectedFilter", 
    "startListening", 
    "stopListening", 
    "updateReadyBtnState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__cancelTimerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkObserversCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkPlayersCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__clearSyncStartTimeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__compareVehicleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToAssignMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToUnassignMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getPlayersMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getUnassignedPlayerByAccID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getWinnerIfDraw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleBSWindowHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__isCurrentPlayerInAssigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__makeMinMaxString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setStaticData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showAttackDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__syncStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateCommonRequirements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLimits, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._handleCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._makeAccountsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._setRosterList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._showActionErrorMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canKickPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToAssigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToUnassigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isLeaveBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isReadyBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onCantMoveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToAssignMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToKickPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToUnassignMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.setSelectedFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.updateReadyBtnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "as_setClassesLimitsS", 
    "as_setCommonLimitsS", 
    "as_setFiltersS", 
    "as_setInfoS", 
    "as_setNationsLimitsS", 
    "as_setPlayersCountTextS", 
    "as_setStartTimeS", 
    "as_setTotalPlayersCountS", 
    "as_setWinnerIfDrawS", 
    "canMoveToAssigned", 
    "canMoveToUnassigned", 
    "onCantMoveS", 
    "requestToAssignMember", 
    "requestToUnassignMember", 
    "setSelectedFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setClassesLimitsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleLevels, classesLimitsAreIdentical)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setCommonLimitsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamLevel, maxPlayers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setFiltersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, selectedIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTurnamentBattle, wins, map, firstTeam, secondTeam, count, description, comment, unitLetter, vehicleLevel, teamIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setNationsLimitsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setPlayersCountTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playersCountText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setStartTimeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setTotalPlayersCountS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setWinnerIfDrawS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToAssigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToUnassigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.onCantMoveS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToAssignMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToUnassignMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.setSelectedFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.CLAN_PREBATTLE_SORTING_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ClanPrebattleSortingKey

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerCtx__pID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PLAYERS_SORT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BY_PLAYER_NAME", 
    "BY_STATE", 
    "BY_VEHICLE", 
    "OBSERVERS_TO_BOTTOM", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PROPERTY_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TEAMS_POSITIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.inVehClassLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, search)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_SETTING_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.R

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow._R_SORT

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow._logger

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

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.getPlayerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PROPERTY_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AssignLegacyCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_PLAYERS_SORT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.KickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.shared.utils.functions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleSessionWindowMeta.BattleSessionWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onCantMoveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkPlayersCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isReadyBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__checkObserversCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isLeaveBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showAttackDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__isCurrentPlayerInAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__cancelTimerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._setRosterList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__doRequestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__makeMinMaxString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__syncStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getWinnerIfDraw (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__getUnassignedPlayerByAccID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateCommonRequirements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__updateLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__handleBSWindowHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__clearSyncStartTimeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.updateReadyBtnState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToUnassigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__setStaticData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.requestToLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__compareVehicleLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.setSelectedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow._BattleSessionWindow__showTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindow.canMoveToAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionSetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setPlayersCountTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.onCantMoveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setNationsLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setCommonLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setWinnerIfDrawS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToUnassigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setStartTimeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.setSelectedFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToUnassignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setFiltersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.requestToAssignMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setTotalPlayersCountS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.canMoveToAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.BattleSessionWindowMeta.as_setClassesLimitsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.PREBATTLE_SETTING_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.BattleSessionWindow - **IMPORTS** -> gui.prb_control.formatters (Runtime module namespace reference)