# gui.impl.lobby.dialogs.model_managers.balance_model_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.model_managers.balance_model_manager
- **Objects:** 75
- **Updated:** 2026-12-02 11:11:49

## Objects

### gui.impl.lobby.dialogs.model_managers.balance_model_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/model_managers/balance_model_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BalanceModelManager", 
    "CONST_CONTAINER", 
    "CommonBalanceContentModel", 
    "Currency", 
    "CurrencyItemModel", 
    "CurrencyStatus", 
    "IGuiLoader", 
    "IItemsCache", 
    "IWalletController", 
    "NumberFormatType", 
    "TOOLTIPS_CONSTANTS", 
    "ValuePrice", 
    "_logger", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BalanceModelManager__CURRENCY_FORMATTER", 
    "_BalanceModelManager__SPECIAL_TOOLTIPS", 
    "_BalanceModelManager__addCurrency", 
    "_BalanceModelManager__currencyIndexes", 
    "_BalanceModelManager__getCurrencyFormat", 
    "_BalanceModelManager__gui", 
    "_BalanceModelManager__isGoldAutoPurchaseEnabled", 
    "_BalanceModelManager__itemsCache", 
    "_BalanceModelManager__onCurrencyUpdated", 
    "_BalanceModelManager__onFreeXpUpdated", 
    "_BalanceModelManager__onMoneyUpdated", 
    "_BalanceModelManager__onWalletChanged", 
    "_BalanceModelManager__stats", 
    "_BalanceModelManager__viewModel", 
    "_BalanceModelManager__wallet", 
    "start", 
    "stop", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__addCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__getCurrencyFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onCurrencyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onFreeXpUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencies)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "currency", 
    "getCurrencyType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.currency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCurrency", 
    "getSpecialTooltip", 
    "getValue", 
    "setCurrency", 
    "setSpecialTooltip", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getSpecialTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setSpecialTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "AVAILABLE", 
    "IN_PROGRESS", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader"
}

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.NumberFormatType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GOLD", 
    "INTEGRAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "CUSTOM", 
    "EXP", 
    "FREE_XP", 
    "GOLD", 
    "_initialize", 
    "getIcon", 
    "getNotEnough", 
    "getType", 
    "getValue", 
    "setIcon", 
    "setNotEnough", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getNotEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setNotEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.model_managers.balance_model_manager._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.dialogs.model_managers.balance_model_manager.g_clientUpdateManager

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

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

## Relationships

- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getCurrency (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setCurrency (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.getSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CurrencyItemModel.setSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.stop (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onFreeXpUpdated (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__onCurrencyUpdated (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__addCurrency (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager.start (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.BalanceModelManager._BalanceModelManager__getCurrencyFormat (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setNotEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setType (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getIcon (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.getNotEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.ValuePrice.setIcon (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.NumberFormatType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.currency (Runtime property descriptor)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.model_managers.balance_model_manager.CommonBalanceContentModel.getCurrencyType (Runtime class dictionary)