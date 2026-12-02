# holiday_ops.helpers.ho_surprise_banner_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_surprise_banner_helper
- **Objects:** 178
- **Updated:** 2026-12-02 11:19:45

## Objects

### holiday_ops.helpers.ho_surprise_banner_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_surprise_banner_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CONFIG_NAME", 
    "Event", 
    "EventBannerState", 
    "GeneralConsts", 
    "HOSurpriseBannerHelper", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "ILobbyContext", 
    "Notifiable", 
    "PeriodicNotifier", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getHOGeneralConfig", 
    "time_utils"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.GeneralConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOSurpriseBannerHelper__addEventHandlers", 
    "_HOSurpriseBannerHelper__eventsCache", 
    "_HOSurpriseBannerHelper__getSurpriseTokenQuest", 
    "_HOSurpriseBannerHelper__getTimer", 
    "_HOSurpriseBannerHelper__hoController", 
    "_HOSurpriseBannerHelper__lobbyContext", 
    "_HOSurpriseBannerHelper__onServerSettingsChanged", 
    "_HOSurpriseBannerHelper__onTokensChanged", 
    "_HOSurpriseBannerHelper__removeEventHandlers", 
    "_HOSurpriseBannerHelper__timerUpdate", 
    "_HOSurpriseBannerHelper__update", 
    "clear", 
    "getBannerState", 
    "isEntryPointAvailable", 
    "onLobbyInited", 
    "surpriseToken"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__addEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getSurpriseTokenQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

**Additional Topics:** Timers and Scheduling

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onTokensChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__removeEventHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

**Additional Topics:** Timers and Scheduling

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.getBannerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.surpriseToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache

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

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Store and Purchases

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Timers and Scheduling

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController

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

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext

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

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Events and Handlers, Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Battle Logic, Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

**Additional Topics:** Localization and Text

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Timers and Scheduling

### holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier"
}

**Additional Topics:** Social Features and Communication, Timers and Scheduling

### holiday_ops.helpers.ho_surprise_banner_helper.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_surprise_banner_helper.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.startNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificators (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.clearNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.stopNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- holiday_ops.helpers.ho_surprise_banner_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_surprise_banner_helper - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__update (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getSurpriseTokenQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.surpriseToken (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getTimer (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__timerUpdate (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.getBannerState (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState._initialize (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper - **IMPORTS** -> Event (Runtime module namespace reference)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.GeneralConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)