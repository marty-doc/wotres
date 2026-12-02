# quest_xml_source

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/quest_xml_source
- **Objects:** 97
- **Updated:** 2026-12-02 11:22:32

## Objects

### quest_xml_source

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/quest_xml_source.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "ARENA_BONUS_TYPE", 
    "ATTACK_REASONS", 
    "ArenaType", 
    "BinarySetDossierBlockBuilder", 
    "DEFAULT_QUEST_FINISH_TIME", 
    "DEFAULT_QUEST_START_TIME", 
    "EVENT_TYPE", 
    "IGR_TYPE", 
    "LOG_WARNING", 
    "MAX_BONUS_LIMIT", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "NEAREST_TIME_BOUNDARY", 
    "QUESTS_SUPPORTED_EXCLUDE_TAGS", 
    "QUEST_BONUS_TYPES", 
    "QUEST_RUN_FLAGS", 
    "QuestValidationSerializer", 
    "RECORD_DB_IDS", 
    "ROLE_LABEL_TO_TYPE", 
    "ResMgr", 
    "SoftException", 
    "Source", 
    "StaticSizeBlockBuilder", 
    "StripVisitor", 
    "VEHICLE_CLASS_INDICES", 
    "WGPickleSerializer", 
    "XMLNode", 
    "_WEEKDAYS", 
    "_YEAR", 
    "absolute_import", 
    "accountDossierLayout", 
    "checkLogExtInfoLen", 
    "collectSections", 
    "deepcopy", 
    "getBattleResultsNames", 
    "getRealmFilePath", 
    "intern", 
    "isFileWithCurrentRealm", 
    "isFileWithRealm", 
    "nations", 
    "pformat", 
    "readBonusSection", 
    "readUTC", 
    "sys", 
    "time", 
    "timeDataToUTC", 
    "typing", 
    "vehicleDossierLayout", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.ACCOUNT_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Missions and Objectives

### quest_xml_source.BinarySetDossierBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BinarySetDossierBlockBuilder__buildValueToPosition", 
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.BinarySetDossierBlockBuilder"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.BinarySetDossierBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.BinarySetDossierBlockBuilder"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.DEFAULT_QUEST_START_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.EVENT_TYPE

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

### quest_xml_source.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Missions and Objectives

### quest_xml_source.MAX_BONUS_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.NEAREST_TIME_BOUNDARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

nearestTimeBoundary

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.QUEST_RUN_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLICK", 
    "LOGIN", 
    "NAME_TO_TYPE", 
    "POSTBATTLE", 
    "POSTRANKED", 
    "RANGE", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.QuestValidationSerializer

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

**Additional Topics:** Missions and Objectives, Security and Validation

### quest_xml_source.QuestValidationSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.QuestValidationSerializer"
}

**Additional Topics:** Missions and Objectives, Security and Validation

### quest_xml_source.SoftException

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

### quest_xml_source.Source

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_Source__getAvailableBonuses", 
    "_Source__getConditionReaders", 
    "_Source__readBattleFilter_BonusTypes", 
    "_Source__readBattleFilter_CamouflageKind", 
    "_Source__readBattleFilter_GeometryNames", 
    "_Source__readBattleResultsConditionList", 
    "_Source__readConditionComplex_true", 
    "_Source__readCondition_DateTimeOrFloat", 
    "_Source__readCondition_IGRType", 
    "_Source__readCondition_achievements", 
    "_Source__readCondition_attackReason", 
    "_Source__readCondition_bool", 
    "_Source__readCondition_consumables", 
    "_Source__readCondition_consume", 
    "_Source__readCondition_correspondedEquipment", 
    "_Source__readCondition_cumulative", 
    "_Source__readCondition_cumulativeSum", 
    "_Source__readCondition_dossierRecord", 
    "_Source__readCondition_false", 
    "_Source__readCondition_float", 
    "_Source__readCondition_groupBy", 
    "_Source__readCondition_installedModules", 
    "_Source__readCondition_int", 
    "_Source__readCondition_keyResults", 
    "_Source__readCondition_rammingInfo", 
    "_Source__readCondition_set", 
    "_Source__readCondition_string", 
    "_Source__readCondition_true", 
    "_Source__readCritName", 
    "_Source__readGroupContent", 
    "_Source__readHeader", 
    "_Source__readListAccountAttributes", 
    "_Source__readListOfInts", 
    "_Source__readMetaSection", 
    "_Source__readVehicleFilter_classes", 
    "_Source__readVehicleFilter_excludeTags", 
    "_Source__readVehicleFilter_levels", 
    "_Source__readVehicleFilter_nations", 
    "_Source__readVehicleFilter_roles", 
    "_Source__readVehicleFilter_types", 
    "_Source__readVehicleTypeList", 
    "_Source__readXML", 
    "_Source__stripServerQuestData", 
    "readFromExternalFile", 
    "readFromInternalFile", 
    "readFromString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__getConditionReaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readBattleFilter_BonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### quest_xml_source.Source._Source__readBattleFilter_CamouflageKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Detection and Visibility, Missions and Objectives

