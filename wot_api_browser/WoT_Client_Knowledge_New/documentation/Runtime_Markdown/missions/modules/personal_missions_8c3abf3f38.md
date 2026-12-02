# personal_missions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/personal_missions
- **Objects:** 38
- **Updated:** 2026-12-02 11:22:27

## Objects

### personal_missions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/personal_missions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "CampaignsCache", 
    "Enum", 
    "OPERATION_11_LVL_RESTRICTION", 
    "OperationsCache", 
    "PERSONAL_MISSIONS_XML_PATH", 
    "PERSONAL_MISSION_REGULAR_MIN_LEVEL", 
    "PM3QType", 
    "PMCache", 
    "PMProgressKeys", 
    "PMStorage", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PM_BRANCH_TO_FREE_TOKEN_NAME", 
    "PM_BRANCH_TO_PM_PROGRESS_KEY", 
    "PM_FLAG", 
    "PM_REWARD_BY_DEMAND", 
    "PM_STATE", 
    "PM_SWITCHES", 
    "QuestValidationSerializer", 
    "REGULAR_OPERATION_SPEC_LVL_RESTRICTION", 
    "_createPMCache", 
    "absolute_import", 
    "g_cache", 
    "g_campaignsCache", 
    "g_operationsCache", 
    "init", 
    "isPersonalMissionsEnabled", 
    "pdc", 
    "potapov_quests", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.CampaignsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getCampaignInfo"
  ], 
  "bases": [
    "potapov_quests.SeasonCache"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.CampaignsCache.getCampaignInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, campaignID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.CampaignsCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.Enum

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

**Additional Topics:** Equipment and Consumables

### personal_missions.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.Enum"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.Enum"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.OPERATION_11_LVL_RESTRICTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.OperationsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getOperationInfo"
  ], 
  "bases": [
    "potapov_quests.TileCache"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.OperationsCache.getOperationInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.OperationsCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PERSONAL_MISSIONS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/potapov_quests/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### personal_missions.PERSONAL_MISSION_REGULAR_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PM3QType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "branchByMissionID", 
    "finalMissionIDByOperationIDChainID", 
    "getPersonalMissionIDByName", 
    "getPersonalMissionIDByUniqueID", 
    "getPersonalMissionNameByID", 
    "hasMission", 
    "initialMissionQuestIDByOperationIDChainID", 
    "isPersonalMission", 
    "questByPersonalMissionID", 
    "questListByOperationIDChainID"
  ], 
  "bases": [
    "potapov_quests.PQCache"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.branchByMissionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, potapovQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.finalMissionIDByOperationIDChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.getPersonalMissionIDByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.getPersonalMissionIDByUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.getPersonalMissionNameByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.hasMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.initialMissionQuestIDByOperationIDChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

### personal_missions.PMCache.isPersonalMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMCache.questByPersonalMissionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

### personal_missions.PMCache.questListByOperationIDChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tileID, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMCache"
}

### personal_missions.PMProgressKeys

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

**Additional Topics:** Equipment and Consumables

### personal_missions.PMProgressKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.PMProgressKeys"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PMStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQStorage"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PM_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_FLAG"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_STATE"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.PM_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

**Additional Topics:** Equipment and Consumables

### personal_missions.QuestValidationSerializer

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

**Additional Topics:** Equipment and Consumables, Security and Validation

### personal_missions.QuestValidationSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions.QuestValidationSerializer"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### personal_missions.REGULAR_OPERATION_SPEC_LVL_RESTRICTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### personal_missions._createPMCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### personal_missions.g_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_PQCache__tileIDchainIDToInitialPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__questUniqueIDToPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__potapovQuestIDToQuestType", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__tileIDchainIDToPotapovQuestID", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PQCache__tileIDchainIDToFinalPotapovQuestID", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "personal_missions.PMCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.g_operationsCache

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
  "class": "personal_missions.OperationsCache"
}

**Additional Topics:** Equipment and Consumables

### personal_missions.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### personal_missions.isPersonalMissionsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams, branch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- personal_missions.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- personal_missions.PM_STATE - **INHERITS** -> potapov_quests.PQ_STATE (Runtime class __bases__)
- personal_missions - **IMPORTS** -> potapov_quests (Runtime module namespace reference)
- personal_missions.PM3QType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- personal_missions.QuestValidationSerializer - **INHERITS** -> persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- personal_missions.QuestValidationSerializer - **DECLARES_METHOD** -> personal_missions.QuestValidationSerializer.deserialize (Runtime class dictionary)
- personal_missions.CampaignsCache - **INHERITS** -> potapov_quests.SeasonCache (Runtime class __bases__)
- personal_missions.CampaignsCache - **DECLARES_METHOD** -> personal_missions.CampaignsCache.getCampaignInfo (Runtime class dictionary)
- personal_missions.PMStorage - **INHERITS** -> potapov_quests.PQStorage (Runtime class __bases__)
- personal_missions - **EXPOSES_RUNTIME_INSTANCE** -> personal_missions.PMCache (Instance found in module global namespace)
- personal_missions.PM_FLAG - **INHERITS** -> potapov_quests.PQ_FLAG (Runtime class __bases__)
- personal_missions.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions.Enum - **DECLARES_METHOD** -> personal_missions.Enum._member_type_ (Runtime class dictionary)
- personal_missions.Enum - **DECLARES_METHOD** -> personal_missions.Enum._convert (Runtime class dictionary)
- personal_missions.PMCache - **INHERITS** -> potapov_quests.PQCache (Runtime class __bases__)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.questListByOperationIDChainID (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.getPersonalMissionIDByUniqueID (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.hasMission (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.getPersonalMissionIDByName (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.questByPersonalMissionID (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.branchByMissionID (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.isPersonalMission (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.getPersonalMissionNameByID (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.initialMissionQuestIDByOperationIDChainID (Runtime class dictionary)
- personal_missions.PMCache - **DECLARES_METHOD** -> personal_missions.PMCache.finalMissionIDByOperationIDChainID (Runtime class dictionary)
- personal_missions - **IMPORTS** -> typing (Runtime module namespace reference)
- personal_missions.OperationsCache - **INHERITS** -> potapov_quests.TileCache (Runtime class __bases__)
- personal_missions.OperationsCache - **DECLARES_METHOD** -> personal_missions.OperationsCache.getOperationInfo (Runtime class dictionary)
- personal_missions.PMProgressKeys - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- personal_missions.PMProgressKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- personal_missions.PMProgressKeys - **DECLARES_METHOD** -> personal_missions.PMProgressKeys._member_type_ (Runtime class dictionary)
- personal_missions - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)
- personal_missions - **EXPOSES_RUNTIME_INSTANCE** -> personal_missions.OperationsCache (Instance found in module global namespace)