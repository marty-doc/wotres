# holiday_ops.messenger.formatters.token_quest_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/holiday_ops.messenger.formatters.token_quest_subformatters
- **Objects:** 193
- **Updated:** 2026-12-02 11:19:49

## Objects

### holiday_ops.messenger.formatters.token_quest_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/messenger/formatters/token_quest_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "CelebrityQuestTokenParts", 
    "ChallengeProgressionRewardFormatter", 
    "HOChallengeAchievesFormatter", 
    "HOLevelUpRewardFormatter", 
    "HOPiggyBankRewardFormatter", 
    "HOQuestAchievesFormatter", 
    "HO_LEVEL_PREFIX", 
    "HO_PIGGY_BANK_MARATHON_PREFIX", 
    "ICelebritySceneController", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "MAX_ATMOSPHERE_LVL", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "R", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "g_settings", 
    "getRewardsForQuests", 
    "int2roman", 
    "isRomanNumberForbidden", 
    "re"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChallengeProgressionRewardFormatter__MARATHON_MASTERY_PREFIX", 
    "_ChallengeProgressionRewardFormatter__MESSAGE_TEMPLATE", 
    "_ChallengeProgressionRewardFormatter__QUEST_PREFIX", 
    "_ChallengeProgressionRewardFormatter__celebritySceneController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CUSTOMIZATION_ORDER", 
    "_HOChallengeAchievesFormatter__getCustomizationOrder", 
    "_HOChallengeAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_extractAchievements", 
    "_processHOCoinTokens", 
    "_processHOSealTokens", 
    "_processHOTankmanTokens", 
    "_processHOVariadicDiscount", 
    "_processTankmanToken", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__getCustomizationOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__makeQuestsAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOCoinTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOSealTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOTankmanTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication, Vehicles

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOVariadicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processTankmanToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication, Vehicles

### holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_deleteColorAndFontAccentuation", 
    "_eventsCache", 
    "_getTemplateName", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._getTemplateName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventsCache", 
    "_hoController", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter._processHOTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HO_LEVEL_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:level

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.HO_PIGGY_BANK_MARATHON_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_piggy_bank_reward_level

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication, Store and Purchases

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Equipment and Consumables

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Equipment and Consumables

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.MAX_ATMOSPHERE_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### holiday_ops.messenger.formatters.token_quest_subformatters.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, questIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### holiday_ops.messenger.formatters.token_quest_subformatters.isRomanNumberForbidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.defaultdict.copy (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **INHERITS** -> holiday_ops.messenger.formatters.service_channel.HOQuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOSealTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOCoinTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOVariadicDiscount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processHOTankmanTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._HOChallengeAchievesFormatter__getCustomizationOrder (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._extractAchievements (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOChallengeAchievesFormatter._processTankmanToken (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.ChallengeProgressionRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.start (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.init (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.update (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters - **IMPORTS** -> re (Runtime module namespace reference)
- holiday_ops.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter._processHOTokens (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOQuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._deleteColorAndFontAccentuation (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOLevelUpRewardFormatter._getTemplateName (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.HOPiggyBankRewardFormatter.format (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> holiday_ops.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- holiday_ops.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> holiday_ops.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)