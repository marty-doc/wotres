# gui.filters.carousel_filter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.filters.carousel_filter
- **Objects:** 192
- **Updated:** 2026-12-02 11:05:04

## Objects

### gui.filters.carousel_filter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/filters/carousel_filter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AccountSettings", 
    "BasicCriteriesGroup", 
    "BattleReplay", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_CLIENT_1", 
    "CarouselFilter", 
    "CriteriesGroup", 
    "CustomizationCriteriesGroup", 
    "EventCriteriesGroup", 
    "FILTER_KEYS", 
    "GUI_ITEM_TYPE", 
    "ISettingsCore", 
    "REQ_CRITERIA", 
    "RequestCriteria", 
    "RoleCriteriesGroup", 
    "SessionCarouselFilter", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_LEVELS", 
    "VEHICLE_ROLES_LABELS", 
    "VEHICLE_TAGS", 
    "_CarouselFilter", 
    "_filterDict", 
    "constants", 
    "copy", 
    "dependency", 
    "makeSearchableString", 
    "nations", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.AccountSettings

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

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Hangar and Garage

### gui.filters.carousel_filter.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface, Hangar and Garage

### gui.filters.carousel_filter.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.filters.carousel_filter.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Social Features and Communication

### gui.filters.carousel_filter.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Social Features and Communication

### gui.filters.carousel_filter.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.filters.carousel_filter.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Controls and Input, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Social Features and Communication

### gui.filters.carousel_filter.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.filters.carousel_filter.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.BasicCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_setClassesCriteria", 
    "_setEarnCrystalsCriteria", 
    "_setEliteAndPremiumCriteria", 
    "_setFavoriteVehicleCriteria", 
    "_setFreeXpReserveCriteria", 
    "_setIGRCriteria", 
    "_setLevelsCriteria", 
    "_setNationsCriteria", 
    "_setRentedCriteria", 
    "_setVehicleNameCriteria", 
    "_setXPBonusCriteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setClassesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setEarnCrystalsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setEliteAndPremiumCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.filters.carousel_filter.BasicCriteriesGroup._setFavoriteVehicleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter.BasicCriteriesGroup._setFreeXpReserveCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setIGRCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setLevelsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setNationsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setRentedCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup._setVehicleNameCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter.BasicCriteriesGroup._setXPBonusCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.BasicCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.BasicCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CAROUSEL_FILTER_2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CAROUSEL_FILTER_3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CAROUSEL_FILTER_CLIENT_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CAROUSEL_FILTER_CLIENT_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CarouselFilter__getCurrentVehicleClasses", 
    "_CarouselFilter__resetRoles", 
    "_getFromServerStorage", 
    "_saveToServer", 
    "_setCriteriaGroups", 
    "load", 
    "save", 
    "settingsCore", 
    "switch"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter.CarouselFilter._CarouselFilter__resetRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter._getFromServerStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultFilters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter._saveToServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter._setCriteriaGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CarouselFilter.switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "apply", 
    "criteria", 
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CriteriesGroup.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CriteriesGroup.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.CustomizationCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setCanInstallAttachmentsCriteria", 
    "_setOwn3DStyleCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, User Interface

### gui.filters.carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CustomizationCriteriesGroup"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, User Interface

### gui.filters.carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CustomizationCriteriesGroup"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, User Interface

### gui.filters.carousel_filter.CustomizationCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.CustomizationCriteriesGroup"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, User Interface

### gui.filters.carousel_filter.EventCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CriteriesGroup"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.filters.carousel_filter.EventCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.EventCriteriesGroup"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.filters.carousel_filter.EventCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.EventCriteriesGroup"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.filters.carousel_filter.FILTER_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.ISettingsCore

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

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Resources and Configuration

### gui.filters.carousel_filter.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.ISettingsCore"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.filters.carousel_filter.REQ_CRITERIA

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, User Interface

### gui.filters.carousel_filter.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter.RequestCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.filters.carousel_filter.RequestCriteria.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.filters.carousel_filter.RequestCriteria.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.filters.carousel_filter.RequestCriteria.getIntCDProtector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.filters.carousel_filter.RequestCriteria.lookInInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.RequestCriteria"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Missions and Objectives

