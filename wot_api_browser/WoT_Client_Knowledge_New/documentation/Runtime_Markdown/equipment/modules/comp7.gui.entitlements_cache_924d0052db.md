# comp7.gui.entitlements_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.entitlements_cache
- **Objects:** 151
- **Updated:** 2026-12-02 10:58:03

## Objects

### comp7.gui.entitlements_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/entitlements_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_ENTITLEMENTS", 
    "COMP7_ENTITLEMENTS_BALANCE", 
    "COMP7_ENTITLEMENTS_TIMESTAMP", 
    "CacheStatus", 
    "EntitlementsCache", 
    "EntitlementsRequester", 
    "Enum", 
    "Event", 
    "IComp7Controller", 
    "ONE_DAY", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "getServerUTCTime", 
    "logging", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.AccountSettings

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

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### comp7.gui.entitlements_cache.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### comp7.gui.entitlements_cache.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### comp7.gui.entitlements_cache.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### comp7.gui.entitlements_cache.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.entitlements_cache.COMP7_ENTITLEMENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7Entitlements

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.COMP7_ENTITLEMENTS_BALANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

balance

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.COMP7_ENTITLEMENTS_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

timestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.CacheStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.CacheStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.CacheStatus"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_EntitlementsCache__clearCache", 
    "_EntitlementsCache__comp7Controller", 
    "_EntitlementsCache__getCacheConfig", 
    "_EntitlementsCache__getCacheEntitlements", 
    "_EntitlementsCache__getCacheTTL", 
    "_EntitlementsCache__getCacheTimestamp", 
    "_EntitlementsCache__getExpiryTime", 
    "_EntitlementsCache__getPlayerEntitlements", 
    "_EntitlementsCache__isExpired", 
    "_EntitlementsCache__setStatus", 
    "_EntitlementsCache__shouldBeUpdated", 
    "clear", 
    "getEntitlementCount", 
    "reset", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface, Resources and Configuration

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTTL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getPlayerEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__shouldBeUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache.getEntitlementCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.EntitlementsRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntitlementsRequester__findRequest", 
    "_EntitlementsRequester__onRequestDone", 
    "clear", 
    "requestByCodes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__findRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__onRequestDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.entitlements_cache.EntitlementsRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.entitlements_cache.EntitlementsRequester.requestByCodes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### comp7.gui.entitlements_cache.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.Enum"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.Enum"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### comp7.gui.entitlements_cache.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components

### comp7.gui.entitlements_cache.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.entitlements_cache.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Platform and System Integration

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### comp7.gui.entitlements_cache.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface

### comp7.gui.entitlements_cache.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Vehicles

### comp7.gui.entitlements_cache.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### comp7.gui.entitlements_cache._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### comp7.gui.entitlements_cache.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### comp7.gui.entitlements_cache.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### comp7.gui.entitlements_cache.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

## Relationships

- comp7.gui.entitlements_cache.CacheStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.entitlements_cache.CacheStatus - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.CacheStatus._member_type_ (Runtime class dictionary)
- comp7.gui.entitlements_cache - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.entitlements_cache.EntitlementsRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.EntitlementsRequester - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__onRequestDone (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsRequester.requestByCodes (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsRequester.clear (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__findRequest (Runtime class dictionary)
- comp7.gui.entitlements_cache.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.Enum - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.Enum._member_type_ (Runtime class dictionary)
- comp7.gui.entitlements_cache.Enum - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.Enum._convert (Runtime class dictionary)
- comp7.gui.entitlements_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.entitlements_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.entitlements_cache.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.entitlements_cache.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.entitlements_cache.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.entitlements_cache.EntitlementsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTimestamp (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getPlayerEntitlements (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__shouldBeUpdated (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache.update (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__clearCache (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheEntitlements (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache.getEntitlementCount (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache.reset (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getExpiryTime (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache.clear (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheConfig (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__setStatus (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__isExpired (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTTL (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings - **DECLARES_METHOD** -> comp7.gui.entitlements_cache.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache - **IMPORTS** -> Event (Runtime module namespace reference)