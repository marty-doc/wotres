# holiday_ops_common.ho_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.ho_constants
- **Objects:** 96
- **Updated:** 2026-12-02 11:19:58

## Objects

### holiday_ops_common.ho_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/ho_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "ALL_HO_TOYS_COLLECTIONS", 
    "BATTLE_PROGRESS_CATEGORY", 
    "CEIL_EPSILON", 
    "COLLECTION_SLOTS_XML_PATH", 
    "CURRENCY_RECORDS", 
    "CURRENT_EVENT_NAME", 
    "CURRENT_YEAR_BADGE_ID", 
    "CelebrityBattleQuestTypes", 
    "CelebrityQuestTokenParts", 
    "ConstInjector", 
    "CurrentHOConstants", 
    "CustomizationObjects", 
    "DEFAULT_OBJECT_UNLOCK_LEVEL", 
    "DEFAULT_XP_BONUS_CHOICE", 
    "EVENT_STATE", 
    "EntrypointState", 
    "FRIEND_CUSTOMIZATION_OBJECTS_MAP", 
    "FriendCustomizationObjects", 
    "GUEST_QUEST_DEFAULT_INDEX", 
    "HOATMReward", 
    "HOCurrency", 
    "HOFriendServiceDataTokens", 
    "HO_BRANCH_MAX_LEVEL", 
    "HO_BRANCH_MIN_LEVEL", 
    "HO_CURRENCY_IDX_TO_NAME", 
    "HO_CURRENCY_NAME_TO_IDX", 
    "HO_LOGS", 
    "HO_QUEST_GROUP_ID", 
    "HO_TOY_TEMPLATE", 
    "INVALID_TOY_ID", 
    "INV_TOYS_DEFAULT_VALUE", 
    "LEVEL_REWARD_ID_TEMPLATE", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_TOKEN", 
    "MAX_ATMOSPHERE_LVL", 
    "MAX_COLLECTION_LEVEL", 
    "MEGA_TOY_TYPES", 
    "MIN_ATMOSPHERE_LVL", 
    "MIN_TANK_SLOTS_LVL", 
    "OBJECT_MAX_LEVEL", 
    "OBJECT_MIN_LEVEL", 
    "PET_TOKEN", 
    "PET_TOKEN_LIFETIME", 
    "PREVIOUS_YEARS_BADGE_IDS", 
    "RANDOM_TYPE", 
    "RANDOM_VALUE", 
    "RewardKitSettings", 
    "SACK_CATEGORY_TO_LEVEL", 
    "SACK_LEVEL_TO_CATEGORY", 
    "SACK_OWNER_CUSTOMIZATION_SLOT_GROUP", 
    "SACK_OWNER_TOY_TYPES", 
    "SackLootBox", 
    "SoftException", 
    "TOKEN_VARIADIC_DISCOUNT_PREFIX", 
    "TOY_OBJECTS_IDS_BY_NAME", 
    "TOY_SEEN_MASK", 
    "TOY_TYPES", 
    "TOY_TYPES_BY_FRIEND_OBJECT", 
    "TOY_TYPES_BY_OBJECT", 
    "TOY_TYPES_BY_OBJECT_WITH_RANDOM", 
    "TOY_TYPES_WITH_RANDOM", 
    "TOY_TYPE_IDS_BY_NAME", 
    "TOY_USUAL_TYPES", 
    "ToyDropSources", 
    "ToyTypes", 
    "VARIADIC_DISCOUNTS_XML_PATH", 
    "YEARS", 
    "YEARS_INFO", 
    "_CURRENT_YEAR", 
    "_FIRST_ARCHIVE_YEAR", 
    "_LAST_ARCHIVE_YEAR", 
    "_makeATMRewardFullName", 
    "_makeATMRewardUnlockToken", 
    "absolute_import", 
    "basestring", 
    "constants", 
    "enum", 
    "getObjectByType", 
    "typing", 
    "viewitems"
  ]
}

### holiday_ops_common.ho_constants.BATTLE_PROGRESS_CATEGORY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HO_CHALLENGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### holiday_ops_common.ho_constants.CEIL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1e-09

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### holiday_ops_common.ho_constants.COLLECTION_SLOTS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/item_defs/ho27/slots.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.ho_constants.CURRENCY_RECORDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CREDITS_FACTOR", 
    "FREE_XP", 
    "FREE_XP_FACTOR", 
    "XP", 
    "XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.CURRENT_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

27

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers

### holiday_ops_common.ho_constants.CURRENT_YEAR_BADGE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

253

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.CelebrityBattleQuestTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DILIGENCE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.CelebrityQuestTokenParts"
}

**Additional Topics:** Missions and Objectives, Progression and Economy

### holiday_ops_common.ho_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.ConstInjector"
}

### holiday_ops_common.ho_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### holiday_ops_common.ho_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.ConstInjector"
}

### holiday_ops_common.ho_constants.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.CustomizationObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "WITH_RANDOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### holiday_ops_common.ho_constants.DEFAULT_OBJECT_UNLOCK_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.DEFAULT_XP_BONUS_CHOICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.EVENT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "ENABLED", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### holiday_ops_common.ho_constants.EntrypointState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "OPEN", 
    "POST_BATTLES", 
    "PRE_BATTLES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops_common.ho_constants.EntrypointState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.EntrypointState"
}

**Additional Topics:** Localization and Text