### gui.filters.carousel_filter.RoleCriteriesGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setRolesCriteria", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.BasicCriteriesGroup"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.RoleCriteriesGroup._setRolesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.RoleCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.RoleCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.RoleCriteriesGroup"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.SessionCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "filterDefaults", 
    "isDefault", 
    "load", 
    "reset", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter._CarouselFilter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.SessionCarouselFilter.filterDefaults

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.SessionCarouselFilter.isDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.SessionCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.SessionCarouselFilter.reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.SessionCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter.SessionCarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.filters.carousel_filter._CarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_updateCriteriesGroups", 
    "apply", 
    "clear", 
    "criteria", 
    "filterDefaults", 
    "get", 
    "getFilters", 
    "isDefault", 
    "load", 
    "reset", 
    "save", 
    "setDisabledUpdateCriteries", 
    "switch", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter._updateCriteriesGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.filterDefaults

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.getFilters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.isDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.setDisabledUpdateCriteries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.switch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._CarouselFilter.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.filters.carousel_filter._CarouselFilter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter._filterDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dictionary, keys)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.filters.carousel_filter.makeSearchableString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inputString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.filters.carousel_filter.EventCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.EventCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.EventCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.EventCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.carousel_filter.RoleCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.BasicCriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.RoleCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.RoleCriteriesGroup._setRolesCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.RoleCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.RoleCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter - **INHERITS** -> gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.carousel_filter.SessionCarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.SessionCarouselFilter.load (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.SessionCarouselFilter.reset (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.SessionCarouselFilter.save (Runtime class dictionary)
- gui.filters.carousel_filter.SessionCarouselFilter - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.SessionCarouselFilter.filterDefaults (Runtime property descriptor)
- gui.filters.carousel_filter.SessionCarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.SessionCarouselFilter.isDefault (Runtime class dictionary)
- gui.filters.carousel_filter - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.filters.carousel_filter.CustomizationCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.CustomizationCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.CustomizationCriteriesGroup._setOwn3DStyleCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.CustomizationCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.CustomizationCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.CustomizationCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.CustomizationCriteriesGroup._setCanInstallAttachmentsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.filters.carousel_filter.RequestCriteria - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.RequestCriteria - **DECLARES_METHOD** -> gui.filters.carousel_filter.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.filters.carousel_filter.RequestCriteria - **DECLARES_METHOD** -> gui.filters.carousel_filter.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.filters.carousel_filter.RequestCriteria - **DECLARES_METHOD** -> gui.filters.carousel_filter.RequestCriteria.getConditions (Runtime class dictionary)
- gui.filters.carousel_filter.RequestCriteria - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.RequestCriteria.conditions (Runtime property descriptor)
- gui.filters.carousel_filter._CarouselFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.load (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.get (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.update (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.setDisabledUpdateCriteries (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.apply (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.reset (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_PROPERTY** -> gui.filters.carousel_filter._CarouselFilter.filterDefaults (Runtime property descriptor)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.getFilters (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.clear (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter._updateCriteriesGroups (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.switch (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_PROPERTY** -> gui.filters.carousel_filter._CarouselFilter.criteria (Runtime property descriptor)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.save (Runtime class dictionary)
- gui.filters.carousel_filter._CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter._CarouselFilter.isDefault (Runtime class dictionary)
- gui.filters.carousel_filter - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.filters.carousel_filter.CriteriesGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.CriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.CriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.carousel_filter.CriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.CriteriesGroup.apply (Runtime class dictionary)
- gui.filters.carousel_filter.CriteriesGroup - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.CriteriesGroup.criteria (Runtime property descriptor)
- gui.filters.carousel_filter.CriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.CriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.ISettingsCore.isReady (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.applySetting (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.fini (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.packSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.clear (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.init (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.getSetting (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.ISettingsCore.storages (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_PROPERTY** -> gui.filters.carousel_filter.ISettingsCore.options (Runtime property descriptor)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.applySettings (Runtime class dictionary)
- gui.filters.carousel_filter.ISettingsCore - **DECLARES_METHOD** -> gui.filters.carousel_filter.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **INHERITS** -> gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter.load (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter.switch (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter._saveToServer (Runtime class dictionary)
- gui.filters.carousel_filter.CarouselFilter - **DECLARES_METHOD** -> gui.filters.carousel_filter.CarouselFilter.save (Runtime class dictionary)
- gui.filters.carousel_filter - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.filters.carousel_filter.FILTER_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.filters.carousel_filter.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.filters.carousel_filter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.filters.carousel_filter - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.filters.carousel_filter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.filters.carousel_filter.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.filters.carousel_filter.REQ_CRITERIA - **DECLARES_METHOD** -> gui.filters.carousel_filter.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setManualData (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._getValue (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setCounters (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.clearCache (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getCounters (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._readSection (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getFilter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.convert (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setFilter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getManualData (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings._setValue (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.filters.carousel_filter.AccountSettings - **DECLARES_METHOD** -> gui.filters.carousel_filter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setClassesCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setEliteAndPremiumCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setVehicleNameCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setRentedCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setIGRCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup.update (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setFavoriteVehicleCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setLevelsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setXPBonusCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setNationsCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setFreeXpReserveCriteria (Runtime class dictionary)
- gui.filters.carousel_filter.BasicCriteriesGroup - **DECLARES_METHOD** -> gui.filters.carousel_filter.BasicCriteriesGroup._setEarnCrystalsCriteria (Runtime class dictionary)