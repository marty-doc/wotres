# potapov_quests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/potapov_quests
- **Objects:** 102
- **Updated:** 2026-12-02 11:22:30

## Objects

### potapov_quests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/potapov_quests.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALLIANCES_TAGS", 
    "COMMON_ROLE", 
    "COMMON_ROLE_TO_ROLE_TYPE", 
    "ClassifierByAlliance", 
    "ClassifierByClass", 
    "ClassifierByRole", 
    "EVENT_TYPE", 
    "Enum", 
    "HAS_PM1_COMPLETED_TOKEN", 
    "HAS_PM2_COMPLETED_TOKEN", 
    "HAS_PM3_COMPLETED_TOKEN", 
    "HAS_PM4_COMPLETED_TOKEN", 
    "IClassifier", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ITEM_DEFS_PATH", 
    "ItemsPrices", 
    "LOG_ERROR", 
    "MAP_BRANCH_NAME_TO_COMPLETED_TOKEN", 
    "PERSONAL_MISSION_2_FINAL_PAWN_COST", 
    "PERSONAL_MISSION_2_FREE_TOKEN_NAME", 
    "PERSONAL_MISSION_FINAL_PAWN_COST", 
    "PERSONAL_MISSION_FREE_TOKEN_NAME", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "POTAPOV_QUEST_COMPLETED_TOKENS", 
    "POTAPOV_QUEST_XML_PATH", 
    "PQCache", 
    "PQStorage", 
    "PQType", 
    "PQ_BRANCH", 
    "PQ_FLAG", 
    "PQ_REWARD_BY_DEMAND", 
    "PQ_STATE", 
    "PQ_SWITCHES", 
    "ResMgr", 
    "SeasonCache", 
    "SoftException", 
    "TileCache", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_RESTRICTION_MAX_LEVEL", 
    "VEHICLE_RESTRICTION_MIN_LEVEL", 
    "_ALLOWED_TAG_NAMES", 
    "_FALLOUT_BATTLE_TAGS", 
    "_MAP_BRANCH_TO_CLASSIFIER", 
    "_readTags", 
    "_xml", 
    "absolute_import", 
    "g_cache", 
    "g_seasonCache", 
    "g_tileCache", 
    "getQuestBranchByQuestName", 
    "i18n", 
    "init", 
    "intern", 
    "isPotapovQuestBranchEnabled", 
    "isPotapovQuestBranchTileAndMissionEnabled", 
    "isPotapovQuestEnabled", 
    "isPotapovQuestTileEnabled", 
    "isWithoutAwardListBranchQuest", 
    "nations", 
    "quest_xml_source", 
    "struct", 
    "time", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.COMMON_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "ALL_ORDER", 
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByAlliance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "potapov_quests.IClassifier"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByAlliance.classificationAttr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.ClassifierByAlliance"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByAlliance.matchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ClassifierByAlliance"
}

**Additional Topics:** Missions and Objectives, Vehicles

### potapov_quests.ClassifierByClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "potapov_quests.IClassifier"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByClass.classificationAttr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.ClassifierByClass"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByClass.matchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ClassifierByClass"
}

**Additional Topics:** Missions and Objectives, Vehicles

### potapov_quests.ClassifierByRole

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "potapov_quests.IClassifier"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByRole.classificationAttr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.ClassifierByRole"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ClassifierByRole.matchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ClassifierByRole"
}

**Additional Topics:** Missions and Objectives, Vehicles

### potapov_quests.EVENT_TYPE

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

### potapov_quests.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.Enum"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.Enum"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.HAS_PM1_COMPLETED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

has_completed_pm1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.HAS_PM2_COMPLETED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

has_completed_pm2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.HAS_PM3_COMPLETED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

has_completed_pm3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.HAS_PM4_COMPLETED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

has_completed_pm4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.IClassifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "classificationAttr", 
    "matchVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.IClassifier.classificationAttr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "potapov_quests.IClassifier"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.IClassifier.matchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.IClassifier"
}

**Additional Topics:** Missions and Objectives, Vehicles

