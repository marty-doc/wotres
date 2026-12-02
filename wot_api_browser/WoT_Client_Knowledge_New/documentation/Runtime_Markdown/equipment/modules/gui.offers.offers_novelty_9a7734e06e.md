# gui.offers.offers_novelty

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.offers.offers_novelty
- **Objects:** 154
- **Updated:** 2026-12-02 11:14:46

## Objects

### gui.offers.offers_novelty

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/offers/offers_novelty.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountSettings", 
    "Event", 
    "IConnectionManager", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "OffersNovelty", 
    "VIEWED_OFFERS", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.offers.offers_novelty.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.offers.offers_novelty.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.offers.offers_novelty.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.offers.offers_novelty.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.offers.offers_novelty.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.offers.offers_novelty.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.offers_novelty.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.offers.offers_novelty.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager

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

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.offers.offers_novelty.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.offers.offers_novelty.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.offers.offers_novelty.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.offers.offers_novelty.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.offers.offers_novelty.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.IOffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.IOffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_OffersNovelty__clearNotActiveOffers", 
    "_OffersNovelty__getViewedOffers", 
    "_OffersNovelty__setViewedOffers", 
    "_OffersNovelty__updateNewOffers", 
    "_OffersNovelty__updateNovelty", 
    "_connMgr", 
    "_lobbyContext", 
    "_offersProvider", 
    "_onConnected", 
    "_onServerSettingsChanged", 
    "_serverSettings", 
    "fini", 
    "init", 
    "noveltyCount", 
    "saveAsSeen", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersNovelty"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__clearNotActiveOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__getViewedOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__setViewedOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (viewedOffers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNewOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty.noveltyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty.setAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.OffersNovelty.showNovelty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.offers_novelty.OffersNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.offers_novelty.VIEWED_OFFERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

viewedOffers

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- gui.offers.offers_novelty.IOffersNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.offers.offers_novelty.IOffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **INHERITS** -> skeletons.gui.offers.IOffersNovelty (Runtime class __bases__)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty.setAsSeen (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNewOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._OffersNovelty__updateNovelty (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty.fini (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._OffersNovelty__getViewedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.OffersNovelty._serverSettings (Runtime property descriptor)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._OffersNovelty__setViewedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.OffersNovelty.showNovelty (Runtime property descriptor)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty.init (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.OffersNovelty.noveltyCount (Runtime property descriptor)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._onConnected (Runtime class dictionary)
- gui.offers.offers_novelty.OffersNovelty - **DECLARES_METHOD** -> gui.offers.offers_novelty.OffersNovelty._OffersNovelty__clearNotActiveOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.offers_novelty.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.offers_novelty.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.offers_novelty - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.offers.offers_novelty.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.update (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.clear (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.offers.offers_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.offers.offers_novelty.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getNotifications (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setManualData (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._getValue (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setCounters (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getFavorites (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.clearCache (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getCounters (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setNotifications (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._readSection (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._readUserSection (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getFilter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.rebindKey (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.convert (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setFavorites (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setFilter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getManualData (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings._setValue (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.offers.offers_novelty.AccountSettings - **DECLARES_METHOD** -> gui.offers.offers_novelty.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.isConnected (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.areaID (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.loginName (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.disconnect (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.url (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.databaseID (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.offers_novelty.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.offers.offers_novelty.IConnectionManager - **DECLARES_METHOD** -> gui.offers.offers_novelty.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.offers.offers_novelty - **IMPORTS** -> Event (Runtime module namespace reference)