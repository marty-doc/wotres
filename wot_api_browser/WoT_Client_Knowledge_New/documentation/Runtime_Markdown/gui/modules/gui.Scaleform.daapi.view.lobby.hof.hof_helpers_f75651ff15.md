# gui.Scaleform.daapi.view.lobby.hof.hof_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hof.hof_helpers
- **Objects:** 114
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hof/hof_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "DialogsInterface", 
    "GUI_SETTINGS", 
    "ILobbyContext", 
    "Keys", 
    "NEW_ACHIEVEMENTS_BUTTONS_IDS", 
    "NEW_HOF_BUTTONS_IDS", 
    "NEW_HOF_COUNTER", 
    "PROFILE_CONSTANTS", 
    "_calculateCounters", 
    "_getHofUrl", 
    "_getSettingsFromStorage", 
    "_logger", 
    "_setSettingsToStorage", 
    "absolute_import", 
    "dependency", 
    "getAchievementsTabCounter", 
    "getHofAchievementsRatingUrl", 
    "getHofAchievementsStatisticUrl", 
    "getHofDisabledKeys", 
    "getHofRatingUrlForVehicle", 
    "getHofTabCounter", 
    "getHofVehiclesRatingUrl", 
    "getHofVehiclesStatisticUrl", 
    "getTabCounter", 
    "isHofButtonNew", 
    "isHofEnabled", 
    "logging", 
    "onServerSettingsChange", 
    "setHofButtonOld", 
    "showDisabledDialog"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.NEW_HOF_COUNTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newHofCounter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.PROFILE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HOF_ACHIEVEMENTS_BUTTON", 
    "HOF_RESULTS_EXCLUSION", 
    "HOF_RESULTS_HIDE", 
    "HOF_RESULTS_INCLUSION", 
    "HOF_RESULTS_SHOW", 
    "HOF_SPECIAL_CASES", 
    "HOF_VEHICLES_BUTTON", 
    "HOF_VIEW_RATING_BUTTON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers._calculateCounters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ids)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers._getHofUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers._getSettingsFromStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers._logger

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

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers._setSettingsToStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getAchievementsTabCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofAchievementsRatingUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofAchievementsStatisticUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofDisabledKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofRatingUrlForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofTabCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofVehiclesRatingUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getHofVehiclesStatisticUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.getTabCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.isHofButtonNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (buttonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.isHofEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.onServerSettingsChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (browserView, diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.setHofButtonOld

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (buttonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hof.hof_helpers.showDisabledDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hof.hof_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hof.hof_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers.PROFILE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hof.hof_helpers - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)