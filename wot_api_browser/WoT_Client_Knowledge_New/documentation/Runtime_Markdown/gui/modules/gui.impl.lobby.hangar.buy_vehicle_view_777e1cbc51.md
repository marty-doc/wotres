# gui.impl.lobby.hangar.buy_vehicle_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.buy_vehicle_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:06

## Objects

### gui.impl.lobby.hangar.buy_vehicle_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/buy_vehicle_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 107, 
  "attribute_names": [
    "AccountSettings", 
    "BackportPopOverContent", 
    "BackportTooltipWindow", 
    "BigWorld", 
    "BuyVehicleOptionModel", 
    "BuyVehicleView", 
    "BuyVehicleViewModel", 
    "BuyVehicleWindow", 
    "CONST_CONTAINER", 
    "Currency", 
    "CurrencySize", 
    "CurrencyType", 
    "CurrencyViewModel", 
    "DIALOG_BUTTON_ID", 
    "EVENT_BUS_SCOPE", 
    "EasyTankEquip", 
    "EventSystemEntity", 
    "GUI_ITEM_TYPE", 
    "I18nConfirmDialogMeta", 
    "IItemsCache", 
    "IPrbListener", 
    "IRentalsController", 
    "IRestoreController", 
    "ISoundEventChecker", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_PRICE_ZERO", 
    "ITradeInController", 
    "IWalletController", 
    "ItemPrice", 
    "List", 
    "LoadViewEvent", 
    "LobbyWindow", 
    "Money", 
    "MoneyBalance", 
    "NamedTuple", 
    "OpenLinkEvent", 
    "OptionState", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "R", 
    "REQ_CRITERIA", 
    "SFViewLoadParams", 
    "SYSTEM_MESSAGES", 
    "Settings", 
    "ShopBuyVehicleMetricsLogger", 
    "ShopEvent", 
    "ShopLogItemStates", 
    "SoftException", 
    "SystemMessages", 
    "TYPE_CHECKING", 
    "UNDEFINED_ITEM_CD", 
    "VEHICLE_TAGS", 
    "VIEW_ALIAS", 
    "VehicleBuyActionTypes", 
    "VehicleBuyEvent", 
    "VehicleBuyer", 
    "VehicleOptions", 
    "VehicleRenter", 
    "VehicleRestoreProcessor", 
    "VehicleSlotBuyer", 
    "VehicleTradeInProcessor", 
    "ViewEvent", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "ZERO_MONEY", 
    "_COLLECTIBLE_VEHICLE_TUTORIAL", 
    "_ConsumableTagsInfo", 
    "_RentPopoverData", 
    "_TooltipExtraData", 
    "_TradeInPopoverData", 
    "_VP_SHOW_PREVIOUS_SCREEN_ON_SUCCESS_ALIASES", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "args2params", 
    "backport", 
    "constants", 
    "createPopOverData", 
    "createTooltipData", 
    "decorators", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "fillVehicleModel", 
    "first", 
    "g_eventBus", 
    "g_playerEvents", 
    "getCollectibleVehiclesInInventory", 
    "getItemPriceCurrencies", 
    "logging", 
    "namedtuple", 
    "neutral", 
    "parseRentID", 
    "partial", 
    "showBuyGoldForVehicleWebOverlay", 
    "showI18nConfirmDialog", 
    "showTradeOffOverlay", 
    "showVehicleReceivedResultMessages"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Social Features and Communication

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BackportPopOverContent__appLoader", 
    "_BackportPopOverContent__onPopOverDestroy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIsPriceVisible", 
    "getName", 
    "getOptionState", 
    "getPriceType", 
    "getTitle", 
    "getTooltipType", 
    "price", 
    "setIcon", 
    "setIsPriceVisible", 
    "setName", 
    "setOptionState", 
    "setTitle", 
    "tooltip"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIsPriceVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setOptionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 118, 
  "attribute_names": [
    "_BuyVehicleView__CREW_NOT_SELECTED_IDX", 
    "_BuyVehicleView__REPAIR_KIT_CONFIG_INDEX", 
    "_BuyVehicleView__actionType", 
    "_BuyVehicleView__canBuyConsumables", 
    "_BuyVehicleView__confirmGoldPrice", 
    "_BuyVehicleView__consumablesConfig", 
    "_BuyVehicleView__createAmmoOptionModel", 
    "_BuyVehicleView__createConsumablesOptionModel", 
    "_BuyVehicleView__createCrewOptionModel", 
    "_BuyVehicleView__createOptionModel", 
    "_BuyVehicleView__createSlotOptionModel", 
    "_BuyVehicleView__crewPrice", 
    "_BuyVehicleView__destroyWindow", 
    "_BuyVehicleView__fillBuyButtonLabel", 
    "_BuyVehicleView__fillInfo", 
    "_BuyVehicleView__fillOptions", 
    "_BuyVehicleView__fillPriceModel", 
    "_BuyVehicleView__fillRentInfo", 
    "_BuyVehicleView__fillTitle", 
    "_BuyVehicleView__fillTotalPrice", 
    "_BuyVehicleView__fillTradeInInfo", 
    "_BuyVehicleView__getAmmoIsAvailable", 
    "_BuyVehicleView__getAmmoItemPrice", 
    "_BuyVehicleView__getBackportTooltipData", 
    "_BuyVehicleView__getConsumable", 
    "_BuyVehicleView__getCrewIsAvailable", 
    "_BuyVehicleView__getObtainVehicleProcessor", 
    "_BuyVehicleView__getRestoreVehicleProcessor", 
    "_BuyVehicleView__getSlotIsAvailable", 
    "_BuyVehicleView__getTotalItemPrice", 
    "_BuyVehicleView__getTradeInCTX", 
    "_BuyVehicleView__getVehiclePrice", 
    "_BuyVehicleView__hasFreePremiumCrew", 
    "_BuyVehicleView__hasFreeSlots", 
    "_BuyVehicleView__hasTradeInWidget", 
    "_BuyVehicleView__inNationID", 
    "_BuyVehicleView__isAvailablePrice", 
    "_BuyVehicleView__isBuying", 
    "_BuyVehicleView__isGoldAutoPurchaseEnabled", 
    "_BuyVehicleView__isPurchaseCurrencyAvailable", 
    "_BuyVehicleView__isRentVisible", 
    "_BuyVehicleView__isRenting", 
    "_BuyVehicleView__isRestore", 
    "_BuyVehicleView__isToggleRentAndTradeInState", 
    "_BuyVehicleView__isTradeIn", 
    "_BuyVehicleView__isValidTradeOffSelected", 
    "_BuyVehicleView__itemsCache", 
    "_BuyVehicleView__moneyBalanceWidget", 
    "_BuyVehicleView__nationID", 
    "_BuyVehicleView__onBuyBtnClick", 
    "_BuyVehicleView__onClearTradeInVehicleToSell", 
    "_BuyVehicleView__onClientUpdated", 
    "_BuyVehicleView__onDisclaimerClick", 
    "_BuyVehicleView__onItemCacheSyncCompleted", 
    "_BuyVehicleView__onOptionClick", 
    "_BuyVehicleView__onRentTermSelected", 
    "_BuyVehicleView__onRestoreChange", 
    "_BuyVehicleView__onSelectTradeInVehicleToSell", 
    "_BuyVehicleView__onSuccess", 
    "_BuyVehicleView__onTradeInConfirmed", 
    "_BuyVehicleView__onTradeInVehicleToSellSelected", 
    "_BuyVehicleView__onWalletStatusChanged", 
    "_BuyVehicleView__onWindowClose", 
    "_BuyVehicleView__previousAlias", 
    "_BuyVehicleView__processReturnCallback", 
    "_BuyVehicleView__purchaseInProgress", 
    "_BuyVehicleView__rentals", 
    "_BuyVehicleView__requestForMoneyObtain", 
    "_BuyVehicleView__requestForMoneyObtainImpl", 
    "_BuyVehicleView__restore", 
    "_BuyVehicleView__returnAlias", 
    "_BuyVehicleView__returnCallback", 
    "_BuyVehicleView__selectedCardIdx", 
    "_BuyVehicleView__selectedOptions", 
    "_BuyVehicleView__selectedRentID", 
    "_BuyVehicleView__selectedRentIdx", 
    "_BuyVehicleView__setConsumables", 
    "_BuyVehicleView__shop", 
    "_BuyVehicleView__showVehicleInHangar", 
    "_BuyVehicleView__soundEventChecker", 
    "_BuyVehicleView__startTutorial", 
    "_BuyVehicleView__stats", 
    "_BuyVehicleView__tooltipPriceData", 
    "_BuyVehicleView__tradeIn", 
    "_BuyVehicleView__tradeInInProgress", 
    "_BuyVehicleView__tradeInProgress", 
    "_BuyVehicleView__tradeInVehicleToSell", 
    "_BuyVehicleView__uiMetricsLogger", 
    "_BuyVehicleView__updateBuyBtnData", 
    "_BuyVehicleView__updateFreePremiumCrew", 
    "_BuyVehicleView__updateIsEnoughStatus", 
    "_BuyVehicleView__usePreviousAlias", 
    "_BuyVehicleView__vehicle", 
    "_BuyVehicleView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_onLoading", 
    "consumablesPrice", 
    "consumablesToBuy", 
    "createPopOverContent", 
    "createToolTip", 
    "isWithAmmo", 
    "isWithConsumables", 
    "isWithCrew", 
    "isWithSlot", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__canBuyConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createAmmoOptionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createConsumablesOptionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createCrewOptionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createOptionModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createSlotOptionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__destroyWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillBuyButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, priceModel, itemPrice, tooltipKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillRentInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTradeInInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getCrewIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getObtainVehicleProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getRestoreVehicleProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getSlotIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTotalItemPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTradeInCTX

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getVehiclePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasFreeSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasTradeInWidget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isAvailablePrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isBuying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isPurchaseCurrencyAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRentVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRenting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRestore

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isToggleRentAndTradeInState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isValidTradeOffSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onBuyBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClearTradeInVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onDisclaimerClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onItemCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onOptionClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRentTermSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRestoreChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSelectTradeInVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInVehicleToSellSelected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__processReturnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtainImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__setConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__showVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__startTutorial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateBuyBtnData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateFreePremiumCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateIsEnoughStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesToBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithSlot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "ACTION_PRICE_TOOLTIP", 
    "BUYING_RENT_IDX", 
    "RENTAL_TERM_SELECTION_POPOVER", 
    "RENT_NOT_SELECTED_IDX", 
    "SELECTED_VEHICLE_TRADEOFF_TOOLTIP", 
    "TRADE_IN_INFO_NOT_AVAILABLE_TOOLTIP", 
    "TRADE_IN_INFO_TOOLTIP", 
    "TRADE_IN_STATE_NOT_AVAILABLE_TOOLTIP", 
    "VEHICLE_NOT_SELECTED_CD", 
    "VEHICLE_SELL_CONFIRMATION_POPOVER", 
    "_initialize", 
    "buyButtonTooltip", 
    "getBuyButtonLabel", 
    "getBuyButtonTooltipType", 
    "getHasDisclaimer", 
    "getHasTradeInGoldConfirmation", 
    "getHasTradeInVehiclesToSelect", 
    "getHasTradeInWidget", 
    "getIsBuyButtonEnabled", 
    "getIsRentAvailable", 
    "getIsRestore", 
    "getOptions", 
    "getOptionsType", 
    "getRentButtonLabel", 
    "getTitle", 
    "getTotalsType", 
    "getTradeInVehicleToSellType", 
    "getVehicleType", 
    "onBackClick", 
    "onBuyBtnClick", 
    "onClearTradeInVehicleToSell", 
    "onCloseBtnClick", 
    "onDisclaimerClick", 
    "onOptionClick", 
    "onSelectTradeInVehicleToSell", 
    "setBuyButtonLabel", 
    "setHasDisclaimer", 
    "setHasTradeInGoldConfirmation", 
    "setHasTradeInVehiclesToSelect", 
    "setHasTradeInWidget", 
    "setIsBuyButtonEnabled", 
    "setIsRentAvailable", 
    "setIsRestore", 
    "setOptions", 
    "setRentButtonLabel", 
    "setTitle", 
    "totals", 
    "tradeInVehicleToSell", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.buyButtonTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInGoldConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInVehiclesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsBuyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getRentButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTotalsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTradeInVehicleToSellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setBuyButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInGoldConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInVehiclesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInWidget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsBuyButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRentAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setRentButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.totals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.tradeInVehicleToSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG", 
    "LARGE", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "ELITEXP", 
    "EQUIPCOIN", 
    "FREEXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.EasyTankEquip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONSUMABLES_CARD_PRESET_SLOTS_ORDER", 
    "CONSUMABLES_CARD_SELECTED_PRESET_INDEX", 
    "EASY_TANK_EQUIP_SETTINGS", 
    "SHELLS_CARD_SELECTED_PRESET_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "lockPlayingSounds", 
    "unlockPlayingSounds"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.lockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.unlockPlayingSounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.OpenLinkEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.OptionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "WARNING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.OptionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.OptionState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Matchmaker and Matchmaking, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Platform and System Integration

### gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.UNDEFINED_ITEM_CD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VEHICLE_TAGS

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyActionTypes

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AMMO", 
    "CONSUMABLES", 
    "CREW", 
    "ORDER", 
    "SLOT", 
    "_VehicleOptions__FOR_SAVE", 
    "_VehicleOptions__SECTION_KEY", 
    "_VehicleOptions__ensureDataSectionExists", 
    "_validateValue", 
    "getDataSection", 
    "read", 
    "save", 
    "toggle", 
    "write"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._VehicleOptions__ensureDataSectionExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._validateValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Security and Validation, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.getDataSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.write

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleRenter__getRentPrice", 
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._VehicleRenter__getRentPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentID, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleTradeInProcessor__tradeIn", 
    "_getBuyingFunc", 
    "_getPluginsList", 
    "_getPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getBuyingFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ViewEvent__core", 
    "bbox", 
    "contentID", 
    "decoratorID", 
    "direction", 
    "eventType", 
    "getArgument", 
    "hasArgument", 
    "isOn", 
    "mouse", 
    "targetViewID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.bbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.contentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.decoratorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.getArgument

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.hasArgument

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.isOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.mouse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Controls and Input

### gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.targetViewID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_RentPopoverData(vehicleIntCD, selectedRentTerm)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "selectedRentTerm", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _RentPopoverData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _RentPopoverData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.selectedRentTerm

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.createPopOverData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.getCollectibleVehiclesInInventory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.getItemPriceCurrencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.neutral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.showBuyGoldForVehicleWebOverlay

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.showI18nConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.hangar.buy_vehicle_view.showTradeOffOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.buy_vehicle_view.showVehicleReceivedResultMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.buy_vehicle_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getSysMsgType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyer._getApplyingConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.OptionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.OptionState - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.OptionState._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.lockPlayingSounds (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ISoundEventChecker.unlockPlayingSounds (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BackportPopOverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.OpenLinkEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.EasyTankEquip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.selectedRentTerm (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._RentPopoverData.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyActionTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getSysMsgType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._VehicleRenter__getRentPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRenter._getApplyingConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleTradeInProcessor._getBuyingFunc (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.direction (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.getArgument (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.contentID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.decoratorID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.bbox (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.isOn (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.hasArgument (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.eventType (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.mouse (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewEvent.targetViewID (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInVehiclesToSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.tradeInVehicleToSell (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.buyButtonTooltip (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getOptionsType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setBuyButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.totals (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInWidget (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonTooltipType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsBuyButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasTradeInGoldConfirmation (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getHasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTotalsType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInGoldConfirmation (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getRentButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInVehiclesToSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setRentButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getTradeInVehicleToSellType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRentAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setHasTradeInWidget (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getBuyButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.setIsRentAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsRestore (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleViewModel.getIsBuyButtonEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.read (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._VehicleOptions__ensureDataSectionExists (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.toggle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.getDataSection (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions._validateValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.write (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleOptions.save (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getPluginsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._getSysMsgType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleRestoreProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencySize._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getConsumable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onBuyBtnClick (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__startTutorial (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isToggleRentAndTradeInState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__destroyWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithAmmo (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createConsumablesOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRestoreChange (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onDisclaimerClick (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isTradeIn (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onOptionClick (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtainImpl (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateFreePremiumCrew (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTotalItemPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithSlot (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasFreeSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__hasTradeInWidget (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoIsAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isPurchaseCurrencyAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createAmmoOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getCrewIsAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onRentTermSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getObtainVehicleProcessor (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isValidTradeOffSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithCrew (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSuccess (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onWindowClose (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onItemCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__requestForMoneyObtain (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateIsEnoughStatus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onSelectTradeInVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__updateBuyBtnData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClearTradeInVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRentVisible (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesToBuy (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getAmmoItemPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onTradeInVehicleToSellSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isBuying (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getTradeInCTX (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getVehiclePrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isAvailablePrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__processReturnCallback (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__setConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTotalPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillRentInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillBuyButtonLabel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__canBuyConsumables (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createCrewOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRenting (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__fillTradeInInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__isRestore (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__onClientUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.isWithConsumables (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getRestoreVehicleProcessor (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__getSlotIsAvailable (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__createSlotOptionModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView._BuyVehicleView__showVehicleInHangar (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleView.consumablesPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setOptionState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.price (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIsPriceVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getOptionState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.tooltip (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.getTooltipType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleOptionModel.setIsPriceVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleBuyEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._successHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._request (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.VehicleSlotBuyer._errorHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo.excludedTags (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._ConsumableTagsInfo.includedTags (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData.key (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._TooltipExtraData.itemType (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> Settings (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.List - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.List._gorg (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.reset (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.addItemState (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.onViewClosed (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopBuyVehicleMetricsLogger.clearItemStates (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getIsDiscount (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setDiscountValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getShowPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getSize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getIsEnough (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setShowPlus (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setIsDiscount (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setIsEnough (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getDiscountValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CurrencyViewModel.setSize (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData.tradeOffVehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._make (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData.confirmGoldPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view._TradeInPopoverData._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.addListener (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.removeRestriction (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.addRestriction (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.fireEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.EventSystemEntity.removeListener (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.gold (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.replace (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.apply (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.get (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.copy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money._copy (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.credits (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.items (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Money - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopLogItemStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ShopLogItemStates - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ShopLogItemStates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow._getParent (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.LobbyWindow.getInstances (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.hangar.buy_vehicle_view.BuyVehicleWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.price (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice - **DECLARES_METHOD** -> gui.impl.lobby.hangar.buy_vehicle_view.ItemPrice.isActionPrice (Runtime class dictionary)