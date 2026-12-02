# gui.impl.dialogs.sub_views.top_right.money_balance

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.sub_views.top_right.money_balance
- **Objects:** 92
- **Updated:** 2026-12-02 11:06:17

## Objects

### gui.impl.dialogs.sub_views.top_right.money_balance

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/sub_views/top_right/money_balance.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "Currency", 
    "CurrencyType", 
    "DialogTemplateTooltip", 
    "IItemsCache", 
    "IWalletController", 
    "MoneyBalance", 
    "MoneyBalanceViewModel", 
    "NO_WGM_TOOLTIP_DATA", 
    "R", 
    "SimpleTooltipContent", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "createBackportTooltipContent", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCurrencyTooltipAlias", 
    "partial", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency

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

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.Currency"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.Currency"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.Currency"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType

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

### gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DialogTemplateTooltip__isBackportTooltip", 
    "_DialogTemplateTooltip__tooltipFactory", 
    "_DialogTemplateTooltip__updateTooltipType", 
    "_DialogTemplateTooltip__viewModel", 
    "dispose", 
    "initialize", 
    "isBackportTooltip", 
    "tooltipFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.isBackportTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.tooltipFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache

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

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController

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

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_MoneyBalance__WGMAvailableTooltipFactory", 
    "_MoneyBalance__WGMNotAvailableTooltipFactory", 
    "_MoneyBalance__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currenciesList", 
    "_finalize", 
    "_initTooltips", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "_stats", 
    "_tooltips", 
    "_updateModel", 
    "_wallet", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__setStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._initTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._moneyChangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "creditsTooltip", 
    "crystalsTooltip", 
    "equipCoinTooltip", 
    "freeExpTooltip", 
    "getCredits", 
    "getCreditsTooltipType", 
    "getCrystals", 
    "getCrystalsTooltipType", 
    "getEquipCoin", 
    "getEquipCoinTooltipType", 
    "getFreeExp", 
    "getFreeExpTooltipType", 
    "getGold", 
    "getGoldTooltipType", 
    "getIsWGMAvailable", 
    "goldTooltip", 
    "setCredits", 
    "setCrystals", 
    "setEquipCoin", 
    "setFreeExp", 
    "setGold", 
    "setIsWGMAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.creditsTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.crystalsTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.equipCoinTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.freeExpTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCreditsTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystalsTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoinTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExpTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGoldTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getIsWGMAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.goldTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCredits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCrystals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setEquipCoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setFreeExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setIsWGMAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.R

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

### gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, body, note, alert)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl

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

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings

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

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.createBackportTooltipContent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.top_right.money_balance.g_clientUpdateManager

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

### gui.impl.dialogs.sub_views.top_right.money_balance.getCurrencyTooltipAlias

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.dialogs.sub_views.top_right.money_balance.partial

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

## Relationships

- gui.impl.dialogs.sub_views.top_right.money_balance.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType._member_type_ (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCredits (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setEquipCoin (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.freeExpTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExp (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExpTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGoldTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.crystalsTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystalsTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setIsWGMAvailable (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystals (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoinTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setFreeExp (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.goldTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setGold (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getIsWGMAvailable (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.creditsTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGold (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.equipCoinTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCrystals (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoin (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCredits (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCreditsTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.Currency.convertExternal (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.top_right.money_balance - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.status (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.dispose (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.tooltipFactory (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip - **DECLARES_METHOD** -> gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip - **DECLARES_PROPERTY** -> gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.isBackportTooltip (Runtime property descriptor)