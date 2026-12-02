# gui.offers.data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.offers.data_provider
- **Objects:** 217
- **Updated:** 2026-12-02 11:14:45

## Objects

### gui.offers.data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/offers/data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AccountSettings", 
    "AsyncReturn", 
    "CachePrefetchResult", 
    "CdnResourcesCache", 
    "EVENT_CLIENT_DATA", 
    "Event", 
    "EventManager", 
    "IConnectionManager", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "OFFERS_DISABLED_MSG_SEEN", 
    "OFFERS_ENABLED_KEY", 
    "OFFER_TOKEN_PREFIX", 
    "OffersDataProvider", 
    "OffersRequester", 
    "SM_TYPE", 
    "SYSTEM_MESSAGES", 
    "SystemMessages", 
    "_CDN_SYNC_TIMEOUT", 
    "_getEventsOffersData", 
    "_ifFeatureDisabled", 
    "_ifNotSynced", 
    "_logger", 
    "adisp", 
    "dependency", 
    "events_data", 
    "g_playerEvents", 
    "getEventsData", 
    "isPlayerAccount", 
    "logging", 
    "makeI18nError", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.AccountSettings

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

### gui.offers.data_provider.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.offers.data_provider.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.offers.data_provider.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.offers.data_provider.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.offers.data_provider.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.offers.data_provider.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.offers.data_provider.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.offers.data_provider.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.offers.data_provider.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.offers.data_provider.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.offers.data_provider.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.data_provider.CachePrefetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.CdnResourcesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT_SYNC_TIMEOUT", 
    "_REQUEST_TIMEOUT", 
    "_createCache"
  ], 
  "bases": [
    "web.cache.web_cache.BaseExternalCacheManager"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.data_provider.CdnResourcesCache._createCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.CdnResourcesCache"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.data_provider.EVENT_CLIENT_DATA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.EVENT_CLIENT_DATA.REVISION

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.EVENT_CLIENT_DATA"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.Event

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.Event"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.IConnectionManager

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

### gui.offers.data_provider.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.offers.data_provider.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Store and Purchases

### gui.offers.data_provider.IItemsCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.offers.data_provider.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.data_provider.ILobbyContext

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

### gui.offers.data_provider.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.offers.data_provider.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.offers.data_provider.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.offers.data_provider.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.offers.data_provider.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider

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

### gui.offers.data_provider.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.IOffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OFFERS_DISABLED_MSG_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offersDisabledMsgSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OFFERS_ENABLED_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isOffersEnabled

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OFFER_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_OffersDataProvider__iAvailableOffersByToken", 
    "_checkAvailableOffersChanged", 
    "_connMgr", 
    "_ioffers", 
    "_itemsCache", 
    "_lobbyContext", 
    "_makeOffer", 
    "_notify", 
    "_onConnected", 
    "_onDisconnected", 
    "_onServerSettingsChange", 
    "_onServerSettingsChanged", 
    "_readyToNotify", 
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
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "skeletons.gui.offers.IOffersDataProvider"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._OffersDataProvider__iAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._checkAvailableOffersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._ioffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._makeOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.OffersDataProvider._readyToNotify

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** Resources and Configuration, User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersDataProvider"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.OffersRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OffersRequester__getOffer", 
    "_requestCache", 
    "getReceivedGifts", 
    "isBannerSeen"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IOffersRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.offers.data_provider.OffersRequester._OffersRequester__getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.offers.data_provider.OffersRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.offers.data_provider.OffersRequester.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.offers.data_provider.OffersRequester.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.OffersRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES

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

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Platform and System Integration, Social Features and Communication

### gui.offers.data_provider.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Missions and Objectives

### gui.offers.data_provider.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration, Store and Purchases

### gui.offers.data_provider.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.offers.data_provider.SYSTEM_MESSAGES"
}

**Additional Topics:** User Interface, Platform and System Integration, Store and Purchases

### gui.offers.data_provider._CDN_SYNC_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases, Timers and Scheduling

### gui.offers.data_provider._getEventsOffersData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider._ifFeatureDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider._ifNotSynced

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.data_provider._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Store and Purchases

