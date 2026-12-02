# gui.game_control.ranked_battles_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.ranked_battles_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:26

## Objects

### gui.game_control.ranked_battles_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/ranked_battles_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AWARDS_SIZES", 
    "AccountSettings", 
    "AwardBlock", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BattleRankInfo", 
    "BigWorld", 
    "Currency", 
    "DEFAULT_RANK", 
    "Division", 
    "ENTITLEMENT_EVENT_TOKEN", 
    "EVENT_BUS_SCOPE", 
    "EVENT_TYPE", 
    "Event", 
    "EventInfoModel", 
    "FINAL_LEADER_QUEST", 
    "FINAL_QUEST_PATTERN", 
    "FUNCTIONAL_FLAG", 
    "IBattleResultsService", 
    "IConnectionManager", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "IWebController", 
    "MAX_GROUPS_IN_DIVISION", 
    "NOT_IN_LEAGUES_QUEST", 
    "Notifiable", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_RESTRICTION", 
    "PrbAction", 
    "PrimeTimeStatus", 
    "RANKEDBATTLES_ALIASES", 
    "RANKEDBATTLES_CONSTS", 
    "RANKED_LAST_CYCLE_ID", 
    "RANKED_WEB_INFO", 
    "RANKED_WEB_INFO_UPDATE", 
    "REQ_CRITERIA", 
    "Rank", 
    "RankChangeStates", 
    "RankData", 
    "RankProgress", 
    "RankState", 
    "RankStep", 
    "RankedAlertData", 
    "RankedBattlesController", 
    "RankedBattlesStatsComposer", 
    "RankedSeason", 
    "RankedSelectableRewardManager", 
    "RankedSoundManager", 
    "RankedWebSeasonProvider", 
    "RankedYearPositionProvider", 
    "SELECTOR_BATTLE_TYPES", 
    "SFViewLoadParams", 
    "STANDARD_POINTS_COUNT", 
    "SeasonProvider", 
    "ShieldStatus", 
    "ShowRankedPageCallback", 
    "SimpleNotifier", 
    "Sounds", 
    "SwitchState", 
    "TimerNotifier", 
    "UNDEFINED_LEAGUE_ID", 
    "UNDEFINED_WEB_INFO", 
    "ValidationResult", 
    "Vehicle", 
    "YEAR_AWARDS_ORDER", 
    "YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX", 
    "YEAR_POINTS_TOKEN", 
    "YEAR_STRIPE_CLIENT_TOKEN", 
    "YEAR_STRIPE_SERVER_TOKEN", 
    "ZERO_RANK_COUNT", 
    "ZERO_RANK_ID", 
    "_logger", 
    "_showRankedBattlePage", 
    "_showRankedBattlePageSeasonOff", 
    "_showSeparateWebView", 
    "absolute_import", 
    "adisp_process", 
    "createRankedBattlesWebHandlers", 
    "defaultdict", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "findFirst", 
    "first", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "g_prbLoader", 
    "getRankedAwardsFormatter", 
    "isRankedDaily", 
    "iteritems", 
    "itervalues", 
    "listvalues", 
    "logging", 
    "lrange", 
    "operator", 
    "range", 
    "ranked_helpers", 
    "season_common", 
    "setBattleTypeAsUnknown", 
    "sys", 
    "time_utils", 
    "toRomanRangeString", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.EVENT_TYPE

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel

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

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.game_control.ranked_battles_controller.IGlobalListener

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, BigWorld Engine

### gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener"
}

**Additional Topics:** Entities and Components, Battle Logic, Battle Modes and Scenarios, BigWorld Engine

### gui.game_control.ranked_battles_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.IGlobalListener"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getID", 
    "getState", 
    "isAcquired", 
    "isBonus", 
    "isCurrent", 
    "isLost", 
    "isNewForPlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.isAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.isBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.isCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.isLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankStep.isNewForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankStep"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankedSelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FEATURE", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.RankedSelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.RankedSelectableRewardManager"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.STANDARD_POINTS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.UNDEFINED_WEB_INFO

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "league", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "position", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "isSprinter", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isTop", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Battle Modes and Scenarios

