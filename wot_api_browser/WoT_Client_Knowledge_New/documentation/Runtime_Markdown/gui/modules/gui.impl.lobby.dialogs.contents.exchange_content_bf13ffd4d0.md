# gui.impl.lobby.dialogs.contents.exchange_content

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.contents.exchange_content
- **Objects:** 108
- **Updated:** 2026-12-02 11:11:46

## Objects

### gui.impl.lobby.dialogs.contents.exchange_content

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/contents/exchange_content.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "Currency", 
    "CurrencyType", 
    "DiscountInfoTooltip", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "ExchangeContent", 
    "ExchangeContentResult", 
    "ExchangeDiscountView", 
    "ExchangeMoneyInfo", 
    "ExchangePanelModel", 
    "Exchanger", 
    "IItemsCache", 
    "IWalletController", 
    "LimitedDiscountInfoTooltip", 
    "PriceItemModel", 
    "R", 
    "SystemMessages", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getCurrencyValueFromType", 
    "getCurrentTime", 
    "getDiscountsRequiredForExchange", 
    "getRateNameFromCurrencies", 
    "handleAndRoundStepperInput", 
    "handleUserValuesInput", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showAllPersonalDiscountsWindow"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Currency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.contents.exchange_content.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip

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

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._DiscountInfoTooltip__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.commonRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.defaultRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.discount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.personalDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.EVENT_BUS_SCOPE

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

### gui.impl.lobby.dialogs.contents.exchange_content.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Enum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ExchangeContent__fillItemsModel", 
    "_ExchangeContent__fillRateModel", 
    "_ExchangeContent__onOpenAllDiscountsWindow", 
    "_ExchangeContent__onSelectedAmountChanged", 
    "_ExchangeContent__updateTooltipInformation", 
    "_ExchangeContent__validateCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getAvailableGoldAmount", 
    "_removeListeners", 
    "_updateDiscountInfo", 
    "createToolTipContent", 
    "exchange", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillItemsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromItemCount, toItemCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillRateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onOpenAllDiscountsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onSelectedAmountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__updateTooltipInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__validateCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._getAvailableGoldAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._updateDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "INVALID_VALUE", 
    "IS_OK", 
    "SERVER_ERROR", 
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

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ExchangeDiscountView__exchangeRatesProvider", 
    "_ExchangeDiscountView__setDiscountInfo", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_exchangeRate", 
    "_getDiscountInfo", 
    "_removeListeners", 
    "_updateDiscountInfo", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.common.components_presenter.BaseSubModelViewWithToolTips"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._getDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._updateDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ExchangeMoneyInfo__itemsCache", 
    "_ExchangeMoneyInfo__walletController", 
    "getMaxCount", 
    "getType", 
    "isAvailable", 
    "isEnough", 
    "updateItemModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.updateItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "exchangeRate", 
    "fromItem", 
    "getExchangeRateType", 
    "getFromItemType", 
    "getToItemType", 
    "toItem"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.fromItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getExchangeRateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getFromItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getToItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.toItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel"
}

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Exchanger__fromItemType", 
    "_Exchanger__submitter", 
    "_Exchanger__toItemType", 
    "calculateFromItemCount", 
    "calculateToItemCount", 
    "getCurrentRate", 
    "getDefaultRate", 
    "onUpdated", 
    "tryExchange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateFromItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toItemCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateToItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromItemCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getCurrentRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getDefaultRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.tryExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.Exchanger"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

**Additional Topics:** Entities and Components

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip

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

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.commonRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsEnough", 
    "getName", 
    "getValue", 
    "setIsEnough", 
    "setName", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getIsEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setIsEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.R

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

### gui.impl.lobby.dialogs.contents.exchange_content._logger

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

### gui.impl.lobby.dialogs.contents.exchange_content.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.dialogs.contents.exchange_content.getCurrencyValueFromType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.dialogs.contents.exchange_content.getCurrentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.getDiscountsRequiredForExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldExchangeAmount, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.getRateNameFromCurrencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.handleAndRoundStepperInput

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.lobby.dialogs.contents.exchange_content.handleUserValuesInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.lobby.dialogs.contents.exchange_content.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.exchange_content.showAllPersonalDiscountsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (exchangeRateType, selectedValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.dialogs.contents.exchange_content - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **INHERITS** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.exchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillRateModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__fillItemsModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__updateTooltipInformation (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._getAvailableGoldAmount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onSelectedAmountChanged (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__validateCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContent._ExchangeContent__onOpenAllDiscountsWindow (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.toItem (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getFromItemType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.fromItem (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangePanelModel.getToItemType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.CurrencyType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.getMaxCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.updateItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeMoneyInfo.isAvailable (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.setIsEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getValue (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel.getIsEnough (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.PriceItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **INHERITS** -> gui.impl.common.components_presenter.BaseSubModelViewWithToolTips (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.getViewModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._getDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._addListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._exchangeRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeDiscountView.initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.Enum - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Enum - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Currency - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.ExchangeContentResult._member_type_ (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.tryExchange (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getCurrentRate (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.getDefaultRate (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateFromItemCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.Exchanger - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.Exchanger.calculateToItemCount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.defaultRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.personalDiscountRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.discount (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.DiscountInfoTooltip._DiscountInfoTooltip__updateData (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip - **INHERITS** -> gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._getListeners (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.exchange_content.LimitedDiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.exchange_content - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)