# account_helpers.QuestProgress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.QuestProgress
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.QuestProgress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/QuestProgress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountCommands", 
    "PMProgressKeys", 
    "QuestProgress", 
    "absolute_import", 
    "partial", 
    "synchronizeDicts"
  ]
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.PMProgressKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PM2_PROGRESS", 
    "PM3_PROGRESS", 
    "PM4_PROGRESS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.PMProgressKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.PMProgressKeys"
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_QuestProgress__onGetCacheResponse", 
    "_QuestProgress__onGetItemsResponse", 
    "getCache", 
    "getItems", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetItemsResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### account_helpers.QuestProgress.QuestProgress.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsType, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.QuestProgress.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.QuestProgress.QuestProgress"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### account_helpers.QuestProgress.partial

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

**Additional Topics:** Missions and Objectives

### account_helpers.QuestProgress.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

## Relationships

- account_helpers.QuestProgress - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.QuestProgress.QuestProgress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress.getItems (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetCacheResponse (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress.setAccount (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress.synchronize (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress._QuestProgress__onGetItemsResponse (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.QuestProgress.QuestProgress - **DECLARES_METHOD** -> account_helpers.QuestProgress.QuestProgress.getCache (Runtime class dictionary)
- account_helpers.QuestProgress.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.QuestProgress.PMProgressKeys - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- account_helpers.QuestProgress.PMProgressKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- account_helpers.QuestProgress.PMProgressKeys - **DECLARES_METHOD** -> account_helpers.QuestProgress.PMProgressKeys._member_type_ (Runtime class dictionary)