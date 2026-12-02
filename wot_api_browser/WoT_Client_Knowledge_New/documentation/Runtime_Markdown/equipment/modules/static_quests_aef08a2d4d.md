# static_quests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/static_quests
- **Objects:** 18
- **Updated:** 2026-12-02 11:22:50

## Objects

### static_quests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/static_quests.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "EVENT_TYPE", 
    "STATIC_QUEST_SOURCE_PATH", 
    "StaticQuest", 
    "_StaticQuestsCache", 
    "_createCache", 
    "_logger", 
    "absolute_import", 
    "collectSections", 
    "g_extensionsManager", 
    "g_staticCache", 
    "init", 
    "itertools", 
    "logging", 
    "namedtuple", 
    "pdc", 
    "readQuestsFromFile", 
    "typing"
  ]
}

**Additional Topics:** Missions and Objectives

### static_quests.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### static_quests.StaticQuest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StaticQuest(questID, questData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "questData", 
    "questID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives

### static_quests.StaticQuest._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "static_quests.StaticQuest"
}

**Additional Topics:** Missions and Objectives

### static_quests.StaticQuest._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StaticQuest object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "static_quests.StaticQuest"
}

**Additional Topics:** Missions and Objectives

### static_quests.StaticQuest._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StaticQuest object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "static_quests.StaticQuest"
}

**Additional Topics:** Missions and Objectives

### static_quests.StaticQuest.questData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "static_quests.StaticQuest"
}

**Additional Topics:** Missions and Objectives

### static_quests.StaticQuest.questID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "static_quests.StaticQuest"
}

**Additional Topics:** Missions and Objectives

### static_quests._StaticQuestsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getAllQuests", 
    "getQuestByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### static_quests._StaticQuestsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "static_quests._StaticQuestsCache"
}

**Additional Topics:** Missions and Objectives

### static_quests._StaticQuestsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "static_quests._StaticQuestsCache"
}

**Additional Topics:** Missions and Objectives

### static_quests._createCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### static_quests._logger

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

**Additional Topics:** Logging and Diagnostics, Missions and Objectives

### static_quests.collectSections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### static_quests.g_staticCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_StaticQuestsCache__quests", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "static_quests._StaticQuestsCache"
}

**Additional Topics:** Missions and Objectives

### static_quests.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### static_quests.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### static_quests.readQuestsFromFile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- static_quests.StaticQuest - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- static_quests.StaticQuest - **DECLARES_METHOD** -> static_quests.StaticQuest._make (Runtime class dictionary)
- static_quests.StaticQuest - **DECLARES_PROPERTY** -> static_quests.StaticQuest.questID (Runtime property descriptor)
- static_quests.StaticQuest - **DECLARES_PROPERTY** -> static_quests.StaticQuest.questData (Runtime property descriptor)
- static_quests.StaticQuest - **DECLARES_METHOD** -> static_quests.StaticQuest._replace (Runtime class dictionary)
- static_quests.StaticQuest - **DECLARES_METHOD** -> static_quests.StaticQuest._asdict (Runtime class dictionary)
- static_quests._StaticQuestsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- static_quests._StaticQuestsCache - **DECLARES_METHOD** -> static_quests._StaticQuestsCache.getAllQuests (Runtime class dictionary)
- static_quests._StaticQuestsCache - **DECLARES_METHOD** -> static_quests._StaticQuestsCache.getQuestByID (Runtime class dictionary)
- static_quests - **EXPOSES_RUNTIME_INSTANCE** -> static_quests._StaticQuestsCache (Instance found in module global namespace)
- static_quests - **IMPORTS** -> logging (Runtime module namespace reference)
- static_quests - **IMPORTS** -> itertools (Runtime module namespace reference)
- static_quests - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- static_quests - **IMPORTS** -> typing (Runtime module namespace reference)
- static_quests - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)