# web.web_client_api.shop.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.shop.common
- **Objects:** 73
- **Updated:** 2026-12-02 11:23:44

## Objects

### web.web_client_api.shop.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/shop/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountSettings", 
    "CUSTOM_SHOP_SETTINGS", 
    "Field", 
    "SettingsWebApiMixin", 
    "W2CSchema", 
    "_KeySchema", 
    "_KeyValueSchema", 
    "absolute_import", 
    "basestring", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### web.web_client_api.shop.common.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Store and Purchases

### web.web_client_api.shop.common.CUSTOM_SHOP_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customShopSettings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.Field"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.SettingsWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "getSetting", 
    "getSettings", 
    "remove", 
    "setSetting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.SettingsWebApiMixin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.SettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.SettingsWebApiMixin.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.SettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.SettingsWebApiMixin.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.SettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.SettingsWebApiMixin.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.SettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.SettingsWebApiMixin.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.shop.common.SettingsWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases, XML and Game Configuration

### web.web_client_api.shop.common.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common._KeySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "key"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common._KeyValueSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "key", 
    "value"
  ], 
  "bases": [
    "web.web_client_api.shop.common._KeySchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.shop.common.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### web.web_client_api.shop.common.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- web.web_client_api.shop.common.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.common.SettingsWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.common.SettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.common.SettingsWebApiMixin.getSettings (Runtime class dictionary)
- web.web_client_api.shop.common.SettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.common.SettingsWebApiMixin.getSetting (Runtime class dictionary)
- web.web_client_api.shop.common.SettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.common.SettingsWebApiMixin.remove (Runtime class dictionary)
- web.web_client_api.shop.common.SettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.common.SettingsWebApiMixin.clear (Runtime class dictionary)
- web.web_client_api.shop.common.SettingsWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.shop.common.SettingsWebApiMixin.setSetting (Runtime class dictionary)
- web.web_client_api.shop.common.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.common._KeySchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.shop.common.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.common.Field - **DECLARES_METHOD** -> web.web_client_api.shop.common.Field.hasType (Runtime class dictionary)
- web.web_client_api.shop.common.Field - **DECLARES_METHOD** -> web.web_client_api.shop.common.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.shop.common._KeyValueSchema - **INHERITS** -> web.web_client_api.shop.common._KeySchema (Runtime class __bases__)
- web.web_client_api.shop.common.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getNotifications (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getFilterDefault (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setManualData (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getNotificationDefault (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setUIFlag (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getFilterDefaults (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._getValue (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.completeVersionedRules (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setCounters (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getFavorites (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.clearCache (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getCounters (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setNotifications (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._readSection (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getNewbieHints (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setNewbieHints (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._readUserSection (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.isCleanPC (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getBattleHints (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getUIFlag (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getFilter (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getSessionSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.rebindKey (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.convert (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setFavorites (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getSettingsDefault (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setBattleHints (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setFilter (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getManualData (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings._setValue (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.onSettingsChanging (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.clearVersionedRules (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.shop.common.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.shop.common.AccountSettings.setSessionSettings (Runtime class dictionary)