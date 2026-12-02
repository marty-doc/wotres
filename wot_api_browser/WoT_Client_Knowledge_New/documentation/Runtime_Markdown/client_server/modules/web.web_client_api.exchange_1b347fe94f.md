# web.web_client_api.exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.exchange
- **Objects:** 27
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/exchange/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "ExchangeDiscountType", 
    "Field", 
    "IExchangeRatesWithDiscountsProvider", 
    "PersonalExchangeRatesDiscountsWebApi", 
    "W2CSchema", 
    "_CreditsSchema", 
    "_GoldSchema", 
    "_selectedAmountValidator", 
    "absolute_import", 
    "convertToGuiLimit", 
    "dependency", 
    "getShowFormatRate", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.EXCHANGE_RATE_FREE_XP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

experience_translation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.EXCHANGE_RATE_GOLD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold_exchange

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.ExchangeDiscountType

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.ExchangeDiscountType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.ExchangeDiscountType"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider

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

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EXCHNAGE_RATES_MAPPING", 
    "_PersonalExchangeRatesDiscountsWebApi__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict", 
    "calculateCreditsToGoldExchange", 
    "calculateGoldToCreditsExchange", 
    "getHandlers", 
    "getPersonalDiscounts", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange._CreditsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "credits_amount"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.web_client_api.exchange._GoldSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "gold_amount"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange._selectedAmountValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.convertToGuiLimit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount, amount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.getShowFormatRate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.exchange.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.exchange.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.exchange.Field - **DECLARES_METHOD** -> web.web_client_api.exchange.Field.hasType (Runtime class dictionary)
- web.web_client_api.exchange.Field - **DECLARES_METHOD** -> web.web_client_api.exchange.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.exchange._CreditsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.exchange.ExchangeDiscountType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- web.web_client_api.exchange.ExchangeDiscountType - **DECLARES_METHOD** -> web.web_client_api.exchange.ExchangeDiscountType._member_type_ (Runtime class dictionary)
- web.web_client_api.exchange - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> web.web_client_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- web.web_client_api.exchange.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateGoldToCreditsExchange (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getPersonalDiscounts (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi.calculateCreditsToGoldExchange (Runtime class dictionary)
- web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi - **DECLARES_METHOD** -> web.web_client_api.exchange.PersonalExchangeRatesDiscountsWebApi._PersonalExchangeRatesDiscountsWebApi__serializePersonalDiscountToDict (Runtime class dictionary)
- web.web_client_api.exchange._GoldSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)