### quest_xml_source.Source._Source__readBattleFilter_GeometryNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### quest_xml_source.Source._Source__readBattleResultsConditionList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionReaders, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### quest_xml_source.Source._Source__readConditionComplex_true

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionReaders, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_DateTimeOrFloat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_IGRType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_achievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### quest_xml_source.Source._Source__readCondition_attackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_bool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_consumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_consume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_correspondedEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_cumulative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_cumulativeSum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionReaders, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_dossierRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_false

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_float

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_groupBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_installedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_int

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_keyResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_rammingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_string

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCondition_true

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readCritName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readGroupContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType, questSection, curTime, gStartTime, gFinishTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readListAccountAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### quest_xml_source.Source._Source__readListOfInts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__readMetaSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### quest_xml_source.Source._Source__readVehicleFilter_classes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readVehicleFilter_excludeTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readVehicleFilter_levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readVehicleFilter_nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readVehicleFilter_roles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readVehicleFilter_types

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, section, node)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readVehicleTypeList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives, Vehicles

### quest_xml_source.Source._Source__readXML

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source._Source__stripServerQuestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questClientData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### quest_xml_source.Source.readFromExternalFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, gStartTime, gFinishTime, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source.readFromInternalFile

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.Source.readFromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xml, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.Source"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StaticSizeBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StaticSizeBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.StaticSizeBlockBuilder"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StripVisitor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ValuesMerger", 
    "_StripVisitor__getShownProbability", 
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StripVisitor.ValuesMerger

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.StripVisitor"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StripVisitor._StripVisitor__getShownProbability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.StripVisitor"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StripVisitor.onAllOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.StripVisitor"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StripVisitor.onGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.StripVisitor"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.StripVisitor.onOneOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storage, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.StripVisitor"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.WGPickleSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.WGPickleSerializer.deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serializedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.WGPickleSerializer"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.WGPickleSerializer.rollbackSideEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.WGPickleSerializer"
}

**Additional Topics:** Visual Effects, Missions and Objectives

### quest_xml_source.WGPickleSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.WGPickleSerializer"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.XMLNode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addChild", 
    "bonus", 
    "bonusDelayed", 
    "getChildNode", 
    "getFirstChildValue", 
    "groupContent", 
    "info", 
    "isExistChildNode", 
    "name", 
    "questClientConditions", 
    "relatedGroup", 
    "scripts", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### quest_xml_source.XMLNode.addChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.XMLNode"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### quest_xml_source.XMLNode.getChildNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.XMLNode"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### quest_xml_source.XMLNode.getFirstChildValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.XMLNode"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### quest_xml_source.XMLNode.isExistChildNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "quest_xml_source.XMLNode"
}

**Additional Topics:** Missions and Objectives, XML and Game Configuration

### quest_xml_source._YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31556926

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.checkLogExtInfoLen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info, infoName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.collectSections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### quest_xml_source.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.getBattleResultsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Missions and Objectives

### quest_xml_source.getRealmFilePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filepath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Missions and Objectives

### quest_xml_source.intern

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

