# items.tankmen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.tankmen
- **Objects:** 233
- **Updated:** 2026-12-02 11:20:18

## Objects

### items.tankmen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/tankmen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 163, 
  "attribute_names": [
    "ACTIVE_NOT_GROUP_SKILLS", 
    "ALL_SKILLS_MASK", 
    "Any", 
    "COMMANDER_ADDITION_RATIO", 
    "COMMON_SKILLS", 
    "COMMON_SKILLS_ORDERED", 
    "COMMON_SKILL_ROLE_TYPE", 
    "Cache", 
    "CrewBooksCache", 
    "CrewSkinsCache", 
    "Dict", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "ITEM_DEFS_PATH", 
    "ITEM_TYPES", 
    "LEARNABLE_ACTIVE_SKILLS", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "List", 
    "MAX_FREE_SKILLS_SIZE", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILLS_EFFICIENCY_XP", 
    "MAX_SKILLS_IN_RECRUIT_TOKEN", 
    "MAX_SKILL_LEVEL", 
    "MAX_XP_REUSE_FRACTION", 
    "MIN_ROLE_LEVEL", 
    "MIN_XP_REUSE_FRACTION", 
    "NO_SKILL", 
    "NO_SLOT", 
    "NPS", 
    "OperationsRestrictions", 
    "Optional", 
    "PassportCache", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RECRUIT_TMAN_TOKEN_TOTAL_PARTS", 
    "ROLES", 
    "ROLES_AND_COMMON_SKILLS", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SKILLS_BY_ROLES_ORDERED", 
    "SKILL_INDICES", 
    "SKILL_LEVELS_PER_RANK", 
    "SKILL_NAMES", 
    "Sequence", 
    "Set", 
    "SkillUtilization", 
    "SoftException", 
    "TYPE_CHECKING", 
    "TankmanDescr", 
    "TankmanFlags", 
    "Tuple", 
    "UNLEARNABLE_SKILLS", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG", 
    "VEHICLE_WOT_PLUS_TAG", 
    "_CREW_BOOKS_XML_PATH", 
    "_CREW_SKINS_XML_PATH", 
    "_LEVELUP_K1", 
    "_LEVELUP_K2", 
    "_MAX_FREE_XP", 
    "_createNationsConfig", 
    "_g_crewSkinsConfig", 
    "_g_levelXpCosts", 
    "_g_nationsConfig", 
    "_g_skillXpCosts", 
    "_g_skillsConfig", 
    "_g_tankmenGroupNames", 
    "_g_totalFirstSkillXpCost", 
    "_getItemByCompactDescr", 
    "_makeLevelXpCosts", 
    "_makeSkillXpCosts", 
    "absolute_import", 
    "acceptOn", 
    "bisectLE", 
    "chain", 
    "crewMemberPreviewProducer", 
    "crew_books_constants", 
    "crew_skins_constants", 
    "defaultdict", 
    "distinctFrom", 
    "division", 
    "findBestGroupByGroupIDs", 
    "findGroupsByIDs", 
    "fixObsoleteNames", 
    "g_cache", 
    "generateCompactDescr", 
    "generatePassport", 
    "generateRecruitToken", 
    "generateSkills", 
    "generateTankmen", 
    "getCommanderGroup", 
    "getCommanderInfo", 
    "getCommanderSkinID", 
    "getCrewGroups", 
    "getGroupTags", 
    "getItemByCompactDescr", 
    "getLessMasteredIDX", 
    "getNationConfig", 
    "getNationGroups", 
    "getNextUniqueID", 
    "getNextUniqueIDs", 
    "getRecruitInfoFromToken", 
    "getSkillRoleType", 
    "getSkillsConfig", 
    "getSkillsMask", 
    "getSpecialVoiceTag", 
    "getTankmanDeviceNameByIdxInCrew", 
    "getTankmanGroup", 
    "getTankmenGroupNames", 
    "getTankmenWithTag", 
    "getTokenFromRecruitInfo", 
    "hasTagInTankmenGroup", 
    "init", 
    "isItemWithCompactDescrExist", 
    "isRestorable", 
    "iterAffectedRolesByEquipment", 
    "makeTmanDescrByTmanData", 
    "map", 
    "math", 
    "maxAttempts", 
    "nations", 
    "ownVehicleHasTags", 
    "packByte", 
    "parseIntCompactDescr", 
    "parseNationSpecAndRole", 
    "partial", 
    "passportProducer", 
    "passport_generator", 
    "pdc", 
    "presetSkillsFromCfg", 
    "random", 
    "readCrewBooksCacheFromXML", 
    "readCrewSkinsCacheFromXML", 
    "round_py2_style_int", 
    "s", 
    "skills_components", 
    "skills_constants", 
    "skills_readers", 
    "sortTankmanRoles", 
    "stripNonBattle", 
    "struct", 
    "tankmenGroupCanChangeRole", 
    "tankmenGroupHasRole", 
    "tankmen_cfg", 
    "tankmen_components", 
    "tankmen_readers", 
    "unpackByte", 
    "unpackCrewParams", 
    "validateCrewToLearnCrewBook", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "x", 
    "xrange", 
    "zip"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.COMMANDER_ADDITION_RATIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.COMMON_SKILL_ROLE_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

common

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.Cache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Cache__crewBooks", 
    "_Cache__crewSkins", 
    "crewBooks", 
    "crewSkins", 
    "initCrewBooks", 
    "initCrewSkins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.Cache.crewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Cache"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.Cache.crewSkins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Cache"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.Cache.initCrewBooks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pricesCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Cache"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.Cache.initCrewSkins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pricesCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Cache"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.CrewBooksCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "books", 
    "getCrewBookExp", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "rarityGroups", 
    "validateBookPersonality", 
    "validateCrewBookNation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.CrewBooksCache.getCrewBookExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.CrewBooksCache"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.CrewBooksCache.validateBookPersonality

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId, tmanInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.CrewBooksCache"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.CrewBooksCache.validateCrewBookNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.CrewBooksCache"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.CrewSkinsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_validateItem", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "skins", 
    "validateCrewSkin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.CrewSkinsCache._validateItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanDescr, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.CrewSkinsCache"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.CrewSkinsCache.validateCrewSkin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tmanDescr, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.CrewSkinsCache"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.Dict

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

**Additional Topics:** Vehicles

### items.tankmen.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Dict"
}

