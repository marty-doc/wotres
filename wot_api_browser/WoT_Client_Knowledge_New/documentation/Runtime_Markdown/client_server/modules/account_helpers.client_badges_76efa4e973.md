# account_helpers.client_badges

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.client_badges
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:14

## Objects

### account_helpers.client_badges

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/client_badges.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AccountCommands", 
    "ClientBadges", 
    "_logger", 
    "_skipResponse", 
    "absolute_import", 
    "logging", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClientBadges__onGetCacheResponse", 
    "_ClientBadges__onGetResponse", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "selectBadges", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges._ClientBadges__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges._ClientBadges__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.selectBadges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.ClientBadges.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.client_badges.ClientBadges"
}

### account_helpers.client_badges._logger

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

### account_helpers.client_badges._skipResponse

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultID, errorCode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### account_helpers.client_badges.partial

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

## Relationships

- account_helpers.client_badges - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.client_badges - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.client_badges - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.client_badges.ClientBadges - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges._ClientBadges__onGetCacheResponse (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.get (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.setAccount (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.synchronize (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges._ClientBadges__onGetResponse (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.getCache (Runtime class dictionary)
- account_helpers.client_badges.ClientBadges - **DECLARES_METHOD** -> account_helpers.client_badges.ClientBadges.selectBadges (Runtime class dictionary)
- account_helpers.client_badges.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)