### gui.offers.data_provider.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.getEventsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventsTypeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.offers.data_provider.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.offers.data_provider.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.offers.data_provider.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- gui.offers.data_provider.OffersDataProvider - **INHERITS** -> skeletons.gui.offers.IOffersDataProvider (Runtime class __bases__)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._notify (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.fini (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._OffersDataProvider__iAvailableOffersByToken (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._ioffers (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.data_provider.OffersDataProvider._readyToNotify (Runtime property descriptor)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._onConnected (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.init (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.start (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._onServerSettingsChanged (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._makeOffer (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.stop (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.update (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._onDisconnected (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._onServerSettingsChange (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.data_provider.OffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.data_provider.OffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.OffersDataProvider._checkAvailableOffersChanged (Runtime class dictionary)
- gui.offers.data_provider.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.offers.data_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.offers.data_provider.OffersRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.offers.data_provider.OffersRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IOffersRequester (Runtime class __bases__)
- gui.offers.data_provider.OffersRequester - **DECLARES_METHOD** -> gui.offers.data_provider.OffersRequester.getReceivedGifts (Runtime class dictionary)
- gui.offers.data_provider.OffersRequester - **DECLARES_METHOD** -> gui.offers.data_provider.OffersRequester.isBannerSeen (Runtime class dictionary)
- gui.offers.data_provider.OffersRequester - **DECLARES_METHOD** -> gui.offers.data_provider.OffersRequester._requestCache (Runtime class dictionary)
- gui.offers.data_provider.OffersRequester - **DECLARES_METHOD** -> gui.offers.data_provider.OffersRequester._OffersRequester__getOffer (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.stop (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.update (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.fini (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.init (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.offers.data_provider.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.start (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.offers.data_provider.IOffersDataProvider - **DECLARES_METHOD** -> gui.offers.data_provider.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.offers.data_provider - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.offers.data_provider.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.offers.data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.offers.data_provider.IItemsCache.waitForSync (Runtime property descriptor)
- gui.offers.data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.offers.data_provider.IItemsCache.items (Runtime property descriptor)
- gui.offers.data_provider.IItemsCache - **DECLARES_PROPERTY** -> gui.offers.data_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.offers.data_provider.IItemsCache - **DECLARES_METHOD** -> gui.offers.data_provider.IItemsCache.update (Runtime class dictionary)
- gui.offers.data_provider.IItemsCache - **DECLARES_METHOD** -> gui.offers.data_provider.IItemsCache.fini (Runtime class dictionary)
- gui.offers.data_provider.IItemsCache - **DECLARES_METHOD** -> gui.offers.data_provider.IItemsCache.init (Runtime class dictionary)
- gui.offers.data_provider.IItemsCache - **DECLARES_METHOD** -> gui.offers.data_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.offers.data_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.offers.data_provider.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.offers.data_provider.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.offers.data_provider.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_PROPERTY** -> gui.offers.data_provider.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.update (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.clear (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.offers.data_provider.ILobbyContext - **DECLARES_PROPERTY** -> gui.offers.data_provider.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.offers.data_provider.ILobbyContext - **DECLARES_METHOD** -> gui.offers.data_provider.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.offers.data_provider - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.offers.data_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.offers.data_provider.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.EventManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.EventManager.hasAnyListener (Runtime property descriptor)
- gui.offers.data_provider.EventManager - **DECLARES_METHOD** -> gui.offers.data_provider.EventManager.clear (Runtime class dictionary)
- gui.offers.data_provider.EventManager - **DECLARES_METHOD** -> gui.offers.data_provider.EventManager.register (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.isConnected (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.areaID (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.loginName (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.disconnect (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.url (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.databaseID (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.offers.data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.offers.data_provider.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.offers.data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.offers.data_provider.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.offers.data_provider.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.CdnResourcesCache - **INHERITS** -> web.cache.web_cache.BaseExternalCacheManager (Runtime class __bases__)
- gui.offers.data_provider.CdnResourcesCache - **DECLARES_METHOD** -> gui.offers.data_provider.CdnResourcesCache._createCache (Runtime class dictionary)
- gui.offers.data_provider - **IMPORTS** -> account_helpers.offers.events_data (Runtime module namespace reference)
- gui.offers.data_provider.EVENT_CLIENT_DATA - **DECLARES_METHOD** -> gui.offers.data_provider.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getNotifications (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setManualData (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._getValue (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setCounters (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getFavorites (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.clearCache (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getCounters (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setNotifications (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._readSection (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._readUserSection (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getFilter (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.rebindKey (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.convert (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setFavorites (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setFilter (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getManualData (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings._setValue (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.offers.data_provider.AccountSettings - **DECLARES_METHOD** -> gui.offers.data_provider.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.offers.data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.offers.data_provider.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.offers.data_provider.Event - **DECLARES_METHOD** -> gui.offers.data_provider.Event.clear (Runtime class dictionary)
- gui.offers.data_provider - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)