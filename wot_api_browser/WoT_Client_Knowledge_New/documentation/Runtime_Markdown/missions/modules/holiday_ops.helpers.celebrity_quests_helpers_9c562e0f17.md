# holiday_ops.helpers.celebrity_quests_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/holiday_ops.helpers.celebrity_quests_helpers
- **Objects:** 234
- **Updated:** 2026-12-02 11:19:42

## Objects

### holiday_ops.helpers.celebrity_quests_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/celebrity_quests_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "CELEBRITY_MARATHON_MASTERY_PREFIX", 
    "CELEBRITY_MARATHON_PREFIX", 
    "CELEBRITY_QUESTS_PREFIX", 
    "CELEBRITY_QUEST_GROUP", 
    "GuestQuestTokenActionType", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsConsts", 
    "GuestsQuestsTokens", 
    "HOCurrency", 
    "HolidayOps", 
    "ICelebritySceneController", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "QuestHelper", 
    "SackLootBox", 
    "TOKEN_VARIADIC_DISCOUNT_PREFIX", 
    "TOTAL_KEY", 
    "VariadicDiscount", 
    "_getGuestRewardsActionTypeChecker", 
    "_guestsQuestsAvailableDependenciesChecker", 
    "absolute_import", 
    "checkIsAllAvailableDiscountApplied", 
    "checkSacksBuyingAbility", 
    "dependency", 
    "findFirst", 
    "first", 
    "getAllRewardsQuests", 
    "getCelebrityMarathonQuests", 
    "getCelebrityMasteryQuests", 
    "getCelebrityQuestBonusesByFullQuestID", 
    "getCelebrityQuestByFullID", 
    "getCelebrityQuestCount", 
    "getCelebrityQuestSimplificationCost", 
    "getCelebrityQuests", 
    "getCelebrityTokens", 
    "getFinalCelebrityMarathonQuest", 
    "getFullSealTokensCount", 
    "getHolidayOpsSetting", 
    "getRewardCelebrityQuestBonusesByID", 
    "getRewardCelebrityQuestByFullID", 
    "getRewardCelebrityQuests", 
    "getSackOwnerLevel", 
    "getSealTokensCount", 
    "getTotalSacksCount", 
    "groupby", 
    "hasCelebrityBubble", 
    "isSackOwnerPageVisited", 
    "isUnseenCelebrityQuestsAvailable", 
    "iterAllTypeCelebrityActiveQuestsIDs", 
    "iterCelebrityActiveQuestsIDs", 
    "marathonTokenCountExtractor", 
    "masteryProgressionTokenCountExtractor", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.CELEBRITY_MARATHON_MASTERY_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_mrthn_clbty_mastery

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.CELEBRITY_MARATHON_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_mrthn_clbty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.CELEBRITY_QUESTS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_clbty

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.CELEBRITY_QUEST_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HOCelebrityQuest

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestQuestTokenActionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ANIM", 
    "DECORATION", 
    "STORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getGuestsActionQuests", 
    "_getTokensRewardCount", 
    "getAnimatedGuestQuests", 
    "getDecorationGuestQuests", 
    "getGuestNameByQuest", 
    "getGuestQuestByQuestID", 
    "getGuestsActionTokens", 
    "getHOGuestsQuestsConfig", 
    "getHOQuestsByGuest", 
    "getQuestActionToken", 
    "getQuestIndex", 
    "getQuestPrice", 
    "getQuestsIDs", 
    "getQuestsWithRewards", 
    "getStoryGuestQuests", 
    "hasAnyAvailableGuestQuest", 
    "hasQuestID", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper._getGuestsActionQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper._getTokensRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getGuestNameByQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getGuestsActionTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getStoryGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.hasQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.isQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GUESTS", 
    "QUEST", 
    "QUEST_BONUS", 
    "QUEST_DEPENDENCIES", 
    "QUEST_ID", 
    "QUEST_PRICE", 
    "QUEST_REWARDS", 
    "TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.HOCurrency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Timers and Scheduling

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.QuestHelper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.SackLootBox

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.TOKEN_VARIADIC_DISCOUNT_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:vd

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.TOTAL_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

total

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_VariadicDiscount__getVehicleDiscounts", 
    "_itemsCache", 
    "getDiscountValue", 
    "getID", 
    "getSelectedVehicle", 
    "getTankLevel", 
    "getVehiclesByDiscount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount._VariadicDiscount__getVehicleDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getTankLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getVehiclesByDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.helpers.celebrity_quests_helpers._getGuestRewardsActionTypeChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guestName, tokenType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers._guestsQuestsAvailableDependenciesChecker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.checkIsAllAvailableDiscountApplied

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.checkSacksBuyingAbility

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getAllRewardsQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityMarathonQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityMasteryQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityQuestBonusesByFullQuestID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityQuestByFullID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityQuestCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityQuestSimplificationCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getCelebrityTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getFinalCelebrityMarathonQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getFullSealTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getRewardCelebrityQuestBonusesByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.getRewardCelebrityQuestByFullID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.getRewardCelebrityQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fullReward=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.getSackOwnerLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getSealTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.getTotalSacksCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.groupby

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

groupby(iterable[, keyfunc]) -> create an iterator which returns
(key, sub-iterator) grouped by each value of key(value).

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.groupby.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.celebrity_quests_helpers.groupby"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.hasCelebrityBubble

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.isSackOwnerPageVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.isUnseenCelebrityQuestsAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.iterAllTypeCelebrityActiveQuestsIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.iterCelebrityActiveQuestsIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.helpers.celebrity_quests_helpers.marathonTokenCountExtractor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.helpers.celebrity_quests_helpers.masteryProgressionTokenCountExtractor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### holiday_ops.helpers.celebrity_quests_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.helpers.celebrity_quests_helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- holiday_ops.helpers.celebrity_quests_helpers.SackLootBox - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getSelectedVehicle (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount._VariadicDiscount__getVehicleDiscounts (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getVehiclesByDiscount (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getTankLevel (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.VariadicDiscount.getDiscountValue (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.celebrity_quests_helpers.GuestQuestTokenActionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.GuestsQuestsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isRewardQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isDayQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isBattleQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.QuestHelper - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.QuestHelper.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.helpers.celebrity_quests_helpers.groupby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.celebrity_quests_helpers.groupby - **DECLARES_METHOD** -> holiday_ops.helpers.celebrity_quests_helpers.groupby.next (Runtime class dictionary)