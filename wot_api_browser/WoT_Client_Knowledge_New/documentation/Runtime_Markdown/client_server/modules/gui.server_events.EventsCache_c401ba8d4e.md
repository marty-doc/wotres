# gui.server_events.EventsCache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.EventsCache
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:01

## Objects

### gui.server_events.EventsCache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/EventsCache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "ACTION_MODIFIER_TYPE", 
    "ACTION_SECTION_TYPE", 
    "AsyncReturn", 
    "BigWorld", 
    "DefaultQuestMaker", 
    "EVENT_CLIENT_DATA", 
    "EVENT_TYPE", 
    "EventManager", 
    "EventsCache", 
    "GUI_ITEM_TYPE", 
    "IBattleMattersController", 
    "IBattleRoyaleController", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "ILobbyContext", 
    "IRankedBattlesController", 
    "IRaresCache", 
    "LOG_DEBUG", 
    "MotiveQuest", 
    "PERSONAL_MISSIONS_XML_PATH", 
    "PM_BRANCH", 
    "PersonalMissionsCache", 
    "Prefetcher", 
    "Quest", 
    "QuestsProgressRequester", 
    "SafeEvent", 
    "ServerEventAbstract", 
    "_DailyQuestsData", 
    "_ProgressiveReward", 
    "_WeeklyQuestsData", 
    "_motiveQuestMaker", 
    "aei", 
    "await_callback", 
    "clearModifiersCache", 
    "collectQuestBuilders", 
    "collectSpecialQuestsCheckers", 
    "createAction", 
    "createQuest", 
    "customization_quests", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_playerEvents", 
    "getEventsData", 
    "getLinkedActionID", 
    "getRerollTimeout", 
    "getTypeOfCompactDescr", 
    "getWeeklyRerollTimeout", 
    "isBattleMattersQuestID", 
    "isBattleRoyale", 
    "isDailyEpic", 
    "isMapsTraining", 
    "isMarathon", 
    "isPremium", 
    "isRankedDaily", 
    "isRankedPlatform", 
    "isSuitableForPM", 
    "math", 
    "motivation_quests", 
    "namedtuple", 
    "nations", 
    "quests_caches", 
    "readQuestsFromFile", 
    "static_quests", 
    "sys", 
    "time_utils", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ACHIEVEMENT_BLOCK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache.ACTION_SECTION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ALL_BOOSTERS", 
    "BOOSTER", 
    "CUSTOMIZATION", 
    "ECONOMICS", 
    "ITEM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.EventsCache.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.EVENT_CLIENT_DATA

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.EVENT_CLIENT_DATA.REVISION

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.EVENT_CLIENT_DATA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.EVENT_TYPE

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

### gui.server_events.EventsCache.IBattleMattersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getCompensationBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getCountBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getCurrentQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardCurrencyToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Progression and Economy, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getIntermediateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getNotCompletedBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getQuestByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getQuestProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getQuestsWithDelayedReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getRegularBattleMattersQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.hasAccessToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewardsInQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.hasLinkedIntermediateQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isFinalQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.progressWatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleMattersController.showAwardView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleMattersController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.fightClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getBRCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.getProgressionPointsTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getSTPCoinBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.getVehicleShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.hasDailyBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.isBattleRoyaleMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.isGeneralHangarEntryPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.isInBattleRoyaleSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.isStPatrick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.isTournamentBannerEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.openInfoPageWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.server_events.EventsCache.IBattleRoyaleController.setCurrentSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IBattleRoyaleController.showIntroWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ctx=, parent=, guiLoader=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IBattleRoyaleController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IEventsCache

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

