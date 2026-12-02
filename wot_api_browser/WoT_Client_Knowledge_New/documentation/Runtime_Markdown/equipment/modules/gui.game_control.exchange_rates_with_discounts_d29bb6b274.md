# gui.game_control.exchange_rates_with_discounts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.exchange_rates_with_discounts
- **Objects:** 140
- **Updated:** 2026-12-02 11:05:18

## Objects

### gui.game_control.exchange_rates_with_discounts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/exchange_rates_with_discounts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "EXCHANGE_NAME_TO_GAME_PARAM_NAME", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "Event", 
    "EventManager", 
    "ExchangeRate", 
    "ExchangeRateWithDiscounts", 
    "ExchangeRatesWithDiscountsProvider", 
    "GoldExchangeRateWithDiscounts", 
    "IExchangeRateWithDiscounts", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "ILobbyContext", 
    "UNINITIALIZED_CACHE", 
    "XpTranslationRateWithDiscounts", 
    "_ExchangeRatesConfig", 
    "_filterTokensWithSubStr", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "g_clientUpdateManager", 
    "getCurrentTime", 
    "getExchangeRate", 
    "getRateNameFromCurrencies", 
    "logging", 
    "math", 
    "old_div", 
    "personal_discounts_helper", 
    "personal_discounts_parser", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.EXCHANGE_RATE_FREE_XP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