### potapov_quests.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### potapov_quests.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Missions and Objectives

### potapov_quests.ItemsPrices

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices._tuplePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (priceInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.getCrystalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.getPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.getSpecialItemPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.hasPriceIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, currencyCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.intersect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.override

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.tryGetPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.ItemsPrices.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.ItemsPrices"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PERSONAL_MISSION_2_FINAL_PAWN_COST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PERSONAL_MISSION_2_FREE_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

free_award_list_2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PERSONAL_MISSION_FINAL_PAWN_COST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PERSONAL_MISSION_FREE_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

free_award_list

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.POTAPOV_QUEST_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/potapov_quests/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Missions and Objectives

### potapov_quests.PQCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PQCache__readQuestList", 
    "branchByPotapovQuestID", 
    "finalPotapovQuestIDByTileIDChainID", 
    "getPotapovQuestIDByName", 
    "getPotapovQuestIDByUniqueID", 
    "getPotapovQuestNameByQuestID", 
    "getPotapovQuests", 
    "hasPotapovQuest", 
    "initialPotapovQuestIDByTileIDChainID", 
    "isPotapovQuest", 
    "questByPotapovQuestID", 
    "questByUniqueQuestID", 
    "questListByTileIDChainID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache._PQCache__readQuestList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.branchByPotapovQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, potapovQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.finalPotapovQuestIDByTileIDChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.getPotapovQuestIDByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.getPotapovQuestIDByUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.getPotapovQuestNameByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.getPotapovQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.hasPotapovQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, potapovQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.initialPotapovQuestIDByTileIDChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.isPotapovQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.questByPotapovQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, potapovQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.questByUniqueQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQCache.questListByTileIDChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedPQIDs", 
    "get", 
    "items", 
    "iteritems", 
    "keys", 
    "makeCompDescr", 
    "pop", 
    "unlockedPQIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.completedPQIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.pop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQStorage.unlockedPQIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQStorage"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addAwardListQuestID", 
    "addAwardListQuestInfo", 
    "addQuestID", 
    "addQuestInfo", 
    "advice", 
    "areRequiredQuestsUnlockedOrSelectable", 
    "branch", 
    "branchName", 
    "chainID", 
    "classifier", 
    "description", 
    "generalQuestID", 
    "getMajorTag", 
    "id", 
    "internalID", 
    "isBranchWithAwardListQuests", 
    "isBranchWithoutAwardListQuests", 
    "isFinal", 
    "isInitial", 
    "mainAwardListQuestID", 
    "mainAwardListQuestInfo", 
    "mainQuestID", 
    "mainQuestInfo", 
    "maxLevel", 
    "maySelectQuest", 
    "minLevel", 
    "requiredUnlocks", 
    "rewardByDemand", 
    "shortUserString", 
    "tags", 
    "tileID", 
    "tryUnlockNextTile", 
    "userString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQType.areRequiredQuestsUnlockedOrSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQType"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQType.getMajorTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQType"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQType.maySelectQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQType"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQType.tryUnlockNextTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, potapovQuestsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQType"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "ALL_NAMES", 
    "BRANCH_TO_OPERATION_IDS", 
    "MUTUAL_EXCLUSION_BRANCHES", 
    "NAME_TO_TYPE", 
    "OPERATION_ID_TO_BRANCH", 
    "PERSONAL_MISSION_2", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "PM1_NAME", 
    "PM2_NAME", 
    "PM3_NAME", 
    "PM4_NAME", 
    "PM_CAMPAIGNS_IDS", 
    "QUEST_GROUPS", 
    "REGULAR", 
    "TYPE_TO_NAME", 
    "WITHOUT_AWARD_LIST_BRANCHES", 
    "WITH_AWARD_LIST_BRANCHES", 
    "convertBranchNameToSeasonID", 
    "convertNameToType"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_BRANCH.QUEST_GROUPS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQ_BRANCH"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_BRANCH.convertBranchNameToSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQ_BRANCH"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_BRANCH.convertNameToType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branches)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.PQ_BRANCH"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "NONE", 
    "PAUSE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL_REWARDS_GOTTEN", 
    "COMPLETED", 
    "MAIN_REWARD_GOTTEN", 
    "NEED_GET_ADD_REWARD", 
    "NEED_GET_ALL_REWARDS", 
    "NEED_GET_MAIN_REWARD", 
    "NEED_GET_REWARD", 
    "NEXT_STATE", 
    "NONE", 
    "UNLOCKED"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### potapov_quests.PQ_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "DISABLED_PM_MISSIONS", 
    "DISABLED_PM_OPERATIONS", 
    "IS_PM2_QUEST_ENABLED", 
    "IS_PM3_QUEST_ENABLED", 
    "IS_PM4_QUEST_ENABLED", 
    "IS_PM_BATTLE_PROGRESS_ENABLED", 
    "IS_REGULAR_QUEST_ENABLED", 
    "MAP_BRANCH_NAME_TO_SWITCH_NAME", 
    "WITHOUT_AWARD_LIST_SWITCHERS"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### potapov_quests.SeasonCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_SeasonCache__readSeasons", 
    "getSeasonInfo"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### potapov_quests.SeasonCache._SeasonCache__readSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.SeasonCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.SeasonCache.getSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.SeasonCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Missions and Objectives