**Additional Topics:** Vehicles

### items.tankmen.EXTENDED_VEHICLE_TYPE_ID_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.tankmen.ITEM_DEFS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Vehicles

### items.tankmen.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** Vehicles

### items.tankmen.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### items.tankmen.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### items.tankmen.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### items.tankmen.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.List"
}

**Additional Topics:** Vehicles

### items.tankmen.MAX_FREE_SKILLS_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.MAX_SKILLS_EFFICIENCY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.MAX_SKILLS_EFFICIENCY_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.MAX_SKILLS_IN_RECRUIT_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.MAX_XP_REUSE_FRACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### items.tankmen.MIN_ROLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.tankmen.MIN_XP_REUSE_FRACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### items.tankmen.NO_SKILL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.NO_SLOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.tankmen.NPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles

### items.tankmen.OperationsRestrictions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OperationsRestrictions__groupTags", 
    "isPassportReplacementForbidden"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Vehicles

### items.tankmen.OperationsRestrictions.isPassportReplacementForbidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.OperationsRestrictions"
}

**Additional Topics:** Missions and Objectives, Vehicles

### items.tankmen.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.PassportCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.RECRUIT_TMAN_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tman_template

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### items.tankmen.RECRUIT_TMAN_TOKEN_TOTAL_PARTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.tankmen.SKILL_LEVELS_PER_RANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.Sequence._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Sequence"
}

**Additional Topics:** Vehicles

### items.tankmen.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Set"
}

**Additional Topics:** Vehicles

### items.tankmen.SkillUtilization

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_SKILL", 
    "FREE_SKILL", 
    "MAJOR_SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.SoftException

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

**Additional Topics:** Logging and Diagnostics, Vehicles

### items.tankmen.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr._TankmanDescr__findAffordableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel, skillNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr._TankmanDescr__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, battleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr._TankmanDescr__levelUpLastSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr._TankmanDescr__paramsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr._TankmanDescr__readSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd, numSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr._updateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.addSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.addXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills

### items.tankmen.TankmanDescr.checkRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionType, errorMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills

### items.tankmen.TankmanDescr.dropIrrelevantSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.dropSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.dropSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.getActiveBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getActiveSkillsMask

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getBattleXpGainFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Battle Logic, Vehicles

### items.tankmen.TankmanDescr.getBonusSkillsForRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getFullSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getNewBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getNewSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getPassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.getPossibleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getResidualXpForNextSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.getRoleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getSkillLevelFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillsNum, availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getSkillsCountFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getSkillsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getTotalSkillsProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getTotalSkillsProgressPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.getXpCostForSkillsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillLevel, lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.gid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.hasMaxEfficiency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.hasSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.irrelevantSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.isFreeDropSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.isFreeSkillCompletionRequiped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curUtilization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.isMaxSkillXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.isMaxedXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.isOwnVehicleOrPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles, Store and Purchases

### items.tankmen.TankmanDescr.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.lastSkillNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.lastSkillSeqNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.levelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fromSkillLevel, skillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.nativeRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.needEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.needXpForMaxSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.needXpForVeteran

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.replaceFreeSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldSkillName, newSkillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.respecialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.selectedBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.selectedFreeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.selectedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.selectedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.skillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.skillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.skillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.totalBonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.totalMajorSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.TankmanDescr.totalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.truncateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanDescr.validatePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Security and Validation, Vehicles

### items.tankmen.TankmanDescr.validateSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.TankmanDescr.validateSkillEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.TankmanDescr.validateSkillUtilization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.TankmanDescr.vehicleTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DISABLE_FIRST_SKILL_RESET", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "HAS_BONUS_SKILLS_FLAG", 
    "HAS_FREE_SKILLS_FLAG", 
    "IS_FEMALE_FLAG", 
    "IS_PREMIUM_FLAG", 
    "MORE_FLAGS_FLAG", 
    "OFFSET_BEFORE_FLAGS", 
    "_len", 
    "extendedVehicleTypeID", 
    "firstSkillResetDisabled", 
    "fromCD", 
    "fromCDWithOffset", 
    "hasBonusSkills", 
    "hasFreeSkills", 
    "isFemale", 
    "isPremium", 
    "len", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanFlags.fromCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compactDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanFlags.fromCDWithOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compactDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanFlags.len

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankmen.TankmanFlags.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.TankmanFlags"
}

**Additional Topics:** Vehicles

### items.tankmen.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.Tuple"
}

**Additional Topics:** Vehicles

### items.tankmen.VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

noCrewTransferPenalty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles, Crew and Skills

### items.tankmen.VEHICLE_WOT_PLUS_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wotPlus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### items.tankmen._CREW_BOOKS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/crewBooks/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, File System and Packages, Vehicles

### items.tankmen._CREW_SKINS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/crewSkins/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, File System and Packages, Vehicles

### items.tankmen._LEVELUP_K1

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### items.tankmen._LEVELUP_K2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles

### items.tankmen._createNationsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### items.tankmen._g_crewSkinsConfig

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Crew and Skills, Resources and Configuration, Vehicles

### items.tankmen._g_tankmenGroupNames

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Vehicles

### items.tankmen._g_totalFirstSkillXpCost

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

210060

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen._getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen._makeLevelXpCosts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen._makeSkillXpCosts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.acceptOn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.bisectLE

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.chain"
}

**Additional Topics:** Vehicles

### items.tankmen.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.chain"
}

**Additional Topics:** Vehicles

### items.tankmen.crewMemberPreviewProducer

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### items.tankmen.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Vehicles

### items.tankmen.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.defaultdict"
}

**Additional Topics:** Vehicles

### items.tankmen.distinctFrom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (old=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.findBestGroupByGroupIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (firstNameGroupID, lastNameGroupID, iconGroupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.findGroupsByIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groups, isFemale, firstNameID, secondNameID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.fixObsoleteNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.generateCompactDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.generatePassport

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.generateRecruitToken

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.generateSkills

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role, skillsMask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.generateTankmen

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getCommanderGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getCommanderInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewDescrs, crewInvIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getCommanderSkinID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewDescs, crewIDs, crewSkins)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getCrewGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getGroupTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium, isFemale, firstNameID, secondNameID, iconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getItemByCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getLessMasteredIDX

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmenDescrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getNationConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicles

### items.tankmen.getNationGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getNextUniqueID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (databaseID, lastID, nationID, isPremium, groupID, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getNextUniqueIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (databaseID, lastFirstNameID, lastLastNameID, lastIconID, nationID, isPremium, fnGroupID, lnGroupID, iGroupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getRecruitInfoFromToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenName, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getSkillRoleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getSkillsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Resources and Configuration, Vehicles

### items.tankmen.getSkillsMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skills)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getSpecialVoiceTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankman, specialSoundCtrl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Vehicles

### items.tankmen.getTankmanDeviceNameByIdxInCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (idxInCrew, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.getTankmanGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getTankmenGroupNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getTankmenWithTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, isPremium, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.getTokenFromRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.hasTagInTankmenGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, groupID, isPremium, tag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (preloadEverything, pricesToCollect)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.isItemWithCompactDescrExist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.isRestorable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tankmanCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.iterAffectedRolesByEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.makeTmanDescrByTmanData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tmanData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Maps and Environment, Vehicles

### items.tankmen.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.map"
}

**Additional Topics:** Maps and Environment, Vehicles

### items.tankmen.maxAttempts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (count=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.ownVehicleHasTags

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.packByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.parseNationSpecAndRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.partial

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

**Additional Topics:** Vehicles

### items.tankmen.passportProducer

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.passport_generator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.presetSkillsFromCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.readCrewBooksCacheFromXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, folder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.readCrewSkinsCacheFromXML

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pricesCache, cache, folder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Vehicles

### items.tankmen.s

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gunner_smoothTurret

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### items.tankmen.sortTankmanRoles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roles, rolesOrder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.stripNonBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicles

### items.tankmen.tankmenGroupCanChangeRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, groupID, isPremium)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.tankmenGroupHasRole

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, groupID, isPremium, role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.unpackByte

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (char)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### items.tankmen.unpackCrewParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Vehicles

### items.tankmen.validateCrewToLearnCrewBook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crew, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Security and Validation, Vehicles

### items.tankmen.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### items.tankmen.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### items.tankmen.x

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### items.tankmen.xrange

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

**Additional Topics:** Vehicles

### items.tankmen.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### items.tankmen.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.tankmen.zip"
}

**Additional Topics:** Vehicles

## Relationships

