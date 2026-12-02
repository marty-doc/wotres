# customization_quests_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/customization_quests_common
- **Objects:** 34
- **Updated:** 2026-12-02 10:58:50

## Objects

### customization_quests_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/customization_quests_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CustQuestsCache", 
    "CustomizationType", 
    "Dict", 
    "EVENT_TYPE", 
    "Optional", 
    "PREFIX", 
    "SEPARATOR", 
    "TEMPLATE", 
    "absolute_import", 
    "deepcopy", 
    "deserializeToken", 
    "qpc", 
    "serializeToken", 
    "validateCustomizationQuestToken", 
    "validateToken", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustQuestsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_groupByToken", 
    "addQuest", 
    "asDict", 
    "copy", 
    "setFinishTime", 
    "updateQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustQuestsCache.addQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, et, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustQuestsCache.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustQuestsCache.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustQuestsCache.setFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId, level, finishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustQuestsCache.updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, custQuestCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.CustQuestsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.CustomizationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.Dict"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.EVENT_TYPE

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

### customization_quests_common.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cust_progress_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cust_progress_{styleId}_{groupID}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.deserializeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_groupTokens", 
    "getFinishTimes", 
    "getGroupTokens", 
    "getItemsForGroup", 
    "getLevel", 
    "getTotalCount", 
    "getUnlockedCount", 
    "getUnlocks", 
    "isEverythingUnlocked", 
    "isGroupConcurrent", 
    "isGroupKnown", 
    "iterateItems", 
    "styleId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getFinishTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getGroupTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getItemsForGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getUnlockedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.getUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.isEverythingUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.isGroupConcurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.isGroupKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.qpc.iterateItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "customization_quests_common.qpc"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.serializeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (styleId, group)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### customization_quests_common.validateCustomizationQuestToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id, token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Security and Validation

### customization_quests_common.validateToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives, Security and Validation

### customization_quests_common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

### customization_quests_common.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Missions and Objectives

## Relationships

- customization_quests_common.CustQuestsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- customization_quests_common.CustQuestsCache - **DECLARES_METHOD** -> customization_quests_common.CustQuestsCache.asDict (Runtime class dictionary)
- customization_quests_common.CustQuestsCache - **DECLARES_METHOD** -> customization_quests_common.CustQuestsCache.updateQuests (Runtime class dictionary)
- customization_quests_common.CustQuestsCache - **DECLARES_METHOD** -> customization_quests_common.CustQuestsCache.setFinishTime (Runtime class dictionary)
- customization_quests_common.CustQuestsCache - **DECLARES_METHOD** -> customization_quests_common.CustQuestsCache.addQuest (Runtime class dictionary)
- customization_quests_common.CustQuestsCache - **DECLARES_METHOD** -> customization_quests_common.CustQuestsCache.copy (Runtime class dictionary)
- customization_quests_common.CustomizationType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- customization_quests_common.qpc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getGroupTokens (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getFinishTimes (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getUnlockedCount (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getTotalCount (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.isGroupKnown (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getLevel (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getUnlocks (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.getItemsForGroup (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.isEverythingUnlocked (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.isGroupConcurrent (Runtime class dictionary)
- customization_quests_common.qpc - **DECLARES_METHOD** -> customization_quests_common.qpc.iterateItems (Runtime class dictionary)
- customization_quests_common - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- customization_quests_common.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- customization_quests_common.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- customization_quests_common.Dict - **DECLARES_METHOD** -> customization_quests_common.Dict._gorg (Runtime class dictionary)