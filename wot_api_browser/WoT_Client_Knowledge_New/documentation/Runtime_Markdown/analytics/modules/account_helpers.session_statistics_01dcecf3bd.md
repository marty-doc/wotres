# account_helpers.session_statistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/account_helpers.session_statistics
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:15

## Objects

### account_helpers.session_statistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/session_statistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountCommands", 
    "SessionStatistics", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SessionStatistics__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetStats", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics._SessionStatistics__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics.resetStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Equipment and Consumables

### account_helpers.session_statistics.SessionStatistics.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.session_statistics.SessionStatistics"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### account_helpers.session_statistics.partial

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

### account_helpers.session_statistics.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- account_helpers.session_statistics - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.session_statistics.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.session_statistics.SessionStatistics - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics.resetStats (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics.setAccount (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics.synchronize (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics.getCache (Runtime class dictionary)
- account_helpers.session_statistics.SessionStatistics - **DECLARES_METHOD** -> account_helpers.session_statistics.SessionStatistics._SessionStatistics__onGetCacheResponse (Runtime class dictionary)