### gui.server_events.EventsCache.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.server_events.EventsCache.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRankedBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.server_events.EventsCache.IRaresCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.getAchievementImageUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache.IRaresCache.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.getHeroInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.getImageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, imgType, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.isLocallyLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achieveID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.IRaresCache.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listOfIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.IRaresCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.EventsCache.PersonalMissionsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "_PersonalMissionsCache__cacheQuestRequirement", 
    "_PersonalMissionsCache__clearCaches", 
    "_PersonalMissionsCache__lobbyContext", 
    "_PersonalMissionsCache__makeCampaign", 
    "_PersonalMissionsCache__makeOperation", 
    "_PersonalMissionsCache__makeQuest", 
    "_PersonalMissionsCache__onSettingsCacheSynced", 
    "_PersonalMissionsCache__settingsCache", 
    "_PersonalMissionsCache__settingsCore", 
    "_PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount", 
    "_PersonalMissionsCache__updateVehLevelRestrictions", 
    "_PersonalMissionsCache__updateVehRequirementsCache", 
    "fini", 
    "getActiveCampaigns", 
    "getActiveOperations", 
    "getActualQuests", 
    "getAllCampaigns", 
    "getAllOperations", 
    "getAllQuests", 
    "getAllSelectedQuests", 
    "getAllTokens", 
    "getCampaignsForBranch", 
    "getDisabledPMOperations", 
    "getFreeTokensCount", 
    "getIncompleteOperation", 
    "getLastActiveOperationID", 
    "getOperationPmPointsData", 
    "getOperationsForBranch", 
    "getPawnedTokensCount", 
    "getQuestsForBranch", 
    "getQuestsProgress", 
    "getSelectedQuestsForBranch", 
    "getStartedOperations", 
    "getTokensForBranch", 
    "getVehicleLevelRestrictions", 
    "hasQuestsForReward", 
    "hasQuestsForSelect", 
    "hasVehicleForQuests", 
    "init", 
    "isBranchWithAwardListActive", 
    "isBranchWithoutAwardListActive", 
    "isCampaignActive", 
    "isEnabled", 
    "isQuestsProgressSynced", 
    "isWithoutAwardListBranchActivated", 
    "itemsCache", 
    "mayPawnQuest", 
    "questsProgressRequest", 
    "stop", 
    "update", 
    "updateDisabledStateForQuests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, q, invVehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__clearCaches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, campaignID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, questData, pmID, campaignID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.getActiveCampaigns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getActiveOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getActualQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getAllCampaigns

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getAllOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getAllSelectedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.getCampaignsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getDisabledPMOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getFreeTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.getIncompleteOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getLastActiveOperationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getOperationPmPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getOperationsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getPawnedTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.getQuestsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getQuestsProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getSelectedQuestsForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getStartedOperations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.getTokensForBranch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.getVehicleLevelRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.hasVehicleForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithAwardListActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithoutAwardListActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.isCampaignActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.isEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.isQuestsProgressSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.isWithoutAwardListBranchActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.mayPawnQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.questsProgressRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.PersonalMissionsCache.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.PersonalMissionsCache.updateDisabledStateForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.PersonalMissionsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.EventsCache.Quest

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

