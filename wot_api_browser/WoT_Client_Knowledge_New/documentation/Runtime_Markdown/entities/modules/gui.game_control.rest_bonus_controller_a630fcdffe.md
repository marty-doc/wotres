# gui.game_control.rest_bonus_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.rest_bonus_controller
- **Objects:** 161
- **Updated:** 2026-12-02 11:05:28

## Objects

### gui.game_control.rest_bonus_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/rest_bonus_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_TO_QUEUE_TYPE", 
    "EVENT_CLIENT_DATA", 
    "EVENT_TYPE", 
    "Event", 
    "EventInfoModel", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRestBonusController", 
    "REST_BONUS_ACCESS_TOKEN", 
    "REST_BONUS_BASE_FACTOR", 
    "REST_BONUS_PREFIX", 
    "REST_BONUS_XP_FACTOR_BONUS", 
    "RestBonusController", 
    "SEPARATOR", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging", 
    "time_utils", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.EVENT_CLIENT_DATA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EVENT_CLIENT_DATA.REVISION

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EVENT_CLIENT_DATA"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EVENT_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.rest_bonus_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.rest_bonus_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.rest_bonus_controller.IRestBonusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IRestBonusController.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IRestBonusController.getActualXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IRestBonusController.getDailyResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IRestBonusController.getRestBonusExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IRestBonusController.getXpFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.IRestBonusController.hasActiveBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IRestBonusController.isRestBonusQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.IRestBonusController.restBonusQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.IRestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.REST_BONUS_ACCESS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rest_bonus:xp_boost:token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.REST_BONUS_BASE_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.REST_BONUS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rest_bonus

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.REST_BONUS_XP_FACTOR_BONUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

xpFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_RestBonusController__addListeners", 
    "_RestBonusController__clear", 
    "_RestBonusController__eventsCache", 
    "_RestBonusController__expiryTime", 
    "_RestBonusController__getActiveBattleQuests", 
    "_RestBonusController__hasQuestQueueType", 
    "_RestBonusController__initQuestsCache", 
    "_RestBonusController__isQuestAvailable", 
    "_RestBonusController__itemsCache", 
    "_RestBonusController__lobbyContext", 
    "_RestBonusController__onItemsCacheUpdated", 
    "_RestBonusController__onSettingsChanged", 
    "_RestBonusController__removeListeners", 
    "_RestBonusController__validateBattleQuests", 
    "_questsCache", 
    "dailyXPFactor", 
    "fini", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRestBonusController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__getActiveBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__hasQuestQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__initQuestsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__isQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest, queueType, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__onItemsCacheUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__validateBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.getActualXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.getDailyResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.getRestBonusExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.getXpFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.hasActiveBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController.isRestBonusQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.RestBonusController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.RestBonusController.restBonusQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.rest_bonus_controller.RestBonusController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.rest_bonus_controller.SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_control.rest_bonus_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.rest_bonus_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.rest_bonus_controller.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel._getStatus (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.game_control.rest_bonus_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.rest_bonus_controller.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IRestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.rest_bonus_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.rest_bonus_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.rest_bonus_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.rest_bonus_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.rest_bonus_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.rest_bonus_controller.RestBonusController - **INHERITS** -> skeletons.gui.game_control.IRestBonusController (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.RestBonusController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__isQuestAvailable (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__onItemsCacheUpdated (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.fini (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__clear (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__hasQuestQueueType (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__removeListeners (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__validateBattleQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onDisconnected (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__initQuestsCache (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onLobbyInited (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.RestBonusController.restBonusQuests (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__addListeners (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__getActiveBattleQuests (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_PROPERTY** -> gui.game_control.rest_bonus_controller.RestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController._RestBonusController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.rest_bonus_controller.RestBonusController - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.RestBonusController.getXpFactor (Runtime class dictionary)
- gui.game_control.rest_bonus_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.rest_bonus_controller.EVENT_CLIENT_DATA - **DECLARES_METHOD** -> gui.game_control.rest_bonus_controller.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- gui.game_control.rest_bonus_controller - **IMPORTS** -> Event (Runtime module namespace reference)