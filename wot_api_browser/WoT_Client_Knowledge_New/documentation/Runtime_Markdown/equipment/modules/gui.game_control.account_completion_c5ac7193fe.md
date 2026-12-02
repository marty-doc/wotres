# gui.game_control.account_completion

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.account_completion
- **Objects:** 257
- **Updated:** 2026-12-02 11:05:10

## Objects

### gui.game_control.account_completion

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/account_completion.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "CONTENT_WAITING", 
    "DemoAccCompletionController", 
    "IConnectionManager", 
    "IDemoAccCompletionController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "ILoginManager", 
    "IOverlayController", 
    "ISettingsCore", 
    "ISteamCompletionController", 
    "IWGNPSteamAccRequestController", 
    "SHOW_DEMO_ACC_REGISTRATION", 
    "StatusTypes", 
    "SteamAccEmailStatus", 
    "SteamCompletionController", 
    "UI_STORAGE_KEYS", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_playerEvents", 
    "lockNotificationManager", 
    "showSteamAddEmailOverlay", 
    "showSteamConfirmEmailOverlay", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.game_control.account_completion.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.game_control.account_completion.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.game_control.account_completion.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.game_control.account_completion.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.CONTENT_WAITING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

loadContent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.DemoAccCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClientUpdate", 
    "fini", 
    "init", 
    "isDemoAccount", 
    "isDemoAccountOnce", 
    "isInDemoAccRegistration", 
    "onDisconnected"
  ], 
  "bases": [
    "skeletons.gui.game_control.IDemoAccCompletionController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController._onClientUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController.isDemoAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController.isDemoAccountOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController.isInDemoAccRegistration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.DemoAccCompletionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.DemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.game_control.account_completion.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.account_completion.IDemoAccCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isDemoAccount", 
    "isDemoAccountOnce", 
    "isInDemoAccRegistration"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IDemoAccCompletionController.isDemoAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IDemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IDemoAccCompletionController.isDemoAccountOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IDemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IDemoAccCompletionController.isInDemoAccRegistration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.account_completion.IDemoAccCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.game_control.account_completion.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.account_completion.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.game_control.account_completion.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.game_control.account_completion.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.game_control.account_completion.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.game_control.account_completion.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage

### gui.game_control.account_completion.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.account_completion.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.account_completion.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.account_completion.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.account_completion.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.account_completion.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.account_completion.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.game_control.account_completion.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.account_completion.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.account_completion.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.account_completion.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ILoginManager"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.IOverlayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IOverlayController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IOverlayController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IOverlayController.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IOverlayController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IOverlayController.waitShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IOverlayController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.ISettingsCore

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.account_completion.ISteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.ISteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.ISteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.account_completion.ISteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.ISteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.ISteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.IWGNPSteamAccRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addEmail", 
    "confirmEmail", 
    "emailAddedTime", 
    "getEmailStatus", 
    "statusEvents"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.account_completion.IWGNPSteamAccRequestController.addEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.account_completion.IWGNPSteamAccRequestController.confirmEmail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.account_completion.IWGNPSteamAccRequestController.emailAddedTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.account_completion.IWGNPSteamAccRequestController.getEmailStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.account_completion.IWGNPSteamAccRequestController.statusEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.IWGNPSteamAccRequestController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.game_control.account_completion.SHOW_DEMO_ACC_REGISTRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

showDemoAccRegistration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.StatusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.StatusTypes._member_type_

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
  "owner_class": "gui.game_control.account_completion.StatusTypes"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.account_completion.SteamAccEmailStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "email"
  ], 
  "bases": [
    "gui.platform.base.statuses.status.Status"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.SteamAccEmailStatus.email

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.SteamAccEmailStatus"
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.SteamCompletionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_SteamCompletionController__canSteamShadeShow", 
    "_SteamCompletionController__clear", 
    "_SteamCompletionController__connectionManager", 
    "_SteamCompletionController__onSpaceCreate", 
    "_SteamCompletionController__settingsCore", 
    "_SteamCompletionController__subscribe", 
    "_SteamCompletionController__unsubscribe", 
    "_hangarSpace", 
    "_itemsCache", 
    "_lobbyContext", 
    "_loginManager", 
    "_overlayController", 
    "_wgnpSteamAccCtrl", 
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISteamCompletionController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__canSteamShadeShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__onSpaceCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.game_control.account_completion.SteamCompletionController.isAddEmailOverlayShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.isConfirmEmailOverlayAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.isLockNotificationManagerNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.game_control.account_completion.SteamCompletionController.isSteamAccount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.setAddEmailOverlayShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.SteamCompletionController.setConfirmEmailOverlayAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.account_completion.SteamCompletionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.account_completion.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.account_completion.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.account_completion.showSteamAddEmailOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.showSteamConfirmEmailOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.account_completion.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.account_completion.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.account_completion.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.writePreferences (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ILoginManager.servers (Runtime property descriptor)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.fini (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.init (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.stopWgc (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.getPreference (Runtime class dictionary)
- gui.game_control.account_completion.ILoginManager - **DECLARES_METHOD** -> gui.game_control.account_completion.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **INHERITS** -> skeletons.gui.game_control.ISteamCompletionController (Runtime class __bases__)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController.onDisconnected (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.SteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController.onLobbyInited (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__onSpaceCreate (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.SteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__subscribe (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__clear (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__canSteamShadeShow (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.SteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.SteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.game_control.account_completion.SteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.SteamCompletionController._SteamCompletionController__unsubscribe (Runtime class dictionary)
- gui.game_control.account_completion.ISteamCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.account_completion.ISteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.game_control.account_completion.ISteamCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.game_control.account_completion.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.game_control.account_completion.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.game_control.account_completion.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.game_control.account_completion.ISteamCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.game_control.account_completion.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.account_completion.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.account_completion.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.account_completion.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IItemsCache.items (Runtime property descriptor)
- gui.game_control.account_completion.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.account_completion.IItemsCache - **DECLARES_METHOD** -> gui.game_control.account_completion.IItemsCache.update (Runtime class dictionary)
- gui.game_control.account_completion.IItemsCache - **DECLARES_METHOD** -> gui.game_control.account_completion.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.account_completion.IItemsCache - **DECLARES_METHOD** -> gui.game_control.account_completion.IItemsCache.init (Runtime class dictionary)
- gui.game_control.account_completion.IItemsCache - **DECLARES_METHOD** -> gui.game_control.account_completion.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.account_completion.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.account_completion.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.account_completion.IDemoAccCompletionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.account_completion.IDemoAccCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IDemoAccCompletionController.isDemoAccount (Runtime property descriptor)
- gui.game_control.account_completion.IDemoAccCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IDemoAccCompletionController.isDemoAccountOnce (Runtime property descriptor)
- gui.game_control.account_completion.IDemoAccCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IDemoAccCompletionController.isInDemoAccRegistration (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.account_completion.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.account_completion.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.account_completion.IOverlayController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.account_completion.IOverlayController - **DECLARES_METHOD** -> gui.game_control.account_completion.IOverlayController.waitShow (Runtime class dictionary)
- gui.game_control.account_completion.IOverlayController - **DECLARES_METHOD** -> gui.game_control.account_completion.IOverlayController.setOverlayState (Runtime class dictionary)
- gui.game_control.account_completion.IOverlayController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IOverlayController.isActive (Runtime property descriptor)
- gui.game_control.account_completion.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.account_completion.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.account_completion.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.account_completion.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.account_completion.IWGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.game_control.account_completion.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- gui.game_control.account_completion.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.game_control.account_completion.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- gui.game_control.account_completion.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.game_control.account_completion.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- gui.game_control.account_completion.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- gui.game_control.account_completion.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> gui.game_control.account_completion.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- gui.game_control.account_completion.DemoAccCompletionController - **INHERITS** -> skeletons.gui.game_control.IDemoAccCompletionController (Runtime class __bases__)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.DemoAccCompletionController.isDemoAccount (Runtime property descriptor)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.DemoAccCompletionController._onClientUpdate (Runtime class dictionary)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.DemoAccCompletionController.fini (Runtime class dictionary)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.DemoAccCompletionController.init (Runtime class dictionary)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.DemoAccCompletionController.isDemoAccountOnce (Runtime property descriptor)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_PROPERTY** -> gui.game_control.account_completion.DemoAccCompletionController.isInDemoAccRegistration (Runtime property descriptor)
- gui.game_control.account_completion.DemoAccCompletionController - **DECLARES_METHOD** -> gui.game_control.account_completion.DemoAccCompletionController.onDisconnected (Runtime class dictionary)
- gui.game_control.account_completion.SteamAccEmailStatus - **INHERITS** -> gui.platform.base.statuses.status.Status (Runtime class __bases__)
- gui.game_control.account_completion.SteamAccEmailStatus - **DECLARES_PROPERTY** -> gui.game_control.account_completion.SteamAccEmailStatus.email (Runtime property descriptor)
- gui.game_control.account_completion - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.account_completion - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.game_control.account_completion.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.account_completion.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.account_completion.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.account_completion.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.account_completion - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.account_completion.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.account_completion.AccountSettings - **DECLARES_METHOD** -> gui.game_control.account_completion.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.account_completion.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_control.account_completion.StatusTypes - **DECLARES_METHOD** -> gui.game_control.account_completion.StatusTypes._member_type_ (Runtime class dictionary)
- gui.game_control.account_completion - **IMPORTS** -> BigWorld (Runtime module namespace reference)