### quest_xml_source.isFileWithCurrentRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.isFileWithRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.pformat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.readBonusSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### quest_xml_source.readUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.timeDataToUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### quest_xml_source.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### quest_xml_source.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- quest_xml_source.QuestValidationSerializer - **INHERITS** -> persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- quest_xml_source.QuestValidationSerializer - **DECLARES_METHOD** -> quest_xml_source.QuestValidationSerializer.deserialize (Runtime class dictionary)
- quest_xml_source.StripVisitor - **INHERITS** -> optional_bonuses.NodeVisitor (Runtime class __bases__)
- quest_xml_source.StripVisitor - **DECLARES_METHOD** -> quest_xml_source.StripVisitor.onOneOf (Runtime class dictionary)
- quest_xml_source.StripVisitor - **DECLARES_METHOD** -> quest_xml_source.StripVisitor.onGroup (Runtime class dictionary)
- quest_xml_source.StripVisitor - **DECLARES_METHOD** -> quest_xml_source.StripVisitor.ValuesMerger (Runtime class dictionary)
- quest_xml_source.StripVisitor - **DECLARES_METHOD** -> quest_xml_source.StripVisitor._StripVisitor__getShownProbability (Runtime class dictionary)
- quest_xml_source.StripVisitor - **DECLARES_METHOD** -> quest_xml_source.StripVisitor.onAllOf (Runtime class dictionary)
- quest_xml_source - **IMPORTS** -> typing (Runtime module namespace reference)
- quest_xml_source - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- quest_xml_source.WGPickleSerializer - **INHERITS** -> persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- quest_xml_source.WGPickleSerializer - **DECLARES_METHOD** -> quest_xml_source.WGPickleSerializer.deserialize (Runtime class dictionary)
- quest_xml_source.WGPickleSerializer - **DECLARES_METHOD** -> quest_xml_source.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- quest_xml_source.WGPickleSerializer - **DECLARES_METHOD** -> quest_xml_source.WGPickleSerializer.serialize (Runtime class dictionary)
- quest_xml_source - **IMPORTS** -> sys (Runtime module namespace reference)
- quest_xml_source.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- quest_xml_source.Source - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCritName (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_float (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_achievements (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_keyResults (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleFilter_types (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleFilter_classes (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readHeader (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readConditionComplex_true (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_consumables (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_true (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleFilter_levels (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleFilter_roles (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleTypeList (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_bool (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readBattleFilter_BonusTypes (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readGroupContent (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_rammingInfo (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readListOfInts (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source.readFromString (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readListAccountAttributes (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_set (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readMetaSection (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleFilter_nations (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readVehicleFilter_excludeTags (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_groupBy (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__getAvailableBonuses (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_string (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_IGRType (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source.readFromInternalFile (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_false (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readBattleResultsConditionList (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_dossierRecord (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readXML (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_correspondedEquipment (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__getConditionReaders (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readBattleFilter_GeometryNames (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_int (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_attackReason (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_DateTimeOrFloat (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_installedModules (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_cumulative (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_cumulativeSum (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source.readFromExternalFile (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readBattleFilter_CamouflageKind (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__readCondition_consume (Runtime class dictionary)
- quest_xml_source.Source - **DECLARES_METHOD** -> quest_xml_source.Source._Source__stripServerQuestData (Runtime class dictionary)
- quest_xml_source - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- quest_xml_source - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- quest_xml_source - **IMPORTS** -> nations (Runtime module namespace reference)
- quest_xml_source.StaticSizeBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- quest_xml_source.StaticSizeBlockBuilder - **DECLARES_METHOD** -> quest_xml_source.StaticSizeBlockBuilder.build (Runtime class dictionary)
- quest_xml_source.BinarySetDossierBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- quest_xml_source.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> quest_xml_source.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- quest_xml_source.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> quest_xml_source.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- quest_xml_source - **IMPORTS** -> time (Runtime module namespace reference)
- quest_xml_source.XMLNode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- quest_xml_source.XMLNode - **DECLARES_METHOD** -> quest_xml_source.XMLNode.isExistChildNode (Runtime class dictionary)
- quest_xml_source.XMLNode - **DECLARES_METHOD** -> quest_xml_source.XMLNode.addChild (Runtime class dictionary)
- quest_xml_source.XMLNode - **DECLARES_METHOD** -> quest_xml_source.XMLNode.getFirstChildValue (Runtime class dictionary)
- quest_xml_source.XMLNode - **DECLARES_METHOD** -> quest_xml_source.XMLNode.getChildNode (Runtime class dictionary)