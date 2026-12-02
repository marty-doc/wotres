# comp7.web.web_client_api.ui.comp7_ui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/comp7.web.web_client_api.ui.comp7_ui
- **Objects:** 65
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7.web.web_client_api.ui.comp7_ui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/web/web_client_api/ui/comp7_ui.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "IS_COMP7_BONS_BANNER_VISITED", 
    "NEW_SHOP_TABS", 
    "OpenComp7Mixin", 
    "W2CSchema", 
    "absolute_import", 
    "comp7_events", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### comp7.web.web_client_api.ui.comp7_ui.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.web.web_client_api.ui.comp7_ui.IS_COMP7_BONS_BANNER_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

isComp7BonsBannerVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.NEW_SHOP_TABS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

newShopTabs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "openComp7Page", 
    "setIsComp7BonsBannerVisited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.openComp7Page

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.setIsComp7BonsBannerVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin"
}

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.W2CSchema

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

**Additional Topics:** Equipment and Consumables

### comp7.web.web_client_api.ui.comp7_ui.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.setIsComp7BonsBannerVisited (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.OpenComp7Mixin.openComp7Page (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- comp7.web.web_client_api.ui.comp7_ui - **IMPORTS** -> comp7.gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualData (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._getValue (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setCounters (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearCache (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCounters (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readSection (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getFilter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.convert (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setFilter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getManualData (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings._setValue (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.onSettingsChanging (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.web.web_client_api.ui.comp7_ui.AccountSettings - **DECLARES_METHOD** -> comp7.web.web_client_api.ui.comp7_ui.AccountSettings.setSessionSettings (Runtime class dictionary)