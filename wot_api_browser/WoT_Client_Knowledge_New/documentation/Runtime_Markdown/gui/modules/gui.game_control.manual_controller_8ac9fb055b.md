# gui.game_control.manual_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.game_control.manual_controller
- **Objects:** 174
- **Updated:** 2026-12-02 11:05:23

## Objects

### gui.game_control.manual_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/manual_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AccountSettings", 
    "EVENT_BUS_SCOPE", 
    "ILobbyContext", 
    "IManualController", 
    "LOBBY_MENU_MANUAL_TRIGGER_SHOWN", 
    "LobbyStateMachine", 
    "ManualChapterState", 
    "ManualController", 
    "ManualPageTypes", 
    "ManualState", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "logging", 
    "manual_xml_data_reader", 
    "sf_lobby"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.manual_controller.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.game_control.manual_controller.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.game_control.manual_controller.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.manual_controller.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### gui.game_control.manual_controller.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.manual_controller.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.manual_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.manual_controller.IManualController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.IManualController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.IManualController.getNewContentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.IManualController.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.IManualController.isActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.IManualController.pageFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.IManualController.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.IManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LOBBY_MENU_MANUAL_TRIGGER_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lobby_menu_manual_trigger_shown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_LobbyStateMachine__findPreviousVisibleState", 
    "_LobbyStateMachine__findRelevantTransition", 
    "_LobbyStateMachine__getBackNavigationTargetAndParams", 
    "_LobbyStateMachine__sortNavigationQueue", 
    "_LobbyStateMachine__updateVisibleRoute", 
    "_Node__counter", 
    "_getListeners", 
    "_process", 
    "addHistoryRemovableStateSelector", 
    "addNavigationTransitionFromParent", 
    "addState", 
    "addStateConfigurator", 
    "addTransitionConfigurator", 
    "backNavigationDescription", 
    "configure", 
    "findOwningSubtree", 
    "getEmptyStateInSubtreeOf", 
    "getNonEmptyEnteredStates", 
    "getRelatedView", 
    "getStateByCls", 
    "getStateByID", 
    "getStateByViewKey", 
    "getStateFromView", 
    "getUntrackedStateFor", 
    "post", 
    "removeSubtreePrefix", 
    "start", 
    "stop", 
    "visibleRouteInfo", 
    "visibleState"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findRelevantTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.manual_controller.LobbyStateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.manual_controller.LobbyStateMachine.addHistoryRemovableStateSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.addNavigationTransitionFromParent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.addStateConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.LobbyStateMachine.addTransitionConfigurator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.LobbyStateMachine.backNavigationDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.game_control.manual_controller.LobbyStateMachine.findOwningSubtree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getEmptyStateInSubtreeOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getNonEmptyEnteredStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getRelatedView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getStateByCls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getStateByViewKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getStateFromView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.getUntrackedStateFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### gui.game_control.manual_controller.LobbyStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.removeSubtreePrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.visibleRouteInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.LobbyStateMachine.visibleState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.LobbyStateMachine"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "goTo", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualChapterState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualChapterState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_ManualController__countNewContent", 
    "_ManualController__getChapters", 
    "_ManualController__initChaptersSettings", 
    "_ManualController__onAccountBecomePlayer", 
    "_ManualController__onChapterClosed", 
    "app", 
    "clear", 
    "collectUnreadPages", 
    "fini", 
    "getChapterUIData", 
    "getChapterView", 
    "getChaptersUIData", 
    "getDescrLabelBackBtn", 
    "getNewContentCount", 
    "getView", 
    "init", 
    "isActivated", 
    "isChapterViewOnScreen", 
    "lobbyContext", 
    "pageFilter", 
    "show", 
    "showChapterView"
  ], 
  "bases": [
    "skeletons.gui.game_control.IManualController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController._ManualController__countNewContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController._ManualController__getChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController._ManualController__initChaptersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_control.manual_controller.ManualController._ManualController__onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController._ManualController__onChapterClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.collectUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.getChapterUIData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.getChapterView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.getChaptersUIData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.getDescrLabelBackBtn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.getNewContentCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.isActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.isChapterViewOnScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

### gui.game_control.manual_controller.ManualController.pageFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pageType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualController.showChapterView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualPageTypes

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "compareParams", 
    "getNavigationDescription", 
    "goTo", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.ManualState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.manual_controller.ManualState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.game_control.manual_controller.g_playerEvents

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### gui.game_control.manual_controller.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.game_control.manual_controller.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- gui.game_control.manual_controller.IManualController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.manual_controller.IManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.IManualController.getView (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.IManualController.getNewContentCount (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.IManualController.isActivated (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.IManualController.show (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.IManualController.clear (Runtime class dictionary)
- gui.game_control.manual_controller.IManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.IManualController.pageFilter (Runtime class dictionary)
- gui.game_control.manual_controller - **IMPORTS** -> gui.doc_loaders.manual_xml_data_reader (Runtime module namespace reference)
- gui.game_control.manual_controller.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.game_control.manual_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.manual_controller.ManualPageTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.LobbyStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_control.manual_controller.LobbyStateMachine - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__getBackNavigationTargetAndParams (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._getListeners (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.addNavigationTransitionFromParent (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.configure (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getNonEmptyEnteredStates (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.findOwningSubtree (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getStateFromView (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__sortNavigationQueue (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.stop (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.removeSubtreePrefix (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findPreviousVisibleState (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.game_control.manual_controller.LobbyStateMachine.visibleState (Runtime property descriptor)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._process (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getStateByViewKey (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getRelatedView (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__updateVisibleRoute (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.post (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.game_control.manual_controller.LobbyStateMachine.visibleRouteInfo (Runtime property descriptor)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.addHistoryRemovableStateSelector (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getStateByCls (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_PROPERTY** -> gui.game_control.manual_controller.LobbyStateMachine.backNavigationDescription (Runtime property descriptor)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getStateByID (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.addState (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.start (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getEmptyStateInSubtreeOf (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine._LobbyStateMachine__findRelevantTransition (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.getUntrackedStateFor (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.addStateConfigurator (Runtime class dictionary)
- gui.game_control.manual_controller.LobbyStateMachine - **DECLARES_METHOD** -> gui.game_control.manual_controller.LobbyStateMachine.addTransitionConfigurator (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.game_control.manual_controller.ManualState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualState.compareParams (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualState.goTo (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualState.getNavigationDescription (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualState._getViewLoadCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualState.registerTransitions (Runtime class dictionary)
- gui.game_control.manual_controller.ManualState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualState._PARENT_CLS (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState.goTo (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState.getNavigationDescription (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState.serializeParams (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState._getViewLoadCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState.registerTransitions (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState._PARENT_CLS (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState._onExited (Runtime class dictionary)
- gui.game_control.manual_controller.ManualChapterState - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualChapterState._onEntered (Runtime class dictionary)
- gui.game_control.manual_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.manual_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.manual_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.manual_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.manual_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.manual_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **INHERITS** -> skeletons.gui.game_control.IManualController (Runtime class __bases__)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.getView (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.getNewContentCount (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.isActivated (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.show (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_PROPERTY** -> gui.game_control.manual_controller.ManualController.app (Runtime property descriptor)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.getChapterView (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController._ManualController__onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.fini (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.clear (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.getChapterUIData (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController._ManualController__initChaptersSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.pageFilter (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController._ManualController__onChapterClosed (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.showChapterView (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController._ManualController__getChapters (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.getChaptersUIData (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.init (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.collectUnreadPages (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.getDescrLabelBackBtn (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController._ManualController__countNewContent (Runtime class dictionary)
- gui.game_control.manual_controller.ManualController - **DECLARES_METHOD** -> gui.game_control.manual_controller.ManualController.isChapterViewOnScreen (Runtime class dictionary)
- gui.game_control.manual_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.manual_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.manual_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.manual_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.manual_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.manual_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)