# gui.impl.lobby.exchange.discount_info_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.exchange.discount_info_tooltip
- **Objects:** 85
- **Updated:** 2026-12-02 11:12:02

## Objects

### gui.impl.lobby.exchange.discount_info_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/exchange/discount_info_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "CurrencyType", 
    "DiscountInfoTooltip", 
    "EVENT_BUS_SCOPE", 
    "EXCHANGE_RATE_NAME_TO_CURRENCIES", 
    "ExchangeDiscountTooltipModel", 
    "ExchangeRate", 
    "ExchangeRateShowFormat", 
    "IExchangeRatesWithDiscountsProvider", 
    "LimitedDiscountInfoTooltip", 
    "LimitedExchangeDiscountTooltipModel", 
    "MAX_SHOW_DISCOUNTS_INDEX", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "dependency", 
    "events", 
    "fillAllDiscountsModel", 
    "getAllLimitedDiscountsAmount", 
    "logging", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CREDITS", 
    "FREEXP", 
    "GOLD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_DiscountInfoTooltip__exchangeRateProvider", 
    "_DiscountInfoTooltip__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "commonRate", 
    "defaultRate", 
    "discount", 
    "exchangeRate", 
    "personalDiscountRate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._DiscountInfoTooltip__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.commonRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.defaultRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.discount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.personalDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "commonExchangeRate", 
    "defaultExchangeRate", 
    "getCommonExchangeRateType", 
    "getCurrencyTypeFrom", 
    "getCurrencyTypeTo", 
    "getDefaultExchangeRateType", 
    "getIsTemporary", 
    "getPersonalExchangeRateType", 
    "personalExchangeRate", 
    "setCurrencyTypeFrom", 
    "setCurrencyTypeTo", 
    "setIsTemporary"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.commonExchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.defaultExchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCommonExchangeRateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getDefaultExchangeRateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getIsTemporary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getPersonalExchangeRateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.personalExchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setIsTemporary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExchangeRate(goldRateValue, resourceRateValue)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "goldRateValue", 
    "resourceRateValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeRate object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeRate object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_LimitedDiscountInfoTooltip__updateSelectedAmount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getListeners", 
    "_update", 
    "commonRate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.commonRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAllDiscountsLimitsAmount", 
    "getDiscounts", 
    "getDiscountsType", 
    "setAllDiscountsLimitsAmount", 
    "setDiscounts"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.exchange.exchange_discount_tooltip_model.ExchangeDiscountTooltipModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getAllDiscountsLimitsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscountsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setAllDiscountsLimitsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.MAX_SHOW_DISCOUNTS_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.exchange.discount_info_tooltip._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.exchange.discount_info_tooltip.fillAllDiscountsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.getAllLimitedDiscountsAmount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (allDiscounts)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.exchange.discount_info_tooltip.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.defaultRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.personalDiscountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.discount (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._DiscountInfoTooltip__updateData (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._make (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.goldRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._replace (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._asdict (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.resourceRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeFrom (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeTo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.personalExchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeTo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeFrom (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.commonExchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getPersonalExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getIsTemporary (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getDefaultExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCommonExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setIsTemporary (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.defaultExchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat._member_type_ (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip - **INHERITS** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._getListeners (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.exchange.exchange_discount_tooltip_model.ExchangeDiscountTooltipModel (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscountsType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getAllDiscountsLimitsAmount (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setAllDiscountsLimitsAmount (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setDiscounts (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)