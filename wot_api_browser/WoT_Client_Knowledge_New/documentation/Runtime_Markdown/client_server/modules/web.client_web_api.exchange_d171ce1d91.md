# web.client_web_api.exchange

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.exchange
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.client_web_api.exchange

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/exchange/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "C2WHandler", 
    "EXCHANGE_RATE_TYPES", 
    "IExchangeRatesWithDiscountsProvider", 
    "PersonalExchangeRatesDiscountsEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.exchange.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.exchange.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.exchange.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.exchange.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.exchange.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.exchange.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.exchange.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.exchange.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.exchange.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider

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

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PersonalExchangeRatesDiscountsEventHandler__exchangeRatesProvider", 
    "_PersonalExchangeRatesDiscountsEventHandler__sendNotify", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler"
}

**Additional Topics:** Events and Handlers

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.exchange.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler - **INHERITS** -> web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.fini (Runtime class dictionary)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler.init (Runtime class dictionary)
- web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.PersonalExchangeRatesDiscountsEventHandler._PersonalExchangeRatesDiscountsEventHandler__sendNotify (Runtime class dictionary)
- web.client_web_api.exchange - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.client_web_api.exchange.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.exchange.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.exchange.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.exchange.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.exchange.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.exchange.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> web.client_web_api.exchange.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)