experience_translation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.EXCHANGE_RATE_GOLD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold_exchange

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.exchange_rates_with_discounts.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.Event"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.exchange_rates_with_discounts.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.exchange_rates_with_discounts.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.exchange_rates_with_discounts.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.exchange_rates_with_discounts.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRate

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

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ExchangeRate._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRate._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExchangeRate object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRate._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExchangeRate object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRate.goldRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRate.resourceRateValue

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRate"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_EXCHANGE_NAME", 
    "_ExchangeRateWithDiscounts__createDiscounts", 
    "_ExchangeRateWithDiscounts__getDiscountTokens", 
    "_ExchangeRateWithDiscounts__isAnyUnlimitedDiscountAvailable", 
    "_ExchangeRateWithDiscounts__isPersonalDiscountTheBestDiscount", 
    "_ExchangeRateWithDiscounts__isPersonalLimitedDiscountAvailable", 
    "_ExchangeRateWithDiscounts__itemsCache", 
    "_ExchangeRateWithDiscounts__lobbyContext", 
    "_ExchangeRateWithDiscounts__onSettingsChanged", 
    "_ExchangeRateWithDiscounts__onTokensUpdate", 
    "_ExchangeRateWithDiscounts__personalLimitedDiscountInfo", 
    "_ExchangeRateWithDiscounts__personalLimitedDiscountRate", 
    "_allDiscounts", 
    "_commonServerDiscountInfo", 
    "_config", 
    "_exchangeRate", 
    "_exchangeRateUpdated", 
    "_getExchangeRateObject", 
    "_getRate", 
    "_invalidateCache", 
    "_ratesRequester", 
    "allPersonalLimitedDiscounts", 
    "bestPersonalDiscount", 
    "calculateExchange", 
    "calculateGoldToExchange", 
    "calculateResourceToExchange", 
    "commonServerDiscountRate", 
    "defaultRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "getExchangeRateName", 
    "init", 
    "isDiscountAvailable", 
    "isPersonalDiscountConfigEnabled", 
    "unlimitedDiscountInfo", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRateWithDiscounts"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__createDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__getDiscountTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isAnyUnlimitedDiscountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalDiscountTheBestDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalLimitedDiscountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._allDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._commonServerDiscountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getExchangeRateObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._invalidateCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface, Security and Validation

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ratesRequester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.allPersonalLimitedDiscounts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.bestPersonalDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateGoldToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.commonServerDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.defaultRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.exchangeDiscountPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.getExchangeRateName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isDiscountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ExchangeRatesWithDiscountsProvider__clear", 
    "exchange", 
    "fini", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider._ExchangeRatesWithDiscountsProvider__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EXCHANGE_NAME", 
    "_getExchangeRateObject", 
    "_getRate", 
    "init", 
    "isPersonalDiscountConfigEnabled"
  ], 
  "bases": [
    "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getExchangeRateObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "bestPersonalDiscount", 
    "commonServerDiscountRate", 
    "discountInfo", 
    "discountRate", 
    "exchangeDiscountPercent", 
    "fini", 
    "init", 
    "isDiscountAvailable", 
    "unlimitedDiscountRate", 
    "unlimitedRateAfterMainDiscount"
  ], 
  "bases": [
    "skeletons.gui.game_control.IExchangeRate", 
    "skeletons.gui.game_control.IExchangeRateWithDiscountsOperations"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.bestPersonalDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.commonServerDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.exchangeDiscountPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.isDiscountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedDiscountRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider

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

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.game_control.exchange_rates_with_discounts.IItemsCache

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

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.exchange_rates_with_discounts.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.exchange_rates_with_discounts.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.UNINITIALIZED_CACHE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EXCHANGE_NAME", 
    "_getExchangeRateObject", 
    "init", 
    "isPersonalDiscountConfigEnabled"
  ], 
  "bases": [
    "gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts._getExchangeRateObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.isPersonalDiscountConfigEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings._ExchangeRatesConfig"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.exchange_rates_with_discounts._filterTokensWithSubStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokensDict, template)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_control.exchange_rates_with_discounts.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.exchange_rates_with_discounts.getCurrentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.getExchangeRate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.getRateNameFromCurrencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currencies)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.exchange_rates_with_discounts.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts - **INHERITS** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.isPersonalDiscountConfigEnabled (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.XpTranslationRateWithDiscounts._getExchangeRateObject (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts - **IMPORTS** -> exchange.personal_discounts_parser (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts - **IMPORTS** -> exchange.personal_discounts_helper (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.items (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.update (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IItemsCache - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig - **INHERITS** -> helpers.server_settings._ExchangeRatesConfig (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.asDict (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts._ExchangeRatesConfig.replace (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRate (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRateWithDiscountsOperations (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **INHERITS** -> skeletons.gui.game_control.IExchangeRateWithDiscounts (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedRateAfterMainDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateGoldToExchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.commonServerDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalDiscountTheBestDiscount (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._invalidateCache (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateExchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.isDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onSettingsChanged (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__createDiscounts (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__onTokensUpdate (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.exchangeDiscountPercent (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.defaultRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._commonServerDiscountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__getDiscountTokens (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getRate (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.allPersonalLimitedDiscounts (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.getExchangeRateName (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isAnyUnlimitedDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__isPersonalLimitedDiscountAvailable (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._allDiscounts (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.bestPersonalDiscount (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.unlimitedDiscountRate (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.calculateResourceToExchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._config (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._exchangeRateUpdated (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ExchangeRateWithDiscounts__personalLimitedDiscountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._ratesRequester (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts._getExchangeRateObject (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts.discountInfo (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.EventManager - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.EventManager - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.EventManager.clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.EventManager - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.EventManager.register (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IExchangeRatesWithDiscountsProvider (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.fini (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider._ExchangeRatesWithDiscountsProvider__clear (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onDisconnected (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRatesWithDiscountsProvider.onLobbyInited (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRate._make (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRate.goldRateValue (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRate._replace (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.ExchangeRate._asdict (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.ExchangeRate - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.ExchangeRate.resourceRateValue (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.game_control.exchange_rates_with_discounts.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts - **INHERITS** -> gui.game_control.exchange_rates_with_discounts.ExchangeRateWithDiscounts (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.isPersonalDiscountConfigEnabled (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts.init (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getExchangeRateObject (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.GoldExchangeRateWithDiscounts._getRate (Runtime class dictionary)
- gui.game_control.exchange_rates_with_discounts - **IMPORTS** -> math (Runtime module namespace reference)
- gui.game_control.exchange_rates_with_discounts.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.exchange_rates_with_discounts.Event - **DECLARES_METHOD** -> gui.game_control.exchange_rates_with_discounts.Event.clear (Runtime class dictionary)