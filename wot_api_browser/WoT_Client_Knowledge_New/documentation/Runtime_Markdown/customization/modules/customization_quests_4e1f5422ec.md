# customization_quests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/customization_quests
- **Objects:** 18
- **Updated:** 2026-12-02 10:58:50

## Objects

### customization_quests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/customization_quests.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "C11N_QUESTS_PROGRESSION_SOURCE_PATH", 
    "CustomizationQuest", 
    "EVENT_TYPE", 
    "QuestValidationSerializer", 
    "_createCache", 
    "absolute_import", 
    "collectSections", 
    "customizationQuestsFromFile", 
    "g_cust_cache", 
    "init", 
    "itertools", 
    "namedtuple", 
    "pdc", 
    "readQuestsFromFile"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationQuest(questID, questName, questDescr, questClientData)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "questClientData", 
    "questDescr", 
    "questID", 
    "questName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationQuest object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationQuest object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest.questClientData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest.questDescr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest.questID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.CustomizationQuest.questName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "customization_quests.CustomizationQuest"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.EVENT_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Missions and Objectives

### customization_quests.QuestValidationSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "deserialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Security and Validation

### customization_quests.QuestValidationSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests.QuestValidationSerializer"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Security and Validation

### customization_quests._createCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.collectSections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Resources and Configuration

### customization_quests.customizationQuestsFromFile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests.readQuestsFromFile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

## Relationships

- customization_quests.CustomizationQuest - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- customization_quests.CustomizationQuest - **DECLARES_METHOD** -> customization_quests.CustomizationQuest._make (Runtime class dictionary)
- customization_quests.CustomizationQuest - **DECLARES_PROPERTY** -> customization_quests.CustomizationQuest.questName (Runtime property descriptor)
- customization_quests.CustomizationQuest - **DECLARES_METHOD** -> customization_quests.CustomizationQuest._replace (Runtime class dictionary)
- customization_quests.CustomizationQuest - **DECLARES_METHOD** -> customization_quests.CustomizationQuest._asdict (Runtime class dictionary)
- customization_quests.CustomizationQuest - **DECLARES_PROPERTY** -> customization_quests.CustomizationQuest.questID (Runtime property descriptor)
- customization_quests.CustomizationQuest - **DECLARES_PROPERTY** -> customization_quests.CustomizationQuest.questClientData (Runtime property descriptor)
- customization_quests.CustomizationQuest - **DECLARES_PROPERTY** -> customization_quests.CustomizationQuest.questDescr (Runtime property descriptor)
- customization_quests - **IMPORTS** -> itertools (Runtime module namespace reference)
- customization_quests.QuestValidationSerializer - **INHERITS** -> persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- customization_quests.QuestValidationSerializer - **DECLARES_METHOD** -> customization_quests.QuestValidationSerializer.deserialize (Runtime class dictionary)
- customization_quests - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)