### gui.server_events.EventsCache.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "_ServerEventAbstract__isForCurrentPeriphery", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_connectionMgr", 
    "_data", 
    "_getTokenSaleState", 
    "_groupID", 
    "_id", 
    "getActiveTimeIntervals", 
    "getBonuses", 
    "getData", 
    "getDescription", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFinishTimeRaw", 
    "getFinishTimeRawInUTC", 
    "getGroupID", 
    "getID", 
    "getIconID", 
    "getNearestActivityTimeLeft", 
    "getNotificationText", 
    "getParents", 
    "getParentsName", 
    "getPriority", 
    "getStartTime", 
    "getStartTimeLeft", 
    "getStartTimeRaw", 
    "getTimeFromStartTillNow", 
    "getType", 
    "getUserName", 
    "getUserType", 
    "getWeekDays", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompleted", 
    "isGuiDisabled", 
    "isHidden", 
    "isIGR", 
    "isOutOfDate", 
    "isRawAvailable", 
    "isShowedPostBattle", 
    "isStarted", 
    "isTokensOnSale", 
    "isTokensOnSaleDynamic", 
    "isValidVehicleCondition", 
    "setGroupID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.EventsCache.ServerEventAbstract._getTokenSaleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getActiveTimeIntervals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRawInUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.EventsCache.ServerEventAbstract.getGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getNearestActivityTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getNotificationText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.server_events.EventsCache.ServerEventAbstract.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getStartTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getStartTimeRaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.server_events.EventsCache.ServerEventAbstract.getTimeFromStartTillNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.getWeekDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isGuiDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isIGR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isOutOfDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isRawAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isShowedPostBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSaleDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.ServerEventAbstract.isValidVehicleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.EventsCache.ServerEventAbstract.setGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache.ServerEventAbstract"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache._ProgressiveReward

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ProgressiveReward(currentStep, probability, maxSteps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentStep", 
    "maxSteps", 
    "probability"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._ProgressiveReward._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._ProgressiveReward._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ProgressiveReward object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._ProgressiveReward._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ProgressiveReward object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._ProgressiveReward.currentStep

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._ProgressiveReward.maxSteps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._ProgressiveReward.probability

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.EventsCache._ProgressiveReward"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.EventsCache._motiveQuestMaker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID, qData, progress)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.collectQuestBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.collectSpecialQuestsCheckers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.createAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventType, aID, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.getLinkedActionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID, actions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.getTypeOfCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.isDailyEpic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.isRankedPlatform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.EventsCache.readQuestsFromFile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.EventsCache.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.EventsCache - **IMPORTS** -> customization_quests (Runtime module namespace reference)
- gui.server_events.EventsCache._ProgressiveReward - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.EventsCache._ProgressiveReward - **DECLARES_PROPERTY** -> gui.server_events.EventsCache._ProgressiveReward.probability (Runtime property descriptor)
- gui.server_events.EventsCache._ProgressiveReward - **DECLARES_METHOD** -> gui.server_events.EventsCache._ProgressiveReward._make (Runtime class dictionary)
- gui.server_events.EventsCache._ProgressiveReward - **DECLARES_PROPERTY** -> gui.server_events.EventsCache._ProgressiveReward.currentStep (Runtime property descriptor)
- gui.server_events.EventsCache._ProgressiveReward - **DECLARES_METHOD** -> gui.server_events.EventsCache._ProgressiveReward._replace (Runtime class dictionary)
- gui.server_events.EventsCache._ProgressiveReward - **DECLARES_METHOD** -> gui.server_events.EventsCache._ProgressiveReward._asdict (Runtime class dictionary)
- gui.server_events.EventsCache._ProgressiveReward - **DECLARES_PROPERTY** -> gui.server_events.EventsCache._ProgressiveReward.maxSteps (Runtime property descriptor)
- gui.server_events.EventsCache - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.server_events.EventsCache.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.start (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.init (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.update (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.IEventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isOutOfDate (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getIconID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getPriority (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isIGR (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getParentsName (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract._getTokenSaleState (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getNotificationText (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isStarted (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getTimeFromStartTillNow (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getStartTimeRaw (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isRawAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getStartTime (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRawInUTC (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract._ServerEventAbstract__isForCurrentPeriphery (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isValidVehicleCondition (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isShowedPostBattle (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract._checkConditions (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getStartTimeLeft (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getParents (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isCompleted (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getWeekDays (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getActiveTimeIntervals (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getDescription (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getType (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isGuiDisabled (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.setGroupID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeLeft (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSale (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getUserName (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getData (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getFinishTimeRaw (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getUserType (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isTokensOnSaleDynamic (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isHidden (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getFinishTime (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getGroupID (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.getNearestActivityTimeLeft (Runtime class dictionary)
- gui.server_events.EventsCache.ServerEventAbstract - **DECLARES_METHOD** -> gui.server_events.EventsCache.ServerEventAbstract.isAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.EventsCache.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.server_events.EventsCache.IRankedBattlesController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getActiveOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithAwardListActive (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getQuestsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehRequirementsCache (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__clearCaches (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getFreeTokensCount (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getPawnedTokensCount (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getOperationsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.isBranchWithoutAwardListActive (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getQuestsProgress (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.isCampaignActive (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getSelectedQuestsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.questsProgressRequest (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getAllOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForReward (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.init (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getOperationPmPointsData (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getVehicleLevelRestrictions (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.updateDisabledStateForQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.isQuestsProgressSynced (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__onSettingsCacheSynced (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.hasQuestsForSelect (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.mayPawnQuest (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeCampaign (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getAllTokens (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getActiveCampaigns (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.hasVehicleForQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.stop (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getAllSelectedQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.update (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeQuest (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getIncompleteOperation (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getStartedOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.fini (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getAllCampaigns (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__cacheQuestRequirement (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getCampaignsForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.isWithoutAwardListBranchActivated (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__makeOperation (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getDisabledPMOperations (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getTokensForBranch (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__updateVehLevelRestrictions (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getActualQuests (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache.getLastActiveOperationID (Runtime class dictionary)
- gui.server_events.EventsCache.PersonalMissionsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.PersonalMissionsCache._PersonalMissionsCache__tryToPreserveInitialFreeAwardSheetsCount (Runtime class dictionary)
- gui.server_events.EventsCache.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.fini (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.init (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isActive (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleMattersController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.server_events.EventsCache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.EventsCache.IRaresCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.getDescription (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.request (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.getImageData (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.getTitle (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.getConditions (Runtime class dictionary)
- gui.server_events.EventsCache.IRaresCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.isCompleted (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.isCompletedByGroup (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.setParentsName (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getParentsName (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getProgressExpiryTime (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getChildren (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.setParents (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.postBattleInfo (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.Quest.linkedActions (Runtime property descriptor)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest._bonusDecorator (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.shouldBeShown (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getSuitableVehicles (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.isCompensationPossible (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest._checkVehicleConditions (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest._checkConditions (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getParents (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getGroupType (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getProgressData (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.showMissionAction (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.hasBonusType (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getBonusCount (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getUserType (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getConditionsDescription (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.setChildren (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.isAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.Quest - **DECLARES_METHOD** -> gui.server_events.EventsCache.Quest.getRawBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.ACTION_SECTION_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.EventsCache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.EventsCache.EVENT_CLIENT_DATA - **DECLARES_METHOD** -> gui.server_events.EventsCache.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.server_events.EventsCache.IBattleRoyaleController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.server_events.EventsCache - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.server_events.EventsCache - **IMPORTS** -> motivation_quests (Runtime module namespace reference)
- gui.server_events.EventsCache.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.server_events.EventsCache.defaultdict - **DECLARES_METHOD** -> gui.server_events.EventsCache.defaultdict.copy (Runtime class dictionary)
- gui.server_events.EventsCache - **IMPORTS** -> static_quests (Runtime module namespace reference)
- gui.server_events.EventsCache.QuestsProgressRequester - **INHERITS** -> gui.shared.utils.requesters.QuestsProgressRequester._QuestsProgressRequester (Runtime class __bases__)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.getQuestCompletionChanged (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.markQuestProgressAsViewed (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.hasQuestProgressed (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester._QuestsProgressRequester__getQuestsRewards (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.clear (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.getQuestProgress (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.addFilterFunc (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.getLastViewedProgress (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester.getQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.QuestsProgressRequester - **DECLARES_METHOD** -> gui.server_events.EventsCache.QuestsProgressRequester._preprocessValidData (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getDescription (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getRequirementsStr (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getGroupID (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getTips (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getParents (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getAwardMsg (Runtime class dictionary)
- gui.server_events.EventsCache.MotiveQuest - **DECLARES_METHOD** -> gui.server_events.EventsCache.MotiveQuest.getUserName (Runtime class dictionary)
- gui.server_events.EventsCache - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.server_events.EventsCache - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.server_events.EventsCache._DailyQuestsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache._DailyQuestsData - **DECLARES_METHOD** -> gui.server_events.EventsCache._DailyQuestsData.getNextAvailableRerollTimestamp (Runtime class dictionary)
- gui.server_events.EventsCache._DailyQuestsData - **DECLARES_METHOD** -> gui.server_events.EventsCache._DailyQuestsData.isRerollInCooldown (Runtime class dictionary)
- gui.server_events.EventsCache._DailyQuestsData - **DECLARES_METHOD** -> gui.server_events.EventsCache._DailyQuestsData.getLastRerollTimestamp (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.update (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.clear (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.server_events.EventsCache.ILobbyContext - **DECLARES_METHOD** -> gui.server_events.EventsCache.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.server_events.EventsCache.ACTION_MODIFIER_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.EventsCache.EventsCache - **INHERITS** -> skeletons.gui.server_events.IEventsCache (Runtime class __bases__)
- gui.server_events.EventsCache.EventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._getQuestsGroups (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getGroups (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._makeQuest (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.fini (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalMissionsHiddenQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._getCachedQuest (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__invalidateCompensations (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventsCache.isStarted (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._makeQuestsRelations (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.start (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.init (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__invalidateData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._makeAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getWeeklyQuestsIterator (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._getQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__clearQuestsItemsCache (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.stop (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getEventsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__loadInvalidateCallback (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getActionsEntitiesData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getActionsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._getActionsGroups (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getUnitData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsIterator (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getPersonalQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getAnnouncedActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__clearCache (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__clearInvalidateCallback (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.clear (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__convertQuests2actions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getUnitXpFactors (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getUnitRestrictions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.requestQuestProgress (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__onDailyQuestsInfoChange (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__syncActionsWithQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__onServerSettingsChange (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__onInvalidateNearestQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventsCache.weeklyQuests (Runtime property descriptor)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__onLockedQuestsChanged (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._getDailyQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getEvents (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._getActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getActions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.update (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getDailyQuestsData (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__onWeeklyQuestsInfoChange (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache._EventsCache__getCommonQuestsIterator (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.EventsCache.EventsCache - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.EventsCache._WeeklyQuestsData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache._WeeklyQuestsData - **DECLARES_METHOD** -> gui.server_events.EventsCache._WeeklyQuestsData.getNextAvailableRerollTimestamp (Runtime class dictionary)
- gui.server_events.EventsCache._WeeklyQuestsData - **DECLARES_PROPERTY** -> gui.server_events.EventsCache._WeeklyQuestsData.rerolls (Runtime property descriptor)
- gui.server_events.EventsCache.aei - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.EventsCache.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.EventsCache.DefaultQuestMaker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.Prefetcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.getMissionDecoration (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.getTokenImage (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.clear (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.demand (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.fini (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.init (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.getTokenInfo (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.ask (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.isTokenOnSale (Runtime class dictionary)
- gui.server_events.EventsCache.Prefetcher - **DECLARES_METHOD** -> gui.server_events.EventsCache.Prefetcher.getTokenDetailedInfo (Runtime class dictionary)
- gui.server_events.EventsCache - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.server_events.EventsCache - **IMPORTS** -> gui.server_events.caches (Runtime module namespace reference)
- gui.server_events.EventsCache.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.EventsCache.EventManager - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.EventManager.hasAnyListener (Runtime property descriptor)
- gui.server_events.EventsCache.EventManager - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventManager.clear (Runtime class dictionary)
- gui.server_events.EventsCache.EventManager - **DECLARES_METHOD** -> gui.server_events.EventsCache.EventManager.register (Runtime class dictionary)
- gui.server_events.EventsCache - **IMPORTS** -> math (Runtime module namespace reference)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.server_events.EventsCache.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.server_events.EventsCache.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.server_events.EventsCache.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)