### gui.game_control.ranked_battles_controller.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, File System and Packages

### gui.game_control.ranked_battles_controller.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, File System and Packages

### gui.game_control.ranked_battles_controller.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, File System and Packages

### gui.game_control.ranked_battles_controller.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Vehicles, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, File System and Packages

### gui.game_control.ranked_battles_controller.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### gui.game_control.ranked_battles_controller.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

### gui.game_control.ranked_battles_controller.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Animation, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, File System and Packages

### gui.game_control.ranked_battles_controller.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ranked_battles_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.YEAR_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rb2021

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.YEAR_STRIPE_CLIENT_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_final_ready

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.game_control.ranked_battles_controller._showSeparateWebView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url, alias)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.game_control.ranked_battles_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.ranked_battles_controller.setBattleTypeAsUnknown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

## Relationships

- gui.game_control.ranked_battles_controller - **IMPORTS** -> season_common (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel._getStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.isBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.getState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.isNewForPlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.isLost (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.getID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.isAcquired (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankStep - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankStep.isCurrent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.typeDescr (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasTurrets (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.roleLabel (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.radio (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.lastCrew (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._getShortInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isGroupReady (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.roleActions (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.consumables (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.settings (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.gun (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.initCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getAnchors (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.clanLock (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.optDevices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.postProgression (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.tags (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._buildCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.searchableUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isSelected (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.mayRent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.miscAttrs (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.setOutfits (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isEvent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isPurchased (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.chassis (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.bonuses (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._compare (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.buyPrices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.canSell (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isWotPlus (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.turret (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isInBattle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.lock (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isCollectible (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.type (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.engine (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isInUnit (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.iconContour (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.battleBoosters (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.repairCost (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.setupLayouts (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getMechanics (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.discountPercentage (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasConsumables (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isScout (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.restorePrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.longUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isXPToTman (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.setCustomState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasStyle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.typeUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.clearCustomState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.mayPurchase (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isFavorite (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.iconSmall (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasLockMode (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isObserver (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.unlockedBy (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.canTradeIn (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isExternalRent (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isBroken (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.crew (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isRented (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isSecret (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentCompensation (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.name (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.level (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.canTradeOff (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getRentPackage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isPremium (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.groupIDs (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isTelecom (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isUnique (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.health (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.invID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isRentable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasShells (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._getDescriptor (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isFullyElite (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.modules (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.outfits (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.iconUnique (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.minRentDuration (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getShopIcon (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.xp (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.shells (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isDisabled (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.mayRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isCrewFull (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._mayPurchase (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isAlive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.compactDescr (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.battleAbilities (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isElite (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isSpecial (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.fuelTank (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.fullDescription (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentPackages (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.copyCrew (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.crewIndices (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._sortByType (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.hasCrew (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getCustomState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.modelState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.role (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isModeHidden (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.minRentPrice (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.icon (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.userName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getOutfit (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.installPostProgression (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.shortUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Vehicle - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedSelectableRewardManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.update (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IEventsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.BattleRankInfo.division (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.BattleRankInfo.level (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.BattleRankInfo._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.BattleRankInfo.isGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.BattleRankInfo._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.BattleRankInfo - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.BattleRankInfo._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.RankState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AccountSettings - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankChangeStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.postResult (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.dailyBonusBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountStepsInLeagues (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.cachedSeasonEfficiency (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountBattlesInLeagues (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountSteps (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.divisionsStats (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.persistentBonusBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.getDivisionEfficiencyPercent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.amountBattles (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.hasSettings (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.bonusBattlesCount (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.currentSeasonEfficiency (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.dailyBonusBattlesIncome (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IWebController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ValidationResult - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ValidationResult.restriction (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ValidationResult - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ValidationResult._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ValidationResult - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ValidationResult.isValid (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ValidationResult - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ValidationResult.ctx (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ValidationResult - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ValidationResult._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ValidationResult - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ValidationResult._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SwitchState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedAlertData - **INHERITS** -> gui.periodic_battles.models.AlertData (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedAlertData - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedAlertData._getTooltip (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedAlertData - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedAlertData._RES_ROOT (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedAlertData - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedAlertData._RES_REASON_ROOT (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IRankedBattlesController (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._createSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__filterEnabledVehiclesCriteria (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__canShowSelectedPageID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getDynamicShieldStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isBattlesPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__hasMatchMakerGroups (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__saveWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._getAlertBlockData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__resetTimer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__updateSounds (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getModeSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onDisconnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildGroupsForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getCurrentCycleID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showPreSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onShowBattleResults (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRankedSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__switchForcedToRankedPrb (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildDivisions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__timerUpdate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getGroupsForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onLobbyInited (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__buildProgress (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._ALERT_DATA_CLASS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__canShowRankedPage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__partialFlushRanksCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__timerTick (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__storeCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getCurrentOrPreviousSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateRankedSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getRankedDossier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__resizeRanksCache (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clearClientValues (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateRanked (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showYearlyLeaders (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__showBetweenSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__openWebPageByCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getTokensAmount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__hasPrimeTimesLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onUpdateLeagueSync (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__getBonusSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__clearCaches (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedBattlesController._RankedBattlesController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankData - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankData._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankData.rank (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankData - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankData._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankData._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankData - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankData.steps (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ShieldStatus._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ShieldStatus.prevHP (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ShieldStatus.hp (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ShieldStatus._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.ShieldStatus._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ShieldStatus.maxHP (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ShieldStatus.shieldState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShieldStatus - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.ShieldStatus.newShieldState (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.seasonInfo (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.lastUpdateTime (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider._setFakeSeasonInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedWebSeasonProvider.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getAchievedStepsCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isNewForPlayer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isLastInDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getType (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isUnburnable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isInitialForNextDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isCurrent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isInitial (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isFirstInDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getShieldStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isFinal (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getIcon (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isQualification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isRewardClaimed (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isLost (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isAcquired (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getDivisionUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getProgress (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.isVisualUnburnable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Rank - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Rank.getStepsCountToAchieve (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.ranked_battles_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider.yearPosition (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider._setFakePosition (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__invoke (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider.stop (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__hasServerFinalToken (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider.isStarted (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider.start (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedYearPositionProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedYearPositionProvider._RankedYearPositionProvider__getInvokeDelay (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.TimerNotifier - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Sounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankProgress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankProgress - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankProgress.getAcquiredSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankProgress - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankProgress.getBonusSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankProgress - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankProgress.getSteps (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.RankedSeason - **INHERITS** -> season_common.GameSeason (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedSeason - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSeason._buildCycle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSeason - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSeason.getUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.setOverlayStateOn (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.setProgressSound (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.clear (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.setCustomProgressSound (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.onSoundModeChanged (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.setDefaultProgressSound (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.setAmbient (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RankedSoundManager - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.RankedSoundManager.setOverlayStateOff (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.Division - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.isCompleted (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.getRanksIDs (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.getID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.isCurrent (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.getRankUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.getUserName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.getRankUserId (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.isFinal (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.getUserID (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.isQualification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.isUnlocked (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Division - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Division.isPostQualification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Currency - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Currency.currencyExternalName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Currency - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Currency.currencyInternalName (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Currency - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Currency.convertExternal (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.RANKEDBATTLES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AwardBlock - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AwardBlock - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.AwardBlock.rankID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.AwardBlock - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AwardBlock._make (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AwardBlock - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.AwardBlock.qID (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.AwardBlock - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AwardBlock._replace (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AwardBlock - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.AwardBlock._asdict (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.AwardBlock - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.AwardBlock.awards (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.defaultdict - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.defaultdict.copy (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.ranked_battles_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.Notifiable - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.ranked_battles_controller.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.range - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.range.count (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.range - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.range.index (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.range - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.range.stop (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.range - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.range.start (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.range - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.range.step (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.range - **DECLARES_METHOD** -> gui.game_control.ranked_battles_controller.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.ranked_battles_controller.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.game_control.ranked_battles_controller.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.game_control.ranked_battles_controller.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.game_control.ranked_battles_controller.ShowRankedPageCallback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ranked_battles_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ranked_battles.ranked_models.RankData (Instance found in module global namespace)