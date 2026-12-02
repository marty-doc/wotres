# gui.goodies.storage_novelty

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.goodies.storage_novelty
- **Objects:** 172
- **Updated:** 2026-12-02 11:05:54

## Objects

### gui.goodies.storage_novelty

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/goodies/storage_novelty.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AccountSettings", 
    "DEMOUNT_KIT_SEEN", 
    "Event", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IStorageNovelty", 
    "RECERTIFICATION_FORM_SEEN", 
    "REQ_CRITERIA", 
    "StorageNovelty", 
    "SwitchState", 
    "dependency", 
    "g_clientUpdateManager"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings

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

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.goodies.storage_novelty.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.goodies.storage_novelty.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Security and Validation

### gui.goodies.storage_novelty.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Controls and Input, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, Store and Purchases

### gui.goodies.storage_novelty.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, XML and Game Configuration

### gui.goodies.storage_novelty.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Store and Purchases, Vehicles

### gui.goodies.storage_novelty.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, Store and Purchases

### gui.goodies.storage_novelty.DEMOUNT_KIT_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

demountKitSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache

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

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IGoodiesCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IItemsCache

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

### gui.goodies.storage_novelty.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.storage_novelty.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext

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

### gui.goodies.storage_novelty.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.goodies.storage_novelty.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.goodies.storage_novelty.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.goodies.storage_novelty.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.goodies.storage_novelty.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Store and Purchases

### gui.goodies.storage_novelty.IStorageNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.RECERTIFICATION_FORM_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recertificationFormSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA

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

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.storage_novelty.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Store and Purchases, Vehicles

### gui.goodies.storage_novelty.StorageNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_StorageNovelty__goodiesCache", 
    "_StorageNovelty__isRecertificationFormsEnabled", 
    "_StorageNovelty__itemsCache", 
    "_StorageNovelty__lobbyContext", 
    "_StorageNovelty__noveltyData", 
    "_StorageNovelty__onCacheResync", 
    "_StorageNovelty__onGoodiesUpdated", 
    "_StorageNovelty__resolveNovelty", 
    "fini", 
    "getItemsStatus", 
    "init", 
    "isItemsEnabled", 
    "noveltyCount", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "skeletons.gui.storage_novelty.IStorageNovelty"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__isRecertificationFormsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__noveltyData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onGoodiesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__resolveNovelty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.getItemsStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.isItemsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.noveltyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.setAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.StorageNovelty.showNovelty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.storage_novelty.StorageNovelty"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.SwitchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.SwitchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.goodies.storage_novelty.SwitchState"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.goodies.storage_novelty.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Store and Purchases

## Relationships

- gui.goodies.storage_novelty.StorageNovelty - **INHERITS** -> skeletons.gui.storage_novelty.IStorageNovelty (Runtime class __bases__)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty.setAsSeen (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onCacheResync (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__onGoodiesUpdated (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty.fini (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__noveltyData (Runtime property descriptor)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty.isItemsEnabled (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__isRecertificationFormsEnabled (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty._StorageNovelty__resolveNovelty (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.StorageNovelty.showNovelty (Runtime property descriptor)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty.getItemsStatus (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_METHOD** -> gui.goodies.storage_novelty.StorageNovelty.init (Runtime class dictionary)
- gui.goodies.storage_novelty.StorageNovelty - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.StorageNovelty.noveltyCount (Runtime property descriptor)
- gui.goodies.storage_novelty - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.goodies.storage_novelty.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.fini (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.clear (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.init (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.storage_novelty.IGoodiesCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.storage_novelty.IStorageNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.goodies.storage_novelty.SwitchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.goodies.storage_novelty.SwitchState - **DECLARES_METHOD** -> gui.goodies.storage_novelty.SwitchState._member_type_ (Runtime class dictionary)
- gui.goodies.storage_novelty - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.goodies.storage_novelty.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.update (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.clear (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.goodies.storage_novelty.ILobbyContext - **DECLARES_METHOD** -> gui.goodies.storage_novelty.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.goodies.storage_novelty.REQ_CRITERIA - **DECLARES_METHOD** -> gui.goodies.storage_novelty.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getNotifications (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setManualData (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._getValue (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setCounters (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getFavorites (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.clearCache (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getCounters (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setNotifications (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._readSection (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._readUserSection (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getFilter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.rebindKey (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.convert (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setFavorites (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setFilter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getManualData (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings._setValue (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.goodies.storage_novelty.AccountSettings - **DECLARES_METHOD** -> gui.goodies.storage_novelty.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.IItemsCache.waitForSync (Runtime property descriptor)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.IItemsCache.items (Runtime property descriptor)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_PROPERTY** -> gui.goodies.storage_novelty.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IItemsCache.update (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IItemsCache.fini (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IItemsCache.init (Runtime class dictionary)
- gui.goodies.storage_novelty.IItemsCache - **DECLARES_METHOD** -> gui.goodies.storage_novelty.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.goodies.storage_novelty - **IMPORTS** -> Event (Runtime module namespace reference)