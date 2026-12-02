# gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type
- **Objects:** 188
- **Updated:** 2026-12-02 11:02:02

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_type.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettings", 
    "FiltrableInventoryCategoryByTypeTabView", 
    "FiltrableRegularCategoryByTypeTabView", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "ILobbyContext", 
    "IN_GROUP_SORT_KEYS", 
    "ItemsWithTypeFilterTabViewMeta", 
    "PyResAccessor", 
    "R", 
    "REQ_CRITERIA", 
    "SwitchState", 
    "TABS_SORT_ORDER", 
    "UNDEFINED_ITEM_CD", 
    "absolute_import", 
    "backport", 
    "copy", 
    "dependency", 
    "filter", 
    "makeTooltip", 
    "processFilterEntry", 
    "showBattleBoosterSellDialog", 
    "showSellDialog", 
    "storage_helpers", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_FiltrableInventoryCategoryByTypeTabView__loadFilters", 
    "_FiltrableInventoryCategoryByTypeTabView__onCacheResync", 
    "_FiltrableInventoryCategoryByTypeTabView__saveFilters", 
    "_FiltrableInventoryCategoryByTypeTabView__updateFilterCounter", 
    "_FiltrableInventoryCategoryByTypeTabView__updateScreen", 
    "_FiltrableInventoryCategoryByTypeTabView__updateUI", 
    "_buildItems", 
    "_dispose", 
    "_getClientSectionKey", 
    "_getFilteredCriteria", 
    "_getInitFilterItems", 
    "_getItemSortKey", 
    "_getTypeFilters", 
    "_getVO", 
    "_getVoList", 
    "_initFilter", 
    "_parseLoadedFilters", 
    "_populate", 
    "_prepareDataForFilterSaving", 
    "_shouldShowCounter", 
    "containItemType", 
    "filterItems", 
    "onFiltersChange", 
    "resetFilter", 
    "sellItem", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ItemsWithTypeFilterTabViewMeta.ItemsWithTypeFilterTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__loadFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__saveFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateFilterCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getClientSectionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getFilteredCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getInitFilterItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getTypeFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getVoList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._initFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._parseLoadedFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._prepareDataForFilterSaving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._shouldShowCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.containItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.onFiltersChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemList", 
    "_lobbyContext"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView._getItemList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_initTypeFilterS", 
    "as_resetFilterS", 
    "as_updateCounterS", 
    "navigateToStore", 
    "onFiltersChange", 
    "resetFilter", 
    "sellItem", 
    "upgradeItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.as_initTypeFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeFiltersVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.as_resetFilterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.as_updateCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shouldShow, displayString, isZeroCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.navigateToStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.onFiltersChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.resetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.sellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.upgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.dyn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.exists

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.isValid

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.num

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.SwitchState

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.SwitchState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.SwitchState"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.filter"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.processFilterEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, field, calculator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.showBattleBoosterSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.showSellDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ItemsWithTypeFilterTabViewMeta.ItemsWithTypeFilterTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._shouldShowCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getInitFilterItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._parseLoadedFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__saveFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getClientSectionKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._prepareDataForFilterSaving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getFilteredCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._initFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getTypeFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__updateFilterCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView._FiltrableInventoryCategoryByTypeTabView__loadFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.SwitchState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.SwitchState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.SwitchState._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.as_updateCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.as_resetFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.as_initTypeFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.resetFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.upgradeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.navigateToStore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ItemsWithTypeFilterTabViewMeta.onFiltersChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.isValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.exists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.keys (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.dyn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.num (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.values (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.PyResAccessor.length (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.storage.storage_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableInventoryCategoryByTypeTabView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.FiltrableRegularCategoryByTypeTabView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.filter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.filter.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inventory.filters.filter_by_type.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)