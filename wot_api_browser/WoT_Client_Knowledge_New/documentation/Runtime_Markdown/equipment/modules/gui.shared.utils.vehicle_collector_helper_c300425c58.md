# gui.shared.utils.vehicle_collector_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.vehicle_collector_helper
- **Objects:** 115
- **Updated:** 2026-12-02 11:17:34

## Objects

### gui.shared.utils.vehicle_collector_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/vehicle_collector_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL_NATIONS_INDEX", 
    "AccountSettings", 
    "IItemsCache", 
    "MIN_VEHICLE_LEVEL", 
    "MODULES_ANIMATION_SHOWN", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "getCollectibleVehicles", 
    "getCollectibleVehiclesInInventory", 
    "hasCollectibleVehicles", 
    "isAllCollectionPurchased", 
    "isAvailableForPurchase", 
    "lru_cache", 
    "replace_none_kwargs", 
    "typing", 
    "wasModulesAnimationShown"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.ALL_NATIONS_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.shared.utils.vehicle_collector_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Vehicles

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.shared.utils.vehicle_collector_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache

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

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.vehicle_collector_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.MODULES_ANIMATION_SHOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

collectibleVehiclesAnimWasShown

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Animation, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.getCollectibleVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.getCollectibleVehiclesInInventory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.hasCollectibleVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.isAllCollectionPurchased

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.utils.vehicle_collector_helper.isAvailableForPurchase

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.shared.utils.vehicle_collector_helper.lru_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxsize=100, typed=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.utils.vehicle_collector_helper.wasModulesAnimationShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, User Interface, Vehicles

## Relationships

- gui.shared.utils.vehicle_collector_helper.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.IItemsCache - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.vehicle_collector_helper.AccountSettings - **DECLARES_METHOD** -> gui.shared.utils.vehicle_collector_helper.AccountSettings.setSessionSettings (Runtime class dictionary)