# gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers
- **Objects:** 271
- **Updated:** 2026-12-02 11:02:00

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/inhangar_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AccountSettings", 
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITradeInController", 
    "IVehicleComparisonBasket", 
    "ItemsActionsFactory", 
    "NATION_CHANGE_VIEWED", 
    "SequenceIDGenerator", 
    "UNDEFINED_ITEM_CD", 
    "VehiclesRegularCMHandler", 
    "VehiclesRentedCMHandler", 
    "VehiclesRestoreCMHandler", 
    "_canAddToComparisonBasket", 
    "_canGoToStats", 
    "absolute_import", 
    "dependency", 
    "enoughCreditsForRestore", 
    "getTradeInVehiclesUrl", 
    "getVehicleRestoreInfo", 
    "option", 
    "shared_events", 
    "showShop"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.CMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.CM_BUY_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13347959

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._makeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.NATION_CHANGE_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nation_change_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehiclesRegularCMHandler__canNationChange", 
    "_VehiclesRegularCMHandler__canSell", 
    "_VehiclesRegularCMHandler__canTradeOff", 
    "_VehiclesRegularCMHandler__comparisonBasket", 
    "_VehiclesRegularCMHandler__isNationChangeAvailable", 
    "_VehiclesRegularCMHandler__isReadyToTradeOff", 
    "_VehiclesRegularCMHandler__isVehicleCollectorAvailable", 
    "_VehiclesRegularCMHandler__itemsCache", 
    "_VehiclesRegularCMHandler__lobbyContext", 
    "_VehiclesRegularCMHandler__sqGen", 
    "_VehiclesRegularCMHandler__tradeInController", 
    "_getOptionCustomData", 
    "addToCompare", 
    "changeNation", 
    "exchange", 
    "goToCollection", 
    "goToStats", 
    "sell", 
    "showInHangar", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canNationChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canTradeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isNationChangeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isReadyToTradeOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isVehicleCollectorAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.addToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.changeNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.sell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehiclesRentedCMHandler__canBuy", 
    "_VehiclesRentedCMHandler__canRemove", 
    "_VehiclesRentedCMHandler__comparisonBasket", 
    "_VehiclesRentedCMHandler__epicController", 
    "_VehiclesRentedCMHandler__itemsCache", 
    "_VehiclesRentedCMHandler__sqGen", 
    "_getOptionCustomData", 
    "addToCompare", 
    "buy", 
    "goToStats", 
    "remove", 
    "showInHangar", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.addToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.goToStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesRestoreCMHandler__canRestore", 
    "_VehiclesRestoreCMHandler__comparisonBasket", 
    "_VehiclesRestoreCMHandler__itemsCache", 
    "_VehiclesRestoreCMHandler__sqGen", 
    "_getOptionCustomData", 
    "addToCompare", 
    "goToStats", 
    "restore", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._VehiclesRestoreCMHandler__canRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.addToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.goToStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers._canAddToComparisonBasket

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers._canGoToStats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.enoughCreditsForRestore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (restoreCreditsPrice, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.getTradeInVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.getVehicleRestoreInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.goToStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canRemove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.showInHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRentedCMHandler._VehiclesRentedCMHandler__canBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.restore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.goToStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler._VehiclesRestoreCMHandler__canRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRestoreCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.changeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.goToCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isReadyToTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canTradeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__canNationChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.addToCompare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isVehicleCollectorAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler.showInHangar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.VehiclesRegularCMHandler._VehiclesRegularCMHandler__isNationChangeAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.inhangar_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)