- items.tankmen.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.isRestorable (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.roleID (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getActiveSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.skillLevel (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.isUnique (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.nativeRoles (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.addSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.replacePassport (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.group (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.addXP (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getRestrictions (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.freeXP (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.totalXP (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.freeSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.selectedSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.validatePassport (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.dropSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.skills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._updateRank (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.kpi (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.roleLevel (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.hasSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.skillLevels (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getSkillsMask (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.dropSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.truncateXP (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.isMaxedXp (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.bonusSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.respecialize (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.validateSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.gid (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getPassport (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_PROPERTY** -> items.tankmen.TankmanDescr.earnedSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr - **DECLARES_METHOD** -> items.tankmen.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- items.tankmen.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.chain - **DECLARES_METHOD** -> items.tankmen.chain.from_iterable (Runtime class dictionary)
- items.tankmen.chain - **DECLARES_METHOD** -> items.tankmen.chain.next (Runtime class dictionary)
- items.tankmen - **IMPORTS** -> random (Runtime module namespace reference)
- items.tankmen.PassportCache - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.tankmen - **IMPORTS** -> items.components.tankmen_components (Runtime module namespace reference)
- items.tankmen.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.zip - **DECLARES_METHOD** -> items.tankmen.zip.next (Runtime class dictionary)
- items.tankmen.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.tankmen.Tuple - **DECLARES_METHOD** -> items.tankmen.Tuple._gorg (Runtime class dictionary)
- items.tankmen - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.tankmen.CrewSkinsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.CrewSkinsCache - **DECLARES_METHOD** -> items.tankmen.CrewSkinsCache._validateItem (Runtime class dictionary)
- items.tankmen.CrewSkinsCache - **DECLARES_METHOD** -> items.tankmen.CrewSkinsCache.validateCrewSkin (Runtime class dictionary)
- items.tankmen.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- items.tankmen.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- items.tankmen.Set - **DECLARES_METHOD** -> items.tankmen.Set._gorg (Runtime class dictionary)
- items.tankmen.OperationsRestrictions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.OperationsRestrictions - **DECLARES_METHOD** -> items.tankmen.OperationsRestrictions.isPassportReplacementForbidden (Runtime class dictionary)
- items.tankmen - **IMPORTS** -> items.components.skills_components (Runtime module namespace reference)
- items.tankmen - **IMPORTS** -> nations (Runtime module namespace reference)
- items.tankmen.Cache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.Cache - **DECLARES_METHOD** -> items.tankmen.Cache.initCrewBooks (Runtime class dictionary)
- items.tankmen.Cache - **DECLARES_METHOD** -> items.tankmen.Cache.crewBooks (Runtime class dictionary)
- items.tankmen.Cache - **DECLARES_METHOD** -> items.tankmen.Cache.crewSkins (Runtime class dictionary)
- items.tankmen.Cache - **DECLARES_METHOD** -> items.tankmen.Cache.initCrewSkins (Runtime class dictionary)
- items.tankmen.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.tankmen.defaultdict - **DECLARES_METHOD** -> items.tankmen.defaultdict.copy (Runtime class dictionary)
- items.tankmen.TankmanFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.TankmanFlags - **DECLARES_METHOD** -> items.tankmen.TankmanFlags.fromCD (Runtime class dictionary)
- items.tankmen.TankmanFlags - **DECLARES_METHOD** -> items.tankmen.TankmanFlags.fromCDWithOffset (Runtime class dictionary)
- items.tankmen.TankmanFlags - **DECLARES_PROPERTY** -> items.tankmen.TankmanFlags.len (Runtime property descriptor)
- items.tankmen.TankmanFlags - **DECLARES_METHOD** -> items.tankmen.TankmanFlags.pack (Runtime class dictionary)
- items.tankmen.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen - **IMPORTS** -> items.components.crew_skins_constants (Runtime module namespace reference)
- items.tankmen - **IMPORTS** -> items.readers.skills_readers (Runtime module namespace reference)
- items.tankmen.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.tankmen.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.tankmen.Dict - **DECLARES_METHOD** -> items.tankmen.Dict._gorg (Runtime class dictionary)
- items.tankmen.CrewBooksCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.CrewBooksCache - **DECLARES_METHOD** -> items.tankmen.CrewBooksCache.validateBookPersonality (Runtime class dictionary)
- items.tankmen.CrewBooksCache - **DECLARES_METHOD** -> items.tankmen.CrewBooksCache.validateCrewBookNation (Runtime class dictionary)
- items.tankmen.CrewBooksCache - **DECLARES_METHOD** -> items.tankmen.CrewBooksCache.getCrewBookExp (Runtime class dictionary)
- items.tankmen - **IMPORTS** -> items.readers.tankmen_readers (Runtime module namespace reference)
- items.tankmen - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- items.tankmen - **IMPORTS** -> math (Runtime module namespace reference)
- items.tankmen - **IMPORTS** -> items.tankmen_cfg (Runtime module namespace reference)
- items.tankmen.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen.map - **DECLARES_METHOD** -> items.tankmen.map.next (Runtime class dictionary)
- items.tankmen.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- items.tankmen.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- items.tankmen.List - **DECLARES_METHOD** -> items.tankmen.List._gorg (Runtime class dictionary)
- items.tankmen - **IMPORTS** -> struct (Runtime module namespace reference)
- items.tankmen.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items.tankmen.Sequence - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- items.tankmen.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- items.tankmen.Sequence - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- items.tankmen.Sequence - **INHERITS** -> typing.Container (Runtime class __bases__)
- items.tankmen.Sequence - **DECLARES_METHOD** -> items.tankmen.Sequence._gorg (Runtime class dictionary)
- items.tankmen.SkillUtilization - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.tankmen - **IMPORTS** -> items.components.crew_books_constants (Runtime module namespace reference)
- items.tankmen - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- items.tankmen - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)