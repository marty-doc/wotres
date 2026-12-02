# gui.impl.lobby.exchange.discount_info_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.exchange.discount_info_view
- **Objects:** 24
- **Updated:** 2026-12-02 11:12:02

## Objects

### gui.impl.lobby.exchange.discount_info_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/exchange/discount_info_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseSubModelViewWithToolTips", 
    "DiscountType", 
    "ExchangeDiscountView", 
    "IExchangeRatesWithDiscountsProvider", 
    "ShowFormat", 
    "dependency", 
    "replaceNoneKwargsModel"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.exchange.discount_info_view.DiscountType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.DiscountType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.DiscountType"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView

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

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._getDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._updateDiscountInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider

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

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.exchange.discount_info_view.ShowFormat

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

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.ShowFormat._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.exchange.discount_info_view.ShowFormat"
}

**Additional Topics:** User Interface

### gui.impl.lobby.exchange.discount_info_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

## Relationships

- gui.impl.lobby.exchange.discount_info_view.ShowFormat - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.ShowFormat - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ShowFormat._member_type_ (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **INHERITS** -> gui.impl.common.components_presenter.BaseSubModelViewWithToolTips (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.getViewModel (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._updateDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._getDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._addListeners (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._exchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView._ExchangeDiscountView__setDiscountInfo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.ExchangeDiscountView.initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTip (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.BaseSubModelViewWithToolTips.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.exchange.discount_info_view.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_view.DiscountType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_view.DiscountType - **DECLARES_METHOD** -> gui.impl.lobby.exchange.discount_info_view.DiscountType._member_type_ (Runtime class dictionary)