### potapov_quests.TileCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_TileCache__readTiles", 
    "getTileInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### potapov_quests.TileCache._TileCache__readTiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.TileCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.TileCache.getTileInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "potapov_quests.TileCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.VEHICLE_RESTRICTION_MAX_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Vehicles

### potapov_quests.VEHICLE_RESTRICTION_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Vehicles

### potapov_quests._readTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.g_cache

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.g_tileCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_TileCache__tilesInfo", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "potapov_quests.TileCache"
}

**Additional Topics:** Missions and Objectives

### potapov_quests.getQuestBranchByQuestName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Vehicle Physics and Movement

### potapov_quests.isPotapovQuestBranchEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams, branchName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.isPotapovQuestBranchTileAndMissionEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams, pqType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.isPotapovQuestEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams, questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.isPotapovQuestTileEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams, pqType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.isWithoutAwardListBranchQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### potapov_quests.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### potapov_quests.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

## Relationships

- potapov_quests.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.ItemsPrices - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices._tuplePrice (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.get (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.update (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.hasPriceIn (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.tryGetPrice (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.copy (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.getPrices (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.items (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.intersect (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.override (Runtime class dictionary)
- potapov_quests.ItemsPrices - **DECLARES_METHOD** -> potapov_quests.ItemsPrices.getPrice (Runtime class dictionary)
- potapov_quests.IClassifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.IClassifier - **DECLARES_PROPERTY** -> potapov_quests.IClassifier.classificationAttr (Runtime property descriptor)
- potapov_quests.IClassifier - **DECLARES_METHOD** -> potapov_quests.IClassifier.matchVehicle (Runtime class dictionary)
- potapov_quests - **EXPOSES_RUNTIME_INSTANCE** -> potapov_quests.TileCache (Instance found in module global namespace)
- potapov_quests.PQStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.unlockedPQIDs (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.keys (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.items (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.makeCompDescr (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.pop (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.completedPQIDs (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.iteritems (Runtime class dictionary)
- potapov_quests.PQStorage - **DECLARES_METHOD** -> potapov_quests.PQStorage.get (Runtime class dictionary)
- potapov_quests.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.Enum - **DECLARES_METHOD** -> potapov_quests.Enum._member_type_ (Runtime class dictionary)
- potapov_quests.Enum - **DECLARES_METHOD** -> potapov_quests.Enum._convert (Runtime class dictionary)
- potapov_quests.ClassifierByClass - **INHERITS** -> potapov_quests.IClassifier (Runtime class __bases__)
- potapov_quests.ClassifierByClass - **DECLARES_PROPERTY** -> potapov_quests.ClassifierByClass.classificationAttr (Runtime property descriptor)
- potapov_quests.ClassifierByClass - **DECLARES_METHOD** -> potapov_quests.ClassifierByClass.matchVehicle (Runtime class dictionary)
- potapov_quests - **IMPORTS** -> items._xml (Runtime module namespace reference)
- potapov_quests - **IMPORTS** -> quest_xml_source (Runtime module namespace reference)
- potapov_quests - **IMPORTS** -> typing (Runtime module namespace reference)
- potapov_quests.PQCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.branchByPotapovQuestID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.getPotapovQuestIDByName (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.getPotapovQuests (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.hasPotapovQuest (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.finalPotapovQuestIDByTileIDChainID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.questByPotapovQuestID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.getPotapovQuestIDByUniqueID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.isPotapovQuest (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.getPotapovQuestNameByQuestID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache._PQCache__readQuestList (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.questByUniqueQuestID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.questListByTileIDChainID (Runtime class dictionary)
- potapov_quests.PQCache - **DECLARES_METHOD** -> potapov_quests.PQCache.initialPotapovQuestIDByTileIDChainID (Runtime class dictionary)
- potapov_quests.ClassifierByAlliance - **INHERITS** -> potapov_quests.IClassifier (Runtime class __bases__)
- potapov_quests.ClassifierByAlliance - **DECLARES_PROPERTY** -> potapov_quests.ClassifierByAlliance.classificationAttr (Runtime property descriptor)
- potapov_quests.ClassifierByAlliance - **DECLARES_METHOD** -> potapov_quests.ClassifierByAlliance.matchVehicle (Runtime class dictionary)
- potapov_quests.TileCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.TileCache - **DECLARES_METHOD** -> potapov_quests.TileCache._TileCache__readTiles (Runtime class dictionary)
- potapov_quests.TileCache - **DECLARES_METHOD** -> potapov_quests.TileCache.getTileInfo (Runtime class dictionary)
- potapov_quests.PQType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- potapov_quests.PQType - **DECLARES_METHOD** -> potapov_quests.PQType.tryUnlockNextTile (Runtime class dictionary)
- potapov_quests.PQType - **DECLARES_METHOD** -> potapov_quests.PQType.areRequiredQuestsUnlockedOrSelectable (Runtime class dictionary)
- potapov_quests.PQType - **DECLARES_METHOD** -> potapov_quests.PQType.maySelectQuest (Runtime class dictionary)
- potapov_quests.PQType - **DECLARES_METHOD** -> potapov_quests.PQType.getMajorTag (Runtime class dictionary)
- potapov_quests - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- potapov_quests.PQ_BRANCH - **DECLARES_METHOD** -> potapov_quests.PQ_BRANCH.QUEST_GROUPS (Runtime class dictionary)
- potapov_quests.PQ_BRANCH - **DECLARES_METHOD** -> potapov_quests.PQ_BRANCH.convertBranchNameToSeasonID (Runtime class dictionary)
- potapov_quests.PQ_BRANCH - **DECLARES_METHOD** -> potapov_quests.PQ_BRANCH.convertNameToType (Runtime class dictionary)
- potapov_quests.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- potapov_quests - **IMPORTS** -> struct (Runtime module namespace reference)
- potapov_quests.SeasonCache - **DECLARES_METHOD** -> potapov_quests.SeasonCache._SeasonCache__readSeasons (Runtime class dictionary)
- potapov_quests.SeasonCache - **DECLARES_METHOD** -> potapov_quests.SeasonCache.getSeasonInfo (Runtime class dictionary)
- potapov_quests - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- potapov_quests - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- potapov_quests - **IMPORTS** -> nations (Runtime module namespace reference)
- potapov_quests.ClassifierByRole - **INHERITS** -> potapov_quests.IClassifier (Runtime class __bases__)
- potapov_quests.ClassifierByRole - **DECLARES_PROPERTY** -> potapov_quests.ClassifierByRole.classificationAttr (Runtime property descriptor)
- potapov_quests.ClassifierByRole - **DECLARES_METHOD** -> potapov_quests.ClassifierByRole.matchVehicle (Runtime class dictionary)
- potapov_quests - **IMPORTS** -> time (Runtime module namespace reference)