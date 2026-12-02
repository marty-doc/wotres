# motivation_quests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/motivation_quests
- **Objects:** 17
- **Updated:** 2026-12-02 11:22:04

## Objects

### motivation_quests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/motivation_quests.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "EVENT_TYPE", 
    "ITEM_DEFS_PATH", 
    "LOG_WARNING", 
    "MotivationQuest", 
    "_QUESTS_DIR", 
    "_QUESTS_FILE", 
    "_QuestsCache", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "makeI18nString", 
    "motivationQuestsFromFile", 
    "os", 
    "pformat", 
    "readQuestsFromFile"
  ]
}

**Additional Topics:** Missions and Objectives

### motivation_quests.EVENT_TYPE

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

### motivation_quests.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Missions and Objectives

### motivation_quests.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Missions and Objectives

### motivation_quests.MotivationQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "advice", 
    "congratulation", 
    "questData", 
    "questDescr", 
    "questID", 
    "questName", 
    "requirements"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### motivation_quests._QUESTS_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/motivation_quests/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### motivation_quests._QUESTS_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

quests.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### motivation_quests._QuestsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getAllQuests", 
    "getQuestByID", 
    "getQuestIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### motivation_quests._QuestsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "motivation_quests._QuestsCache"
}

**Additional Topics:** Missions and Objectives

### motivation_quests._QuestsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "motivation_quests._QuestsCache"
}

**Additional Topics:** Missions and Objectives

### motivation_quests._QuestsCache.getQuestIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "motivation_quests._QuestsCache"
}

**Additional Topics:** Missions and Objectives

### motivation_quests.g_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_QuestsCache__quests", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "motivation_quests._QuestsCache"
}

**Additional Topics:** Missions and Objectives

### motivation_quests.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### motivation_quests.makeI18nString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### motivation_quests.motivationQuestsFromFile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pathToFile)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### motivation_quests.pformat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### motivation_quests.readQuestsFromFile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- motivation_quests._QuestsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- motivation_quests._QuestsCache - **DECLARES_METHOD** -> motivation_quests._QuestsCache.getAllQuests (Runtime class dictionary)
- motivation_quests._QuestsCache - **DECLARES_METHOD** -> motivation_quests._QuestsCache.getQuestIDs (Runtime class dictionary)
- motivation_quests._QuestsCache - **DECLARES_METHOD** -> motivation_quests._QuestsCache.getQuestByID (Runtime class dictionary)
- motivation_quests.MotivationQuest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- motivation_quests - **EXPOSES_RUNTIME_INSTANCE** -> motivation_quests._QuestsCache (Instance found in module global namespace)
- motivation_quests - **IMPORTS** -> os (Runtime module namespace reference)