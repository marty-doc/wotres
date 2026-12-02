# gui.server_events.event_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.event_items
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:13

## Objects

### gui.server_events.event_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/event_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 118, 
  "attribute_names": [
    "ABCMeta", 
    "ACHIEVEMENT_BLOCK", 
    "AccountRequirements", 
    "Action", 
    "ActionData", 
    "BATTLE_MATTERS_COMPENSATION_QUEST_ID", 
    "BATTLE_MATTERS_INTERMEDIATE_QUEST_ID", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BattleMattersQuest", 
    "BattleMattersQuestBuilder", 
    "BattleMattersTokenQuest", 
    "BattleMattersTokenQuestBuilder", 
    "BonusConditions", 
    "CONTITIONS_SCOPE", 
    "DEFAULTS_GROUPS", 
    "DISPLAY_TYPE", 
    "DailyEpicTokenQuest", 
    "DailyQuest", 
    "DailyQuestBuilder", 
    "DailyTokenQuestBuilder", 
    "Group", 
    "GroupQuestBuilder", 
    "IConnectionManager", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IQuestBuilder", 
    "LOG_ERROR", 
    "MapsTrainingPostBattleConditions", 
    "MapsTrainingQuest", 
    "MapsTrainingQuestBuilder", 
    "MotiveQuest", 
    "MotiveQuestBuilder", 
    "NEWBIES_QUESTS_PASS_TOKEN", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_30", 
    "PM3_ROLE_TO_ICON_NAME", 
    "PMCampaign", 
    "PMOperation", 
    "PM_BRANCH", 
    "PM_BRANCH_TO_FINAL_PAWN_COST", 
    "PM_FLAG", 
    "PersonalMission", 
    "PersonalMissionsProgressRequester", 
    "PersonalQuest", 
    "PersonalQuestBuilder", 
    "PostBattleConditions", 
    "PreBattleConditions", 
    "PremiumQuest", 
    "PremiumQuestBuilder", 
    "QUESTS", 
    "QUEST_PROGRESS_STATE", 
    "Quest", 
    "R", 
    "RES_ICONS", 
    "RankedQuest", 
    "RankedQuestBuilder", 
    "ServerEventAbstract", 
    "SimpleBonus", 
    "TOKEN_SHOP", 
    "TokenQuest", 
    "TokenQuestAccountRequirements", 
    "TokenQuestBuilder", 
    "VEHICLE_TYPES_ORDER", 
    "ValidationResult", 
    "Vehicle", 
    "VehicleRequirements", 
    "WeeklyQuest", 
    "WeeklyQuestBuilder", 
    "WeeklyQuestInfo", 
    "_PMS", 
    "_getConditionLbl", 
    "_getTileIconPath", 
    "_isBattleMattersQuestAvailable", 
    "_logger", 
    "backport", 
    "compareBonuses", 
    "compareModifiers", 
    "constants", 
    "createAction", 
    "createQuest", 
    "dependency", 
    "events_helpers", 
    "findFirst", 
    "finders", 
    "first", 
    "getBonuses", 
    "getGroupTypeByID", 
    "getIdxFromQuestID", 
    "getLinkedActionID", 
    "getLocalizedData", 
    "getModifierObj", 
    "getQualificationBattlesCountFromID", 
    "getQuestConfig", 
    "getTileGrayOverIconPath", 
    "getTileGrayUpIconPath", 
    "getTileNormalOverIconPath", 
    "getTileNormalUpIconPath", 
    "i18n", 
    "isDailyQuest", 
    "isPremium", 
    "isQualificationQuestID", 
    "isWeeklyQuest", 
    "logging", 
    "namedtuple", 
    "nations", 
    "operator", 
    "registerQuestBuilders", 
    "time", 
    "time_utils", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### gui.server_events.event_items.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BATTLE_MATTERS_INTERMEDIATE_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

intermediate_battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BATTLE_MATTERS_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_matters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BattleMattersQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BattleMattersQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.BattleMattersQuestBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BattleMattersQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.BattleMattersQuestBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BattleMattersTokenQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BattleMattersTokenQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuestBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.BattleMattersTokenQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.BattleMattersTokenQuestBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.CONTITIONS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DIFF", 
    "FULL", 
    "MAIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.DEFAULTS_GROUPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FOR_CURRENT_VEHICLE", 
    "MARATHON_QUESTS", 
    "MOTIVE_QUESTS", 
    "PREMIUM_QUESTS", 
    "REGULAR_GROUPED_QUESTS", 
    "UNGROUPED_ACTIONS", 
    "UNGROUPED_QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.DailyEpicTokenQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getDescription", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.TokenQuest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyEpicTokenQuest.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.DailyEpicTokenQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyEpicTokenQuest.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.DailyEpicTokenQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getLevel", 
    "getSortKey", 
    "getUserName", 
    "isBonus"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyQuest.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyQuest.getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyQuest.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.DailyQuest.isBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.DailyQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Group

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_data", 
    "_groupID", 
    "_id", 
    "getGroupContent", 
    "getGroupEvents", 
    "getLinkedAction", 
    "getMainQuest", 
    "getUserName", 
    "isMapsTrainingQuest", 
    "isMarathon", 
    "isPremium", 
    "isRegularQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.getGroupContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, srvEvents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.getGroupEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.getLinkedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.getMainQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Group.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.isMapsTrainingQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.isMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Group.isPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.event_items.Group.isRegularQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionalCheckers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Group"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache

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

### gui.server_events.event_items.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.event_items.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.event_items.IQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.MapsTrainingPostBattleConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.PostBattleConditions"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.server_events.event_items.MapsTrainingPostBattleConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.MapsTrainingPostBattleConditions"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.server_events.event_items.MapsTrainingQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.MapsTrainingQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.MapsTrainingQuestBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.MapsTrainingQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.MapsTrainingQuestBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 99, 
  "attribute_names": [
    "_PMOperation__achievements", 
    "_PMOperation__bonuses", 
    "_PMOperation__branch", 
    "_PMOperation__disabled", 
    "_PMOperation__finalQuests", 
    "_PMOperation__freeTokensCount", 
    "_PMOperation__freeTokensTotalCount", 
    "_PMOperation__getOperationMissionCategoryIconPath", 
    "_PMOperation__getVehDetailsFromTokens", 
    "_PMOperation__hasRequiredVehicles", 
    "_PMOperation__id", 
    "_PMOperation__info", 
    "_PMOperation__initialQuests", 
    "_PMOperation__isAwardAchieved", 
    "_PMOperation__isPaused", 
    "_PMOperation__isUnlocked", 
    "_PMOperation__isWithAwardListBranch", 
    "_PMOperation__isWithoutAwardListBranch", 
    "_PMOperation__pmPointsMaxCount", 
    "_PMOperation__pmPointsTotalCount", 
    "_PMOperation__quests", 
    "_PMOperation__requiredLevel", 
    "_PMOperation__rewardHonorQuest", 
    "_PMOperation__rewardQuest", 
    "_PMOperation__tokens", 
    "_PMOperation__vehDetails", 
    "addQuest", 
    "getAchievements", 
    "getAllianceID", 
    "getAwardListRewardHonorQuest", 
    "getBonuses", 
    "getBranch", 
    "getBranchName", 
    "getCampaignID", 
    "getChainByClassifierAttr", 
    "getChainClassifier", 
    "getChainDescription", 
    "getChainIcon", 
    "getChainMajorTag", 
    "getChainName", 
    "getChainSize", 
    "getChainSortKey", 
    "getChainTotalTokensCount", 
    "getChainsCount", 
    "getCompletedFinalQuests", 
    "getCompletedQuests", 
    "getFinalQuests", 
    "getFreeTokensCount", 
    "getFreeTokensTotalCount", 
    "getFullCompletedQuests", 
    "getID", 
    "getIconID", 
    "getInProgressQuests", 
    "getInitialQuests", 
    "getIterationChain", 
    "getMaxPmPointsCount", 
    "getName", 
    "getNextOperationIDs", 
    "getPMAwardListVehicleBonus", 
    "getPawnedQuests", 
    "getPrice", 
    "getQuests", 
    "getQuestsByFilter", 
    "getQuestsCount", 
    "getQuestsInChainByFilter", 
    "getRequiredVehicleLevel", 
    "getRewardQuest", 
    "getShortUserName", 
    "getSmallChainIcon", 
    "getTokens", 
    "getTokensCount", 
    "getTokensPawnedCount", 
    "getTotalPmPointsCount", 
    "getTotalTokensCount", 
    "getUserDescription", 
    "getUserName", 
    "getVehDetails", 
    "getVehicleBonus", 
    "hasCollectedAllPoints", 
    "hasRequiredVehicles", 
    "isActive", 
    "isAvailable", 
    "isAwardAchieved", 
    "isCompleted", 
    "isDisabled", 
    "isFullCompleted", 
    "isInProgress", 
    "isPaused", 
    "isStarted", 
    "isUnlocked", 
    "isWithAwardListBranch", 
    "isWithoutAwardListBranch", 
    "setDisabledState", 
    "setRequiredVehicleLevel", 
    "updateProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation._PMOperation__getOperationMissionCategoryIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (size, classifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.event_items.PMOperation._PMOperation__getVehDetailsFromTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hiddenQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.addQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getAllianceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getAwardListRewardHonorQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getBranchName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getCampaignID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getChainByClassifierAttr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainClassifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainMajorTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainTotalTokensCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getChainsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getCompletedFinalQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getFinalQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getFreeTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getFreeTokensTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getFullCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getInProgressQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getInitialQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getIterationChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getMaxPmPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getNextOperationIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getPMAwardListVehicleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getPawnedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getQuestsByFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getQuestsInChainByFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getRequiredVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getRewardQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PMOperation.getShortUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getSmallChainIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chainID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getTokensPawnedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getTotalPmPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getTotalTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getVehDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.getVehicleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.hasCollectedAllPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.hasRequiredVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isAwardAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isFullCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isWithAwardListBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.isWithoutAwardListBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.setDisabledState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.setRequiredVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PMOperation.updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qp, hiddenQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PMOperation"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PM_BRANCH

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PersonalQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PersonalQuest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "expiryTime", 
    "getFinishTime", 
    "getFinishTimeRawInUTC", 
    "getRequiredToken", 
    "postBattleCond", 
    "preBattleCond", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PersonalQuest.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PersonalQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PersonalQuest.getFinishTimeRawInUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PersonalQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PersonalQuest.getRequiredToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PersonalQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.PostBattleConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PostBattleConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PostBattleConditions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PreBattleConditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.PreBattleConditions._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.PreBattleConditions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.server_events.event_items.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.event_items.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.event_items.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.event_items.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.event_items.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.event_items.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.event_items.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, File System and Packages

### gui.server_events.event_items.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.event_items.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.event_items.RankedQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RankedQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RankedQuestBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.RankedQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.RankedQuestBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.TokenQuest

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
    "_checkConditions"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.TokenQuest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.TokenQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.TokenQuestAccountRequirements

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.AccountRequirements"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.TokenQuestAccountRequirements._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.TokenQuestAccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.WeeklyQuest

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
    "getInfo", 
    "getUserName"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.WeeklyQuest.getInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.WeeklyQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.WeeklyQuest.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.WeeklyQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.WeeklyQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.WeeklyQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.WeeklyQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.WeeklyQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.event_items.WeeklyQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.event_items.compareModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modName1, modName2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.createAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventType, aID, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.getLinkedActionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID, actions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.event_items.getQualificationBattlesCountFromID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.server_events.event_items.getTileGrayOverIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tileIconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.getTileGrayUpIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tileIconID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.server_events.event_items.isDailyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.isWeeklyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.event_items.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.event_items.MapsTrainingQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.MapsTrainingQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.MapsTrainingQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.MapsTrainingQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.Group - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.isPremium (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.getGroupContent (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.isMapsTrainingQuest (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.isRegularQuest (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.getGroupEvents (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.getLinkedAction (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.isMarathon (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.getMainQuest (Runtime class dictionary)
- gui.server_events.event_items.Group - **DECLARES_METHOD** -> gui.server_events.event_items.Group.getUserName (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.event_items.RES_ICONS - **DECLARES_METHOD** -> gui.server_events.event_items.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getTotalPmPointsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getCompletedFinalQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getInitialQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainClassifier (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.setDisabledState (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.updateProgress (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getAchievements (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getCampaignID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation._PMOperation__getVehDetailsFromTokens (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getAllianceID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isDisabled (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isStarted (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainDescription (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainByClassifierAttr (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getBranch (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getFullCompletedQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getPawnedQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getFreeTokensTotalCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isWithAwardListBranch (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.setRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getShortUserName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getPMAwardListVehicleBonus (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getIterationChain (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getRewardQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getQuestsInChainByFilter (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getRequiredVehicleLevel (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getVehDetails (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isPaused (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getAwardListRewardHonorQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getIconID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getQuestsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainSortKey (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getID (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isWithoutAwardListBranch (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getMaxPmPointsCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getVehicleBonus (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getInProgressQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.addQuest (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getFinalQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation._PMOperation__getOperationMissionCategoryIconPath (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainSize (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getSmallChainIcon (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getUserDescription (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getPrice (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isUnlocked (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getTokens (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getQuestsByFilter (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getTotalTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainMajorTag (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isActive (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isFullCompleted (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isAwardAchieved (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isInProgress (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.hasCollectedAllPoints (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getTokensPawnedCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getBranchName (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getCompletedQuests (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainTotalTokensCount (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getNextOperationIDs (Runtime class dictionary)
- gui.server_events.event_items.PMOperation - **DECLARES_METHOD** -> gui.server_events.event_items.PMOperation.getChainIcon (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.server_events.event_items - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.server_events.event_items - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.server_events.event_items - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.server_events.event_items.DEFAULTS_GROUPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.TokenQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.TokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.TokenQuest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.start (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.init (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.update (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.event_items.IEventsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.event_items.PreBattleConditions - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.PreBattleConditions - **DECLARES_METHOD** -> gui.server_events.event_items.PreBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.CONTITIONS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- gui.server_events.event_items.ABCMeta - **DECLARES_METHOD** -> gui.server_events.event_items.ABCMeta._dump_registry (Runtime class dictionary)
- gui.server_events.event_items.ABCMeta - **DECLARES_METHOD** -> gui.server_events.event_items.ABCMeta.register (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingPostBattleConditions - **INHERITS** -> gui.server_events.parsers.PostBattleConditions (Runtime class __bases__)
- gui.server_events.event_items.MapsTrainingPostBattleConditions - **DECLARES_METHOD** -> gui.server_events.event_items.MapsTrainingPostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuest - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuest.getInfo (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuest - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_PROPERTY** -> gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.Quest - **DECLARES_METHOD** -> gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- gui.server_events.event_items.TokenQuestAccountRequirements - **INHERITS** -> gui.server_events.parsers.AccountRequirements (Runtime class __bases__)
- gui.server_events.event_items.TokenQuestAccountRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.TokenQuestAccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.event_items.DailyQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.DailyQuest - **DECLARES_METHOD** -> gui.server_events.event_items.DailyQuest.isBonus (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest - **DECLARES_METHOD** -> gui.server_events.event_items.DailyQuest.getLevel (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest - **DECLARES_METHOD** -> gui.server_events.event_items.DailyQuest.getSortKey (Runtime class dictionary)
- gui.server_events.event_items.DailyQuest - **DECLARES_METHOD** -> gui.server_events.event_items.DailyQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.PersonalQuest - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalQuest.getFinishTimeRawInUTC (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuest - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalQuest.getFinishTime (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuest - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalQuest.getRequiredToken (Runtime class dictionary)
- gui.server_events.event_items.RankedQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.RankedQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.RankedQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.IQuestBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersTokenQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyEpicTokenQuest - **INHERITS** -> gui.server_events.event_items.TokenQuest (Runtime class __bases__)
- gui.server_events.event_items.DailyEpicTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.DailyEpicTokenQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.DailyEpicTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.DailyEpicTokenQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items - **EXPOSES_RUNTIME_INSTANCE** -> logging.RootLogger (Instance found in module global namespace)
- gui.server_events.event_items.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.event_items.PostBattleConditions - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.PostBattleConditions - **DECLARES_METHOD** -> gui.server_events.event_items.PostBattleConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.event_items.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.event_items.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.event_items.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.event_items.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.event_items.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.event_items.Action - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.Action - **DECLARES_METHOD** -> gui.server_events.event_items.Action.getUserType (Runtime class dictionary)
- gui.server_events.event_items.Action - **DECLARES_METHOD** -> gui.server_events.event_items.Action.getActions (Runtime class dictionary)
- gui.server_events.event_items.Action - **DECLARES_METHOD** -> gui.server_events.event_items.Action.getModifiersDict (Runtime class dictionary)
- gui.server_events.event_items.Action - **DECLARES_METHOD** -> gui.server_events.event_items.Action.getModifiers (Runtime class dictionary)
- gui.server_events.event_items.Action - **DECLARES_PROPERTY** -> gui.server_events.event_items.Action.linkedQuests (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.isConnected (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.areaID (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.loginName (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.disconnect (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.url (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.databaseID (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.server_events.event_items.IConnectionManager - **DECLARES_PROPERTY** -> gui.server_events.event_items.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.server_events.event_items.IConnectionManager - **DECLARES_METHOD** -> gui.server_events.event_items.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.server_events.event_items.ActionData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.event_items.ActionData - **DECLARES_PROPERTY** -> gui.server_events.event_items.ActionData.uiDecoration (Runtime property descriptor)
- gui.server_events.event_items.ActionData - **DECLARES_METHOD** -> gui.server_events.event_items.ActionData._make (Runtime class dictionary)
- gui.server_events.event_items.ActionData - **DECLARES_PROPERTY** -> gui.server_events.event_items.ActionData.discountObj (Runtime property descriptor)
- gui.server_events.event_items.ActionData - **DECLARES_PROPERTY** -> gui.server_events.event_items.ActionData.priority (Runtime property descriptor)
- gui.server_events.event_items.ActionData - **DECLARES_METHOD** -> gui.server_events.event_items.ActionData._replace (Runtime class dictionary)
- gui.server_events.event_items.ActionData - **DECLARES_METHOD** -> gui.server_events.event_items.ActionData._asdict (Runtime class dictionary)
- gui.server_events.event_items.DailyQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.DailyQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.DailyQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.DailyQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.PersonalQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.PersonalQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.event_items.ValidationResult - **DECLARES_METHOD** -> gui.server_events.event_items.ValidationResult._make (Runtime class dictionary)
- gui.server_events.event_items.ValidationResult - **DECLARES_PROPERTY** -> gui.server_events.event_items.ValidationResult.isValid (Runtime property descriptor)
- gui.server_events.event_items.ValidationResult - **DECLARES_PROPERTY** -> gui.server_events.event_items.ValidationResult.reason (Runtime property descriptor)
- gui.server_events.event_items.ValidationResult - **DECLARES_METHOD** -> gui.server_events.event_items.ValidationResult._replace (Runtime class dictionary)
- gui.server_events.event_items.ValidationResult - **DECLARES_METHOD** -> gui.server_events.event_items.ValidationResult._asdict (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.server_events.event_items.BattleMattersQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuest.getConditionLbl (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuest.getOrder (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.GroupQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.GroupQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.GroupQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.GroupQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.GroupQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.AccountRequirements.getTokens (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.AccountRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.AccountRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.AccountRequirements.hasIGRCondition (Runtime class dictionary)
- gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.AccountRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.DailyTokenQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.DailyTokenQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.DailyTokenQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.DailyTokenQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.DailyTokenQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.isInRow (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.isGroupProgressCompleted (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.getGroupByValue (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.isDaily (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.getProgress (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.getBonusLimit (Runtime class dictionary)
- gui.server_events.event_items.BonusConditions - **DECLARES_METHOD** -> gui.server_events.event_items.BonusConditions.isWeekly (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.formattedList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.updateContext (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getDescription (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus._format (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getName (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.setValue (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.format (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getContext (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.formatValue (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getValue (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getIcon (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.isEqual (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.server_events.event_items.SimpleBonus - **DECLARES_METHOD** -> gui.server_events.event_items.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **INHERITS** -> gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.getConditionsProgressByID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.getTankmanLastIDs (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getReqularProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.clear (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.request (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.getSelectedPersonalMissionsIDs (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester._PersonalMissionsProgressRequester__getQuestsData (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.isCampaignActive (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.getPersonalMissionsFreeSlots (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.PersonalMissionProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.getPersonalMissionProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMissionsProgressRequester - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMissionsProgressRequester.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.isFullCompleted (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.getName (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.getOperations (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.addOperation (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.isStarted (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.updateProgress (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.getUserDescription (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.getID (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.getCampaignFinishedQuest (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.isUnlocked (Runtime class dictionary)
- gui.server_events.event_items.PMCampaign - **DECLARES_METHOD** -> gui.server_events.event_items.PMCampaign.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS_30 - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PERSONAL_MISSIONS_30 - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS_30.chainNameByRole (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.event_items.TokenQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.TokenQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.TokenQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.TokenQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.TokenQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuestInfo.getSpecialConditionIds (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuestInfo._getCondition (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuestInfo._isCondition (Runtime class dictionary)
- gui.server_events.event_items.WeeklyQuestInfo - **DECLARES_METHOD** -> gui.server_events.event_items.WeeklyQuestInfo.getMainConditionId (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.event_items._PMS - **INHERITS** -> potapov_quests.PQ_STATE (Runtime class __bases__)
- gui.server_events.event_items.RankedQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.getSeasonID (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest._RankedQuest__parseRankSeasonData (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest._RankedQuest__dictMaker (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.isQualificationQuest (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.isForRank (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.isProcessedAtCycleEnd (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.getQualificationBattlesCount (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.getRank (Runtime class dictionary)
- gui.server_events.event_items.RankedQuest - **DECLARES_METHOD** -> gui.server_events.event_items.RankedQuest.getCycleID (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> gui.server_events.events_helpers (Runtime module namespace reference)
- gui.server_events.event_items.MotiveQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.MotiveQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.QUESTS - **DECLARES_METHOD** -> gui.server_events.event_items.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.event_items.QUESTS - **DECLARES_METHOD** -> gui.server_events.event_items.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.event_items.QUESTS - **DECLARES_METHOD** -> gui.server_events.event_items.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.event_items.QUESTS - **DECLARES_METHOD** -> gui.server_events.event_items.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.event_items.QUESTS - **DECLARES_METHOD** -> gui.server_events.event_items.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- gui.server_events.event_items.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.VehicleRequirements.isAnyVehicleAcceptable (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.VehicleRequirements.clearItemsCache (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.VehicleRequirements.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.VehicleRequirements._handleCondition (Runtime class dictionary)
- gui.server_events.event_items.VehicleRequirements - **DECLARES_METHOD** -> gui.server_events.event_items.VehicleRequirements.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getRequirementsStr (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getGroupID (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getTips (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getParents (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getAwardMsg (Runtime class dictionary)
- gui.server_events.event_items.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MotiveQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.event_items.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.event_items.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.event_items.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.event_items.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IItemsCache.items (Runtime property descriptor)
- gui.server_events.event_items.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.event_items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.event_items.IItemsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IItemsCache.update (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IItemsCache.init (Runtime class dictionary)
- gui.server_events.event_items.IItemsCache - **DECLARES_METHOD** -> gui.server_events.event_items.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.event_items.PremiumQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.PremiumQuest - **DECLARES_METHOD** -> gui.server_events.event_items.PremiumQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> gui.server_events.finders (Runtime module namespace reference)
- gui.server_events.event_items - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.server_events.event_items.PremiumQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- gui.server_events.event_items.PremiumQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.PremiumQuestBuilder.buildQuest (Runtime class dictionary)
- gui.server_events.event_items.PremiumQuestBuilder - **DECLARES_METHOD** -> gui.server_events.event_items.PremiumQuestBuilder.isSuitableQuest (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest - **INHERITS** -> gui.server_events.event_items.TokenQuest (Runtime class __bases__)
- gui.server_events.event_items.BattleMattersTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuest.getOrder (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuest.getConditionLbl (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuest._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuest.getDescription (Runtime class dictionary)
- gui.server_events.event_items.BattleMattersTokenQuest - **DECLARES_METHOD** -> gui.server_events.event_items.BattleMattersTokenQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items.MapsTrainingQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.event_items.MapsTrainingQuest - **DECLARES_METHOD** -> gui.server_events.event_items.MapsTrainingQuest.getUserName (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.server_events.event_items.PersonalMission - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.updatePqStateInBattle (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getUserAdvice (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_PROPERTY** -> gui.server_events.event_items.PersonalMission.isOnPause (Runtime property descriptor)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.setDisabledState (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.updateProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getChainID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getCampaignID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isInitial (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getMainQuestID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.hasCompletedUniqueBattleConditions (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isDisabled (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.areTokensPawned (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission._TankmanBonus (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isDone (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.hasCompletedAllMissionConditions (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getVehMinLevel (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getPawnCost (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.needToGetTankWoman (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getDummyHeaderType (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getMajorTag (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getConditionsConfig (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getQuestBranchName (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getShortUserName (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getGeneralQuestID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.setCanBePawned (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isOneBattleQuest (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.clearConditionState (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.hasAdditionalConditions (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isAmongUsedQuestVehicle (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isAvailableToPerform (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission._PersonalMission__checkForStates (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getOperationID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getVehMaxLevel (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getAddQuestID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.needToGetAllReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isFinal (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.setMissionConditionState (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getInternalID (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getConditionsProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getUserDescription (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getPMType (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isMainCompleted (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.canBePawned (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isUnlocked (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.needToGetAddReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getQuestBranch (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.canBeSelected (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission._PersonalMission__checkForFlags (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getQuestClassifier (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.hasProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.setRequiredVehiclesPresence (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isAvailable (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getUserName (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isFullCompleted (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.isInProgress (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getUserType (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.needToGetMainReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.hasRequiredVehicles (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.needToGetReward (Runtime class dictionary)
- gui.server_events.event_items.PersonalMission - **DECLARES_METHOD** -> gui.server_events.event_items.PersonalMission.getTankmanBonus (Runtime class dictionary)
- gui.server_events.event_items.PM_FLAG - **INHERITS** -> potapov_quests.PQ_FLAG (Runtime class __bases__)
- gui.server_events.event_items.TOKEN_SHOP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.ServerEventAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getIconID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getPriority (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isIGR (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getParentsName (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isStarted (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getStartTime (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract._checkConditions (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getParents (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isCompleted (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getDescription (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getType (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.setGroupID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getBonuses (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getUserName (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getData (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getUserType (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isHidden (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getGroupID (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- gui.server_events.event_items.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.event_items.ServerEventAbstract.isAvailable (Runtime class dictionary)
- gui.server_events.event_items - **IMPORTS** -> time (Runtime module namespace reference)