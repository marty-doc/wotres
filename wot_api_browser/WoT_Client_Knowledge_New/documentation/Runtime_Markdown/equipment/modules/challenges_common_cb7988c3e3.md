# challenges_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/challenges_common
- **Objects:** 52
- **Updated:** 2026-12-02 10:57:58

## Objects

### challenges_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/challenges_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CHALLENGES_FAIL_QUEST_POSTFIX", 
    "CHALLENGES_PDATA_KEY", 
    "CHALLENGES_QUEST_PREFIX", 
    "CHALLENGE_MIN_VEHICLE_LEVEL", 
    "CHALLENGE_TOKEN_TYPE_TO_PREFIX", 
    "ChallengeConfig", 
    "ChallengeDifficulties", 
    "ChallengeMainRewardTypes", 
    "ChallengeTokenPrefixes", 
    "ChallengeTokenType", 
    "ChallengeTypes", 
    "ChallengesConfig", 
    "Enum", 
    "TYPE_CHECKING", 
    "_Enum", 
    "absolute_import", 
    "isChallengeFailQuest", 
    "isChallengeQuest", 
    "isChallengeToken", 
    "makeChallengeFailQuestID", 
    "makeChallengeTokenID", 
    "time", 
    "unique", 
    "viewitems"
  ]
}

### challenges_common.CHALLENGES_FAIL_QUEST_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:fail

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### challenges_common.CHALLENGES_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

challenges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### challenges_common.CHALLENGES_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

challenge:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### challenges_common.CHALLENGE_MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### challenges_common.ChallengeConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "allowedCompletions", 
    "attempts", 
    "challengeID", 
    "challengeType", 
    "difficulty", 
    "finishTime", 
    "freeRestartsPerCompletion", 
    "getTokenID", 
    "isAvailable", 
    "isEnabled", 
    "mainRewardType", 
    "priority", 
    "quests", 
    "restartPrice", 
    "startTime", 
    "tokenIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.allowedCompletions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.attempts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.challengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.challengeType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.difficulty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.finishTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.freeRestartsPerCompletion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.isAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.mainRewardType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### challenges_common.ChallengeConfig.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### challenges_common.ChallengeConfig.restartPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.startTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeConfig.tokenIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengeConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengeDifficulties

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### challenges_common.ChallengeDifficulties._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.ChallengeDifficulties"
}

### challenges_common.ChallengeMainRewardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "CREDITS", 
    "CREW_MEMBER", 
    "CRYSTAL", 
    "EMPTY", 
    "EQUIP_COIN", 
    "FREE_XP", 
    "GOLD", 
    "IMPROVED_EQUIPMENT", 
    "STYLE_2D", 
    "STYLE_3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

**Additional Topics:** Progression and Economy

### challenges_common.ChallengeMainRewardTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.ChallengeMainRewardTypes"
}

**Additional Topics:** Progression and Economy

### challenges_common.ChallengeTokenPrefixes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "ATTEMPT", 
    "BASE", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### challenges_common.ChallengeTokenType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "ATTEMPT", 
    "QUEST", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### challenges_common.ChallengeTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "REGULAR", 
    "SPECIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### challenges_common.ChallengeTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.ChallengeTypes"
}

### challenges_common.ChallengesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "challengesConfigs", 
    "challengesIDs", 
    "enabledChallengesIDs", 
    "getChallengeConfig", 
    "isEnabled", 
    "specialChallengesIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengesConfig.challengesConfigs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengesConfig.challengesIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengesConfig.enabledChallengesIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengesConfig.getChallengeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengesConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.ChallengesConfig.specialChallengesIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "challenges_common.ChallengesConfig"
}

**Additional Topics:** Resources and Configuration

### challenges_common.Enum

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

### challenges_common.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.Enum"
}

### challenges_common.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common.Enum"
}

### challenges_common.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### challenges_common._Enum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue", 
    "makeValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### challenges_common._Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common._Enum"
}

### challenges_common._Enum.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common._Enum"
}

### challenges_common._Enum.makeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "challenges_common._Enum"
}

### challenges_common.isChallengeFailQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### challenges_common.isChallengeQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### challenges_common.isChallengeToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### challenges_common.makeChallengeFailQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### challenges_common.makeChallengeTokenID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenType, challengeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### challenges_common.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### challenges_common.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- challenges_common.ChallengeTokenPrefixes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengeDifficulties - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- challenges_common.ChallengeDifficulties - **DECLARES_METHOD** -> challenges_common.ChallengeDifficulties._member_type_ (Runtime class dictionary)
- challenges_common.ChallengeTokenType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengeTypes - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- challenges_common.ChallengeTypes - **DECLARES_METHOD** -> challenges_common.ChallengeTypes._member_type_ (Runtime class dictionary)
- challenges_common.ChallengeConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.restartPrice (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.difficulty (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.attempts (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.startTime (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.mainRewardType (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.challengeID (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_METHOD** -> challenges_common.ChallengeConfig.getTokenID (Runtime class dictionary)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.finishTime (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.freeRestartsPerCompletion (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.challengeType (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.isEnabled (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.allowedCompletions (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.priority (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.quests (Runtime property descriptor)
- challenges_common.ChallengeConfig - **DECLARES_METHOD** -> challenges_common.ChallengeConfig.isAvailable (Runtime class dictionary)
- challenges_common.ChallengeConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengeConfig.tokenIDs (Runtime property descriptor)
- challenges_common.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- challenges_common.Enum - **DECLARES_METHOD** -> challenges_common.Enum._member_type_ (Runtime class dictionary)
- challenges_common.Enum - **DECLARES_METHOD** -> challenges_common.Enum._convert (Runtime class dictionary)
- challenges_common.ChallengeMainRewardTypes - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- challenges_common.ChallengeMainRewardTypes - **DECLARES_METHOD** -> challenges_common.ChallengeMainRewardTypes._member_type_ (Runtime class dictionary)
- challenges_common - **IMPORTS** -> time (Runtime module namespace reference)
- challenges_common.ChallengesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- challenges_common.ChallengesConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengesConfig.specialChallengesIDs (Runtime property descriptor)
- challenges_common.ChallengesConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengesConfig.enabledChallengesIDs (Runtime property descriptor)
- challenges_common.ChallengesConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengesConfig.isEnabled (Runtime property descriptor)
- challenges_common.ChallengesConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengesConfig.challengesIDs (Runtime property descriptor)
- challenges_common.ChallengesConfig - **DECLARES_METHOD** -> challenges_common.ChallengesConfig.getChallengeConfig (Runtime class dictionary)
- challenges_common.ChallengesConfig - **DECLARES_PROPERTY** -> challenges_common.ChallengesConfig.challengesConfigs (Runtime property descriptor)
- challenges_common._Enum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- challenges_common._Enum - **DECLARES_METHOD** -> challenges_common._Enum._member_type_ (Runtime class dictionary)
- challenges_common._Enum - **DECLARES_METHOD** -> challenges_common._Enum.makeValue (Runtime class dictionary)
- challenges_common._Enum - **DECLARES_METHOD** -> challenges_common._Enum.hasValue (Runtime class dictionary)