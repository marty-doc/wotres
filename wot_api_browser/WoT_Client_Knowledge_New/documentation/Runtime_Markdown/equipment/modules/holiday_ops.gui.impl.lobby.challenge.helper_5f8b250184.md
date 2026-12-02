# holiday_ops.gui.impl.lobby.challenge.helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.challenge.helper
- **Objects:** 76
- **Updated:** 2026-12-02 11:19:12

## Objects

### holiday_ops.gui.impl.lobby.challenge.helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/challenge/helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "CelebrityQuestTokenParts", 
    "HoChallengeCondFormatter", 
    "HoChallengeQuestParams", 
    "IItemsCache", 
    "MASTERY_CHALLENGE_DISCOUNT_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN", 
    "MASTERY_CHALLENGE_REWARD_TOKEN", 
    "MISSIONS_ALIASES", 
    "MasteryProgressionRewardLevelModel", 
    "MissionBonusAndPostBattleCondFormatter", 
    "OVERLAY_BONUS_NAMES", 
    "PETS", 
    "RewardState", 
    "STYLE_3D", 
    "VEHICLES", 
    "Win", 
    "_getHasOverlay", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fillMasteryProgression", 
    "findFirst", 
    "first", 
    "getAdvancedBonusName", 
    "getCelebrityMasteryQuests", 
    "getChallengeBonusPacker", 
    "getFullSealTokensCount", 
    "getLastMasteryQuest", 
    "getMasteryBonus", 
    "getMasteryDiscountPercent", 
    "getMasteryProgressionBonusPacker", 
    "getMasteryProgressionRewardState", 
    "getSortedMasteryQuestsIDs", 
    "logging", 
    "masteryProgressionTokenCountExtractor", 
    "packBonusModelAndTooltipData", 
    "packHoChallengeBonuses", 
    "parseHoChallengeQuestsParams", 
    "reprSlots", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts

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

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "_packSeparator"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeQuestParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "condCurrent", 
    "condTotal", 
    "iconKey", 
    "isCumulative", 
    "levelCondition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MASTERY_CHALLENGE_DISCOUNT_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:mastery_discount_reward:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MASTERY_CHALLENGE_REWARD_RECEIVED_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:mastery_challenge_reward_received

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.MASTERY_CHALLENGE_REWARD_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:mastery_challenge_reward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getProgress", 
    "getRewards", 
    "getRewardsType", 
    "setProgress", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_packSeparator", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter._packSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.PETS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pets

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.RewardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "OBTAINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.RewardState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.RewardState"
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.STYLE_3D

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

customizations_style_3d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.VEHICLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicles

### holiday_ops.gui.impl.lobby.challenge.helper.Win

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getValue", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition", 
    "gui.server_events.conditions._Negatable"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.Win.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.Win"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.Win.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.challenge.helper.Win"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper._getHasOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### holiday_ops.gui.impl.lobby.challenge.helper.fillMasteryProgression

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getAdvancedBonusName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getCelebrityMasteryQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.getChallengeBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getFullSealTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getLastMasteryQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryDiscountPercent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.getMasteryProgressionRewardState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.getSortedMasteryQuestsIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.masteryProgressionTokenCountExtractor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### holiday_ops.gui.impl.lobby.challenge.helper.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.packHoChallengeBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.challenge.helper.parseHoChallengeQuestsParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.challenge.helper.reprSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.challenge.helper.MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter.format (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MissionBonusAndPostBattleCondFormatter._packSeparator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.RewardState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.RewardState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.RewardState._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packCondition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packConditions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._packSeparator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeCondFormatter._getFormattedField (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.challenge.helper.Win - **INHERITS** -> gui.server_events.conditions._Condition (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.Win - **INHERITS** -> gui.server_events.conditions._Negatable (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.Win - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.Win.negate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.Win - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.Win.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.HoChallengeQuestParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.getProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.challenge.helper.MasteryProgressionRewardLevelModel.setProgress (Runtime class dictionary)