# gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:06

## Objects

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/personalreserves/boosters_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "AccountSettings", 
    "BOOSTERS_ORDERS", 
    "CONST_CONTAINER", 
    "GOODIE_RESOURCE_TYPE", 
    "GoodieExpirationData", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "IGoodiesCache", 
    "MAX_ACTIVE_BOOSTERS_COUNT", 
    "MENU", 
    "Notifiable", 
    "PREMIUM_BOOSTER_IDS", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "STORAGE", 
    "STORE_CONSTANTS", 
    "StorageCategoryPersonalReservesView", 
    "StorageCategoryPersonalReservesViewMeta", 
    "TOOLTIPS", 
    "TimerNotifier", 
    "VIEW_ALIAS", 
    "_FilterBit", 
    "_TYPE_BIT_TO_CRITERIA", 
    "_TYPE_BIT_TO_RESOURCE_TYPE_MAP", 
    "_TYPE_FILTER_ITEMS", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "copy", 
    "createStorageDefVO", 
    "dependency", 
    "findNearestExpiryTimeInBoostersList", 
    "g_clientUpdateManager", 
    "getBuyPersonalReservesUrl", 
    "getCriteriaFromFilterMask", 
    "getItemPricesVO", 
    "isStorageSessionTimeout", 
    "makeHtmlString", 
    "makeTooltip", 
    "showBoostersActivation", 
    "showPersonalReservesInfomationScreen", 
    "showShop", 
    "text_styles", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GoodieExpirationData(booster, timestamp, amount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "booster", 
    "timestamp"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GoodieExpirationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GoodieExpirationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData.amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData.booster

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData.timestamp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MAX_ACTIVE_BOOSTERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.STORAGE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "BLUEPRINTS_BUTTONLABEL_GOTOBLUEPRINTS", 
    "BLUEPRINTS_CARD_ADDITIONAL", 
    "BLUEPRINTS_CARD_CONVERTAVAILABLE", 
    "BLUEPRINTS_CARD_CONVERTREQUIRED", 
    "BLUEPRINTS_CARD_PLUS", 
    "BLUEPRINTS_CAROUSEL_TITLE", 
    "BLUEPRINTS_CHECKBOX_LABEL", 
    "BLUEPRINTS_NATIONBAR_TITLE", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_BODY", 
    "BLUEPRINTS_NOITEMS_DISCOUNT_HEADER", 
    "BLUEPRINTS_NOITEMS_FILL_BODY", 
    "BLUEPRINTS_NOITEMS_FILL_HEADER", 
    "BLUEPRINTS_NOITEMS_RECEIVE_BODY", 
    "BLUEPRINTS_NOITEMS_RECEIVE_HEADER", 
    "BLUEPRINTS_TITLE", 
    "BUTTONDECONSTRUCT_TOOLTIP_BODY", 
    "BUTTONDECONSTRUCT_TOOLTIP_HEADER", 
    "BUTTONLABEL_ACTIVATE", 
    "BUTTONLABEL_PREVIEW", 
    "BUTTONLABEL_REMOVE", 
    "BUTTONLABEL_RESTORE", 
    "BUTTONLABEL_SELECT", 
    "BUTTONLABEL_SELL", 
    "BUTTONSELL_TOOLTIP_BODY", 
    "BUTTONSELL_TOOLTIP_HEADER", 
    "BUTTONUPGRADE_TOOLTIP_BODY", 
    "CARD_ATTACHMENT_HOVER_PARTOFBUNDLE_LABEL", 
    "CARD_CANNOTSELLTITLE", 
    "CARD_VEHICLE_HOVER_MAXADDITIONALPRICELABEL", 
    "CARD_VEHICLE_HOVER_RESTOREAVAILABLELABEL", 
    "CARD_VEHICLE_TRADEOFFPRICELABEL", 
    "CREWBOOKS_FILTERS_NATION", 
    "CREWBOOKS_FILTERS_NATION_ALL", 
    "CREWBOOKS_FILTERS_TITLE", 
    "CREWBOOKS_NOITEMS_INFO", 
    "CUSTOMIZATIONSUITABLEFORALL_LABEL", 
    "CUSTOMIZATIONSUITABLE_LABEL", 
    "CUSTOMIZATION_NOITEMS_NAVIGATIONBUTTON", 
    "CUSTOMIZATION_NOITEMS_TITLE", 
    "CUSTOMIZATION_SECTIONTITLE", 
    "DEVICES_FILTERS_ALL", 
    "DEVICES_FILTERS_DELUXE", 
    "DEVICES_FILTERS_MODERNIZED", 
    "DEVICES_FILTERS_SIMPLE", 
    "DEVICES_FILTERS_TROPHY", 
    "EQUIPMENT_COOLDOWN", 
    "EQUIPMENT_EXTENDEDDESCRIPTION", 
    "FILTER_NORESULTSBTN_LABEL", 
    "FILTER_SOMETIERSONLYMESSAGE", 
    "FILTER_WARNINGMESSAGE", 
    "FORSELL_NOITEMS_TITLE", 
    "FORSELL_SECTIONTITLE", 
    "INHANGAR_FILTERTITLE", 
    "INHANGAR_NOIMAGE", 
    "INHANGAR_NOITEMS_ALLTAB_TITLE", 
    "INHANGAR_NOITEMS_RENTTAB_TITLE", 
    "INHANGAR_NOITEMS_RESTORETAB_TITLE", 
    "INHANGAR_SECTIONTITLE", 
    "INHANGAR_TABS_ALL", 
    "INHANGAR_TABS_RENT", 
    "INHANGAR_TABS_RESTORE", 
    "INVENTORY_FILTERTYPE_CONSUMABLES", 
    "INVENTORY_FILTERTYPE_INSTRUCTIONS", 
    "INVENTORY_FILTERTYPE_OTHER", 
    "MARKEVERYTHING", 
    "MODULECOMPATIBLE_LABEL", 
    "MODULECOMPATIBLE_MOREVEHICLES", 
    "NOTAVAILABLE_NAVIGATIONBUTTON", 
    "NOTAVAILABLE_TITLE", 
    "OFFERS_EXPIRATION", 
    "OFFERS_GIFTAMOUNT", 
    "OFFERS_GIFTSTITLE", 
    "OFFERS_NOITEMS_TITLE", 
    "OFFERS_SECTIONTITLE", 
    "OPTDEVICE_HOVER_EFFECT", 
    "PERSONALRESERVES_ACTIVECOUNTLABEL", 
    "PERSONALRESERVES_CARD_ACTIVATED", 
    "PERSONALRESERVES_CARD_NOTAVAILABLE", 
    "PERSONALRESERVES_DURATIONFILTER_BTN_LABEL", 
    "PERSONALRESERVES_DURATIONFILTER_LABEL", 
    "PERSONALRESERVES_FILTERTITLE", 
    "PERSONALRESERVES_NAVIGATETOSHOPLABEL", 
    "PERSONALRESERVES_NOITEMS_TITLE", 
    "PERSONALRESERVES_SECTIONTITLE", 
    "PERSONALRESERVES_TYPEFILTER_LABEL", 
    "RESTORETIMELEFT_TIMELESS", 
    "SHELLCOMPATIBLE_LABEL", 
    "SHELLCOMPATIBLE_MOREGUNS", 
    "STORAGE_BALANCELABEL", 
    "STORAGE_FILTERTITLE", 
    "STORAGE_NOITEMS_NAVIGATIONBUTTON", 
    "STORAGE_NOITEMS_TITLE", 
    "STORAGE_NOITEMS_TITLESHORT", 
    "STORAGE_SECTIONTITLE", 
    "STORAGE_TABS_ALL", 
    "STORAGE_TABS_CONSUMABLE", 
    "STORAGE_TABS_CREWBOOKS", 
    "STORAGE_TABS_DEVICES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_EQUIPMENT", 
    "STORAGE_TABS_MODULES", 
    "STORAGE_TABS_MODULES_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_MODULES_FILTER_TYPE_LABEL", 
    "STORAGE_TABS_SHELLS", 
    "STORAGE_TABS_SHELLS_FILTER_APPROPRIATE_LABEL", 
    "STORAGE_TABS_SHELLS_FILTER_TYPE_LABEL", 
    "STORAGE_VEHICLESELECTPOPOVER_LABEL", 
    "STYLEPREVIEW_TOOLTIP", 
    "VEHICLESELECTPOPOVER_NOVEHICLES", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_NATION_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_BODY", 
    "VEHICLESELECTPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "VEHICLESELECTPOPOVER_VEHICLENAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activateReserve", 
    "as_initFilterS", 
    "as_initS", 
    "as_resetFilterS", 
    "as_updateCounterS", 
    "navigateToStore", 
    "onFiltersChange", 
    "onInfoClicked", 
    "resetFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.activateReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_initFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeFiltersVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_initS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_resetFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_updateCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shouldShow, displayString, isZeroCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.onFiltersChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.onInfoClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view._FilterBit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "EXPIRABLE", 
    "FOUR", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "NON_EXPIRABLE", 
    "ONE", 
    "PREMIUM", 
    "SIX", 
    "TWO", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.createStorageDefVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.findNearestExpiryTimeInBoostersList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (goodies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.isStorageSessionTimeout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.onInfoClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_resetFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_updateCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_initS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.as_initFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.activateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesViewMeta.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.STORAGE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view._FilterBit - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData.timestamp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData.amount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.GoodieExpirationData.booster (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable.startNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable.addNotificators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable.clearNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable.stopNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.Notifiable.addNotificator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TimerNotifier - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **INHERITS** -> gui.Scaleform.daapi.view.meta.StorageCategoryPersonalReservesViewMeta.StorageCategoryPersonalReservesViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView.onInfoClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__getBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__onGoodiesCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._getClientSectionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__onUpdateBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView.activateReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._loadFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__onQuestsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._saveFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__sortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__updateFilterCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView._StorageCategoryPersonalReservesView__timeTillNextNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_view.StorageCategoryPersonalReservesView.onFiltersChange (Runtime class dictionary)