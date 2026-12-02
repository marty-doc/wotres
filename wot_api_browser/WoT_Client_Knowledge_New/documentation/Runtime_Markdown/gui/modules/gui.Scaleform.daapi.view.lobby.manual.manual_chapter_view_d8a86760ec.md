# gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view
- **Objects:** 113
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/manual/manual_chapter_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "IMapsTrainingController", 
    "ManualChapterView", 
    "ManualChapterViewMeta", 
    "ManualPageTypes", 
    "ManualViewBase", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "sound_web_api", 
    "ui_web_api", 
    "webApiCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "getConfig", 
    "getPageCtx", 
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle", 
    "isMapsTrainingEnabled", 
    "isMapsTrainingPrbActive", 
    "isValid", 
    "onEnter", 
    "onExit", 
    "onUpdated", 
    "preferences", 
    "requestInitialDataFromServer", 
    "reset", 
    "selectMapsTrainingMode", 
    "selectRandomMode", 
    "setExitSoundState", 
    "setSelectedMap", 
    "setSelectedTeam", 
    "setSelectedVehicle", 
    "showMapsTrainingQueue", 
    "updateSelectedVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.isMapsTrainingEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.isMapsTrainingPrbActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.isValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.onEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.preferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.requestInitialDataFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.selectMapsTrainingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setExitSoundState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.showMapsTrainingQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.updateSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BC_GUIDE_ELEMENT_BUTTON_SOUND_ID", 
    "BC_HANGAR_GUIDE_CARD_SWIPE_SOUND_ID", 
    "_populate", 
    "buttonHighlighted", 
    "closeView", 
    "getUnreadPages", 
    "mapsTrainingController", 
    "markChapterPagesAsRead", 
    "markPageAsRead", 
    "onPageChanged", 
    "onPreviewClicked", 
    "openVideo", 
    "pageButtonClicked", 
    "setData", 
    "updatePaginator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase", 
    "gui.Scaleform.daapi.view.meta.ManualChapterViewMeta.ManualChapterViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.buttonHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.getUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.markChapterPagesAsRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterUIData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.markPageAsRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.onPageChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.onPreviewClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, videoUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.openVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.pageButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterIndex, pageIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.updatePaginator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setPagesS", 
    "as_showPageS", 
    "buttonHighlighted", 
    "closeView", 
    "onPageChanged", 
    "onPreviewClicked", 
    "pageButtonClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.as_setPagesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.as_showPageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.buttonHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.onPageChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.onPreviewClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, videoUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.pageButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualPageTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HINTS_PAGE", 
    "MAPS_TRAINING_PAGE", 
    "VIDEO_PAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BC_HANGAR_MUSIC_GUIDE_ENTER_SOUND_ID", 
    "BC_HANGAR_MUSIC_GUIDE_EXIT_SOUND_ID", 
    "SOUND_SPACE", 
    "SOUND_STATE_PLACE", 
    "STATE_PLACE_GARAGE", 
    "STATE_PLACE_MENU_GUIDE", 
    "_COMMON_SOUND_SPACE", 
    "_ManualViewBase__onServerSettingChanged", 
    "_close", 
    "closeView", 
    "lobbyContext", 
    "manualController"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase._ManualViewBase__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase._close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view._logger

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

### gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.webApiCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*apiProviders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view - **IMPORTS** -> web.web_client_api.ui (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.isMapsTrainingPrbActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.selectMapsTrainingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.showMapsTrainingQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.isValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getSelectedTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.isMapsTrainingEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.requestInitialDataFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setExitSoundState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.preferences (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.onExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.onEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.selectRandomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.setSelectedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.getPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.IMapsTrainingController.updateSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualPageTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view - **IMPORTS** -> web.web_client_api.sound (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.onPreviewClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.pageButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.onPageChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.as_showPageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.as_setPagesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterViewMeta.buttonHighlighted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase._ManualViewBase__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualViewBase._close (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.manual.manual_view_base.ManualViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ManualChapterViewMeta.ManualChapterViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.updatePaginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.onPreviewClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.getUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.openVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.markPageAsRead (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.pageButtonClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.onPageChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.markChapterPagesAsRead (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.buttonHighlighted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.manual.manual_chapter_view.ManualChapterView.setData (Runtime class dictionary)