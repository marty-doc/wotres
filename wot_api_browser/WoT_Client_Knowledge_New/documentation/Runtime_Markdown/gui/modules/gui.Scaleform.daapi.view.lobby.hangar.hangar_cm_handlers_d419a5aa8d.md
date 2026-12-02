# gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:29

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/hangar_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AbstractContextMenuHandler", 
    "AccountSettings", 
    "BigWorld", 
    "CM_BUY_COLOR", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "HangarVehicleEvent", 
    "IEpicBattleMetaGameController", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILobbyContext", 
    "ITradeInController", 
    "IVehicleComparisonBasket", 
    "IVehiclePlaylistsController", 
    "IWotPlusController", 
    "ItemsActionsFactory", 
    "MENU", 
    "MODULE", 
    "NATION_CHANGE_VIEWED", 
    "SimpleVehicleCMHandler", 
    "TYPE_CHECKING", 
    "TechnicalMaintenanceCMHandler", 
    "UNDEFINED_ITEM_CD", 
    "VEHICLE", 
    "VehicleBuyActionTypes", 
    "VehicleContextMenuHandler", 
    "VehicleFavoriteProcessor", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "getLogger", 
    "getTradeInVehiclesUrl", 
    "prbDispatcherProperty", 
    "shared_events", 
    "showShop", 
    "showTelecomRentalPage"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AbstractContextMenuHandler__makeOptDataDefaults", 
    "_clearFlashValues", 
    "_dispatchChanges", 
    "_generateOptions", 
    "_initFlashValues", 
    "_makeItem", 
    "_makeSeparator", 
    "app", 
    "cmProxy", 
    "fini", 
    "getCMInfo", 
    "getOptions", 
    "makeItem", 
    "onOptionSelect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (optInitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._dispatchChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._makeSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.cmProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.getCMInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.getOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.makeItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.CM_BUY_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13347959

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.HangarVehicleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_CONTEXT_MENU_CLICKED", 
    "ON_HERO_TANK_DESTROY", 
    "ON_HERO_TANK_LOADED", 
    "ON_PLATOON_TANK_DESTROY", 
    "ON_PLATOON_TANK_LOADED", 
    "PLATOON_TANK_MARKER", 
    "SELECT_VEHICLE_IN_HANGAR"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket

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

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.clearModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.createPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.deletePlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.discardModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.generateId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.getPlaylistDataByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.initPlayLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.iterPlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.saveModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, val)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.simplePlayListParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pStrData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.updateModifiedPlaylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plStrID, playlistData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MODULE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BUY_AND_EQUIP", 
    "CANCEL_BUY", 
    "EQUIP", 
    "INFO", 
    "SELL", 
    "UNLOAD", 
    "UNLOCK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.NATION_CHANGE_VIEWED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nation_change_viewed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_generateOptions", 
    "buyVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "itemsCache", 
    "sellVehicle", 
    "showVehicleInfo", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.buyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.getVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.sellVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.showVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.showVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "itemsCache", 
    "resetSlot", 
    "showModuleInfo"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler.resetSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler.showModuleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VEHICLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BLUEPRINT", 
    "BUY", 
    "CHECK", 
    "COMPARE", 
    "CREATE_PLAYLIST", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFO", 
    "MANAGE_PLAYLISTS", 
    "NATION_CHANGE", 
    "POST_PROGRESSION", 
    "PREVIEW", 
    "REMOVE", 
    "RENEW", 
    "RESEARCH", 
    "SELECT", 
    "SELL", 
    "STATS", 
    "TELECOM_RENT", 
    "UNCHECK", 
    "UNLOCK", 
    "VEH_SKILL_TREE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleBuyActionTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BUY", 
    "DEFAULT", 
    "RENT", 
    "RESTORE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_VehicleContextMenuHandler__favoriteVehicle", 
    "_VehicleContextMenuHandler__hangarGuiCtrl", 
    "_VehicleContextMenuHandler__vehiclePlaylistsCtrl", 
    "_clearFlashValues", 
    "_comparisonBasket", 
    "_epicController", 
    "_generateOptions", 
    "_initFlashValues", 
    "_lobbyContext", 
    "_manageVehCompareOptions", 
    "_tradeInController", 
    "_wotPlusController", 
    "changeVehicleNation", 
    "checkFavoriteVehicle", 
    "compareVehicle", 
    "getVehCD", 
    "getVehInvID", 
    "goToCollection", 
    "prbDispatcher", 
    "showManagePlaylists", 
    "showPostProgression", 
    "showTelecomRent", 
    "showVehSkillTree", 
    "showVehicleExchange", 
    "toResearch", 
    "uncheckFavoriteVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._VehicleContextMenuHandler__favoriteVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._manageVehCompareOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.changeVehicleNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.checkFavoriteVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.compareVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.getVehCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.goToCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showManagePlaylists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showTelecomRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showVehSkillTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showVehicleExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.toResearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.uncheckFavoriteVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleFavoriteProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.getTradeInVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleFavoriteProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.HangarVehicleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.getVehCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.showVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.showVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.sellVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler.buyVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VEHICLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleBuyActionTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.checkFavoriteVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showVehicleExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showTelecomRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.toResearch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.uncheckFavoriteVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showManagePlaylists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.changeVehicleNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showVehSkillTree (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.showPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.goToCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.getVehCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.getVehInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._VehicleContextMenuHandler__favoriteVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler._manageVehCompareOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.VehicleContextMenuHandler.compareVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler.resetSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.TechnicalMaintenanceCMHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.onOptionSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._AbstractContextMenuHandler__makeOptDataDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._makeSeparator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.getOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._dispatchChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.getCMInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler.cmProxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._makeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AbstractContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getTier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.MODULE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)