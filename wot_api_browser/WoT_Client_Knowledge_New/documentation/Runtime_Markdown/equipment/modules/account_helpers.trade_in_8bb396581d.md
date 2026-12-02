# account_helpers.trade_in

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.trade_in
- **Objects:** 8
- **Updated:** 2026-12-02 10:57:17

## Objects

### account_helpers.trade_in

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/trade_in.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountCommands", 
    "TradeIn", 
    "_SECONDS_IN_DAY", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "time", 
    "typing"
  ]
}

### account_helpers.trade_in.TradeIn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_onCmdResponseReceived", 
    "addTokenDev", 
    "removeTokenDev", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.trade_in.TradeIn._onCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.trade_in.TradeIn"
}

**Additional Topics:** Client-Server Communication

### account_helpers.trade_in.TradeIn.addTokenDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.trade_in.TradeIn"
}

### account_helpers.trade_in.TradeIn.removeTokenDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.trade_in.TradeIn"
}

### account_helpers.trade_in.TradeIn.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.trade_in.TradeIn"
}

### account_helpers.trade_in._SECONDS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.trade_in._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- account_helpers.trade_in - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.trade_in - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.trade_in - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.trade_in.TradeIn - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.trade_in.TradeIn - **DECLARES_METHOD** -> account_helpers.trade_in.TradeIn.addTokenDev (Runtime class dictionary)
- account_helpers.trade_in.TradeIn - **DECLARES_METHOD** -> account_helpers.trade_in.TradeIn._onCmdResponseReceived (Runtime class dictionary)
- account_helpers.trade_in.TradeIn - **DECLARES_METHOD** -> account_helpers.trade_in.TradeIn.removeTokenDev (Runtime class dictionary)
- account_helpers.trade_in.TradeIn - **DECLARES_METHOD** -> account_helpers.trade_in.TradeIn.setAccount (Runtime class dictionary)
- account_helpers.trade_in - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.trade_in - **IMPORTS** -> time (Runtime module namespace reference)