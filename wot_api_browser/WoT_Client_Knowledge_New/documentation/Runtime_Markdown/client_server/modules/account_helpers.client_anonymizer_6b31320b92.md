# account_helpers.client_anonymizer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.client_anonymizer
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.client_anonymizer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/client_anonymizer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AccountCommands", 
    "ClientAnonymizer", 
    "_ANONYMIZER_KEY", 
    "_logger", 
    "_printResponse", 
    "absolute_import", 
    "logging", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ClientAnonymizer__onGetCacheResponse", 
    "clear", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setAnonymized", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer._ClientAnonymizer__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.setAnonymized

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.ClientAnonymizer.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_anonymizer.ClientAnonymizer"
}

### account_helpers.client_anonymizer._ANONYMIZER_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

anonymizer

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### account_helpers.client_anonymizer._printResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultID, errorCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.partial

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

**Additional Topics:** Equipment and Consumables

### account_helpers.client_anonymizer.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.client_anonymizer - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.client_anonymizer.ClientAnonymizer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.clear (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer._ClientAnonymizer__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.setAccount (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.synchronize (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.getCache (Runtime class dictionary)
- account_helpers.client_anonymizer.ClientAnonymizer - **DECLARES_METHOD** -> account_helpers.client_anonymizer.ClientAnonymizer.setAnonymized (Runtime class dictionary)
- account_helpers.client_anonymizer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.client_anonymizer - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.client_anonymizer.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)