# gui.impl.lobby.user_missions.hangar_widget.utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.utils
- **Objects:** 102
- **Updated:** 2026-12-02 11:13:50

## Objects

### gui.impl.lobby.user_missions.hangar_widget.utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CONDITION_GROUP_AND", 
    "DailyMissionItemPacker", 
    "DailyMissionModel", 
    "EventInfoModel", 
    "IEventsCache", 
    "MISSIONS_STATES", 
    "MissionItemPacker", 
    "R", 
    "WeeklyMissionItemPacker", 
    "WidgetQuestModel", 
    "absolute_import", 
    "addSpecialConditions", 
    "backport", 
    "dependency", 
    "findFirstConditionModel", 
    "getCountdown", 
    "getEventUIDataPacker", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.CONDITION_GROUP_AND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

and

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker._getFirstConditionModelFromQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker.packSpecificMissionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsRerollEnabled", 
    "setIsRerollEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.getIsRerollEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.setIsRerollEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache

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

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Statistics and Analytics, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.MISSIONS_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packMissionItem", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker._getFirstConditionModelFromQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packMissionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packSpecificMissionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker.packSpecificMissionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.utils.addSpecialConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model, commonCondition, specialConditionIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.getCountdown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.utils.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Missions and Objectives

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.utils.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.utils - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.utils - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.setIsRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.getIsRerollEnabled (Runtime class dictionary)