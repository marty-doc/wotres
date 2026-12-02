# gui.Scaleform.daapi.view.lobby.storage.inhangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inhangar
- **Objects:** 164
- **Updated:** 2026-12-02 11:01:59

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inhangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettings", 
    "CarouselDataProvider", 
    "CriteriesGroup", 
    "EventCriteriesGroup", 
    "GUI_NATIONS_ORDER_INDEX", 
    "REQ_CRITERIA", 
    "STORAGE_VEHICLES_CAROUSEL_FILTER_1", 
    "SessionCarouselFilter", 
    "StorageCarouselDataProvider", 
    "StorageCarouselFilter", 
    "VEHICLE_LEVELS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "_ShortNameVehiclesCriteriesGroup", 
    "absolute_import", 
    "all_vehicles_tab", 
    "constants", 
    "getStorageVehicleVo", 
    "in_hangar_view", 
    "inhangar_cm_handlers", 
    "isStorageSessionTimeout", 
    "makeSearchableString", 
    "nations", 
    "rent_vehicles_tab", 
    "restore_vehicles_tab", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_CarouselDataProvider__resetSortedIndices", 
    "_CarouselDataProvider__updateCurrentVehicle", 
    "_addCriteria", 
    "_addVehicleItemsByCriteria", 
    "_battleRoyaleController", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_dispose", 
    "_filterByIndices", 
    "_getAdditionalItemsIndexes", 
    "_getCachedSortedIndices", 
    "_getCurrentVehicles", 
    "_getFilteredVehicles", 
    "_getFrontAdditionalItemsIndexes", 
    "_getSortedIndices", 
    "_getVehicleStats", 
    "_populate", 
    "_setBaseCriteria", 
    "_syncRandomStats", 
    "_updateVehicleItems", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "filter", 
    "findVehicleFilteredIndex", 
    "fini", 
    "getCurrentVehiclesCount", 
    "getRentPromotionVehiclesCount", 
    "getTotalVehiclesCount", 
    "hasBattleRoyaleVehicles", 
    "hasEventVehicles", 
    "hasRentedVehicles", 
    "pyGetSelectedIdx", 
    "selectVehicle", 
    "setShowStats", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._CarouselDataProvider__resetSortedIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._addCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._addVehicleItemsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._buildVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._filterByIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getCachedSortedIndices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getCurrentVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getFilteredVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getFrontAdditionalItemsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getSortedIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._syncRandomStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._updateVehicleItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.findVehicleFilteredIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.getCurrentVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.getRentPromotionVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.getTotalVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.hasBattleRoyaleVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.hasEventVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.hasRentedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.selectVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filteredIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.setShowStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showVehicleStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.STORAGE_VEHICLES_CAROUSEL_FILTER_1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STORAGE_CAROUSEL_FILTER_1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter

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

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.filterDefaults

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.isDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.reset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildVehicle", 
    "_getVehicleStats", 
    "_setBaseCriteria", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "load"
  ], 
  "bases": [
    "gui.filters.carousel_filter.SessionCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup.isApplicableFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.getStorageVehicleVo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.isStorageSessionTimeout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.makeSearchableString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inputString)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.in_hangar_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter - **INHERITS** -> gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.filterDefaults (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.SessionCarouselFilter.isDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.EventCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.restore_vehicles_tab (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.criteria (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup - **INHERITS** -> gui.filters.carousel_filter.CriteriesGroup (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar._ShortNameVehiclesCriteriesGroup.isApplicableFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.all_vehicles_tab (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.hasEventVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._filterByIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.hasBattleRoyaleVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._syncRandomStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getCurrentVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getFilteredVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._CarouselDataProvider__resetSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._updateVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.findVehicleFilteredIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.selectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getCachedSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.setShowStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.getRentPromotionVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.getTotalVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._addVehicleItemsByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.CarouselDataProvider._getSortedIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)