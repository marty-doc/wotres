# gui.server_events.daily_quests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.daily_quests
- **Objects:** 149
- **Updated:** 2026-12-02 11:16:13

## Objects

### gui.server_events.daily_quests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/daily_quests.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountCommands", 
    "AwaitConfirmator", 
    "BigWorld", 
    "DQNotCompletedValidator", 
    "DQRerollConfirmator", 
    "DQRerollCooldown", 
    "DQRerollEnabledValidator", 
    "DailyQuestReroll", 
    "FmtArgs", 
    "IEventsCache", 
    "Processor", 
    "R", 
    "REQ_CRITERIA", 
    "ResSimpleDialogBuilder", 
    "SyncValidator", 
    "WarningDialogBuilder", 
    "_logger", 
    "backport", 
    "dependency", 
    "dialogs", 
    "getRerollTimeout", 
    "isRerollEnabled", 
    "logging", 
    "makeError", 
    "makeI18nError", 
    "makeI18nSuccess", 
    "makeSuccess", 
    "time_utils", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.AwaitConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_confirm", 
    "confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.AwaitConfirmator._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.AwaitConfirmator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.AwaitConfirmator.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.AwaitConfirmator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQNotCompletedValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQNotCompletedValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQNotCompletedValidator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_confirm", 
    "_destroy", 
    "_onSyncCompleted", 
    "_subscribe", 
    "_unsubscribe", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.AwaitConfirmator"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollConfirmator._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollConfirmator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollConfirmator._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollConfirmator"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.DQRerollConfirmator._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollConfirmator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollConfirmator._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollConfirmator"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollConfirmator._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollConfirmator"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollCooldown

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_validate", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollCooldown._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollCooldown"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollEnabledValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DQRerollEnabledValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DQRerollEnabledValidator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DailyQuestReroll__resID2ErrStr", 
    "_DailyQuestReroll__response", 
    "_errorHandler", 
    "_onEventsSyncCompleted", 
    "_onRerolCmdResponseReceived", 
    "_request", 
    "_startListeningForResponse", 
    "_stopListeningForResponse", 
    "_successHandler", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._DailyQuestReroll__resID2ErrStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._DailyQuestReroll__response

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._onEventsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._onRerolCmdResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._startListeningForResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._stopListeningForResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.DailyQuestReroll._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.DailyQuestReroll"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.FmtArgs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.gen.view_models.common.format_string_arg_model.FormatStringArgModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.daily_quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.Processor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.R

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

### gui.server_events.daily_quests.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, User Interface

### gui.server_events.daily_quests.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.daily_quests.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.ResSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.server_events.daily_quests.ResSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.ResSimpleDialogBuilder"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.server_events.daily_quests.SyncValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.SyncValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.SyncValidator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.SyncValidator.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.daily_quests.SyncValidator"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.WarningDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.server_events.daily_quests._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.daily_quests.getRerollTimeout

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.isRerollEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.makeError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.makeI18nError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.makeI18nSuccess

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.daily_quests.makeSuccess

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.server_events.daily_quests.DailyQuestReroll - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._successHandler (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._request (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._startListeningForResponse (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._stopListeningForResponse (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._DailyQuestReroll__resID2ErrStr (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._DailyQuestReroll__response (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._errorHandler (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._onRerolCmdResponseReceived (Runtime class dictionary)
- gui.server_events.daily_quests.DailyQuestReroll - **DECLARES_METHOD** -> gui.server_events.daily_quests.DailyQuestReroll._onEventsSyncCompleted (Runtime class dictionary)
- gui.server_events.daily_quests.ResSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.server_events.daily_quests.ResSimpleDialogBuilder - **DECLARES_METHOD** -> gui.server_events.daily_quests.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.server_events.daily_quests.FmtArgs - **INHERITS** -> gui.impl.gen.view_models.common.format_string_arg_model.FormatStringArgModel (Runtime class __bases__)
- gui.server_events.daily_quests - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.server_events.daily_quests - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.server_events.daily_quests.DQNotCompletedValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.server_events.daily_quests.DQNotCompletedValidator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQNotCompletedValidator._validate (Runtime class dictionary)
- gui.server_events.daily_quests - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.daily_quests.SyncValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.server_events.daily_quests.SyncValidator - **DECLARES_METHOD** -> gui.server_events.daily_quests.SyncValidator._validate (Runtime class dictionary)
- gui.server_events.daily_quests.SyncValidator - **DECLARES_METHOD** -> gui.server_events.daily_quests.SyncValidator.validate (Runtime class dictionary)
- gui.server_events.daily_quests - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.server_events.daily_quests.DQRerollEnabledValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.server_events.daily_quests.DQRerollEnabledValidator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollEnabledValidator._validate (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor.getPluginsByType (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._Processor__validate (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._request (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor.addPlugin (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._successHandler (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._errorHandler (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor.request (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor.addPlugins (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._Processor__confirm (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._getResCodeHandler (Runtime class dictionary)
- gui.server_events.daily_quests.Processor - **DECLARES_METHOD** -> gui.server_events.daily_quests.Processor._response (Runtime class dictionary)
- gui.server_events.daily_quests - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.server_events.daily_quests.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.daily_quests.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.daily_quests.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.daily_quests.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.daily_quests.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.start (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.daily_quests.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.init (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.update (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.daily_quests.IEventsCache - **DECLARES_METHOD** -> gui.server_events.daily_quests.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.daily_quests - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.server_events.daily_quests - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.daily_quests.DQRerollCooldown - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.server_events.daily_quests.DQRerollCooldown - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollCooldown._validate (Runtime class dictionary)
- gui.server_events.daily_quests.DQRerollConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.AwaitConfirmator (Runtime class __bases__)
- gui.server_events.daily_quests.DQRerollConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollConfirmator._onSyncCompleted (Runtime class dictionary)
- gui.server_events.daily_quests.DQRerollConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollConfirmator._unsubscribe (Runtime class dictionary)
- gui.server_events.daily_quests.DQRerollConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollConfirmator._subscribe (Runtime class dictionary)
- gui.server_events.daily_quests.DQRerollConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollConfirmator._confirm (Runtime class dictionary)
- gui.server_events.daily_quests.DQRerollConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.DQRerollConfirmator._destroy (Runtime class dictionary)
- gui.server_events.daily_quests.WarningDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- gui.server_events.daily_quests - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.server_events.daily_quests.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.server_events.daily_quests.REQ_CRITERIA - **DECLARES_METHOD** -> gui.server_events.daily_quests.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.server_events.daily_quests.AwaitConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)
- gui.server_events.daily_quests.AwaitConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.AwaitConfirmator._confirm (Runtime class dictionary)
- gui.server_events.daily_quests.AwaitConfirmator - **DECLARES_METHOD** -> gui.server_events.daily_quests.AwaitConfirmator.confirm (Runtime class dictionary)
- gui.server_events.daily_quests - **IMPORTS** -> BigWorld (Runtime module namespace reference)