### holiday_ops_common.ho_constants.FriendCustomizationObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "FAIR", 
    "FIR", 
    "INSTALLATION", 
    "WITH_RANDOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### holiday_ops_common.ho_constants.GUEST_QUEST_DEFAULT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.HOATMReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MARKETPLACE", 
    "MARKETPLACE_TOKEN", 
    "SACK_OWNER", 
    "SACK_OWNER_TOKEN", 
    "ShortName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.HOATMReward.ShortName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.HOATMReward"
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.HOCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.HOFriendServiceDataTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "ALL", 
    "ALL_DECORATIONS", 
    "CELEBRITY_QUEST_COMPLETED", 
    "GUEST_ANIMS", 
    "GUEST_A_DECORATIONS", 
    "GUEST_A_QUEST_ANIM_1", 
    "GUEST_A_QUEST_ANIM_2", 
    "GUEST_A_QUEST_ANIM_3", 
    "GUEST_A_QUEST_COMPLETED", 
    "GUEST_A_QUEST_DECORATION_1", 
    "GUEST_A_QUEST_DECORATION_2", 
    "GUEST_A_QUEST_DECORATION_3", 
    "GUEST_A_QUEST_DECORATION_4", 
    "GUEST_A_QUEST_DECORATION_5", 
    "GUEST_A_QUEST_STORY_1", 
    "GUEST_QUESTS", 
    "HANGAR_DECORATIONS", 
    "HANGAR_DECORATION_FAIR", 
    "HANGAR_DECORATION_FIR", 
    "HANGAR_DECORATION_INSTALLATION", 
    "HO_PIGGY_BANK_RESOURCE_COLLECTING", 
    "SACK_OWNER_UNLOCK", 
    "UNLOCKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops_common.ho_constants.HO_BRANCH_MAX_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.HO_BRANCH_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.HO_LOGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "makeLogValueForXPBonusChoiceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.HO_LOGS.makeLogValueForXPBonusChoiceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.HO_LOGS"
}

### holiday_ops_common.ho_constants.HO_QUEST_GROUP_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho27:groupQuest

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### holiday_ops_common.ho_constants.HO_TOY_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho{}Toy

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.INVALID_TOY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.LEVEL_REWARD_ID_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:level:{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.MASTERY_CHALLENGE_DISCOUNT_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:mastery_discount_reward:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:mastery_challenge_reward_received

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.MASTERY_CHALLENGE_REWARD_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:mastery_challenge_reward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.MAX_ATMOSPHERE_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.MAX_COLLECTION_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.MIN_ATMOSPHERE_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.MIN_TANK_SLOTS_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### holiday_ops_common.ho_constants.OBJECT_MAX_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.OBJECT_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.PET_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:pet_obtained

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.PET_TOKEN_LIFETIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

936

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.RANDOM_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

random

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.RANDOM_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants.RewardKitSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CHRISTMAS", 
    "FAIRYTALE", 
    "NEW_YEAR", 
    "ORIENTAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration, XML and Game Configuration

### holiday_ops_common.ho_constants.SackLootBox

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "LEVEL_1", 
    "LEVEL_2", 
    "LEVEL_3", 
    "LEVEL_4", 
    "LEVEL_5", 
    "TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.SoftException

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

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.ho_constants.TOKEN_VARIADIC_DISCOUNT_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:vd

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops_common.ho_constants.TOY_SEEN_MASK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ANY", 
    "COLLECTION", 
    "INVENTORY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.ToyDropSources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ADVENT_CALENDAR", 
    "ALL", 
    "BIG_BOXES", 
    "CUSTOMIZATION_OBJECTS", 
    "GUEST", 
    "SACK_OWNER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.ToyTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.VARIADIC_DISCOUNTS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/item_defs/ho27/variadic_discounts.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.ho_constants.YEARS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE", 
    "YEAR27", 
    "getFullYearNumFromYearStr", 
    "getYearNumFromYearStr", 
    "getYearStrFromYearNum"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.YEARS.getFullYearNumFromYearStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS"
}

### holiday_ops_common.ho_constants.YEARS.getYearNumFromYearStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS"
}

### holiday_ops_common.ho_constants.YEARS.getYearStrFromYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS"
}

### holiday_ops_common.ho_constants.YEARS_INFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.ho_constants.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.ho_constants.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.ho_constants.YEARS_INFO"
}

### holiday_ops_common.ho_constants._CURRENT_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

27

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_constants._FIRST_ARCHIVE_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

18

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.ho_constants._LAST_ARCHIVE_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

26

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.ho_constants._makeATMRewardFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants._makeATMRewardUnlockToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.ho_constants.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### holiday_ops_common.ho_constants.getObjectByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slotType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.ho_constants.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops_common.ho_constants.HO_LOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HO_LOGS - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.HO_LOGS.makeLogValueForXPBonusChoiceID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops_common.ho_constants.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops_common.ho_constants.ToyDropSources - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.FriendCustomizationObjects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HOFriendServiceDataTokens - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CelebrityBattleQuestTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.ToyTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops_common.ho_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- holiday_ops_common.ho_constants.EntrypointState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops_common.ho_constants.EntrypointState - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.EntrypointState._member_type_ (Runtime class dictionary)
- holiday_ops_common.ho_constants.TOY_SEEN_MASK - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- holiday_ops_common.ho_constants.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops_common.ho_constants.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.ho_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- holiday_ops_common.ho_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.ConstInjector - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops_common.ho_constants.ConstInjector - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.ConstInjector.inject (Runtime class dictionary)
- holiday_ops_common.ho_constants.ConstInjector - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- holiday_ops_common.ho_constants.RewardKitSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CustomizationObjects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- holiday_ops_common.ho_constants.YEARS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.YEARS - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.ho_constants.YEARS - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.ho_constants.HOATMReward - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.HOATMReward - **DECLARES_METHOD** -> holiday_ops_common.ho_constants.HOATMReward.ShortName (Runtime class dictionary)
- holiday_ops_common.ho_constants.EVENT_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.CURRENCY_RECORDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_constants.SackLootBox - **INHERITS** -> __builtin__.object (Runtime class __bases__)