# fun_random.gui.feature.sub_systems.fun_progressions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.sub_systems.fun_progressions
- **Objects:** 151
- **Updated:** 2026-12-02 10:59:26

## Objects

### fun_random.gui.feature.sub_systems.fun_progressions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_progressions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "FEP_PROGRESSION_EXECUTOR_QUEST_ID", 
    "FunEventType", 
    "FunMetaProgressionConfig", 
    "FunProgression", 
    "FunProgressionConfig", 
    "FunProgressions", 
    "FunTimersShifts", 
    "IEventsCache", 
    "IFunRandomController", 
    "IItemsCache", 
    "Notifiable", 
    "PROGRESSION_COUNTER_TEMPLATE", 
    "PROGRESSION_EXECUTOR_TEMPLATE", 
    "PROGRESSION_TRIGGER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_COUNTER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_EXECUTOR_TEMPLATE", 
    "PROGRESSION_UNLIMITED_TRIGGER_TEMPLATE", 
    "SharedEvent", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FEP_PROGRESSION_EXECUTOR_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_executor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunEventType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunEventType"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunMetaProgressionConfig__packProgressionsConfigs", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunMetaProgressionConfig"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunProgression__funRandomController", 
    "activeStage", 
    "conditions", 
    "config", 
    "getAllBonuses", 
    "hasUnlimitedProgression", 
    "isInUnlimitedProgression", 
    "isNotifiable", 
    "resetTimer", 
    "resetTimestamp", 
    "setResetTimestamp", 
    "stages", 
    "state", 
    "statusTimer", 
    "unlimitedProgression", 
    "updateCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.activeStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.getAllBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.hasUnlimitedProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isInUnlimitedProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isNotifiable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.setResetTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.stages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.statusTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.unlimitedProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.updateCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgression"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunProgressionConfig"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunProgressions__buildActiveProgression", 
    "_FunProgressions__buildProgression", 
    "_FunProgressions__eventsCache", 
    "_FunProgressions__invalidateProgressions", 
    "_FunProgressions__invokeProgressionEvent", 
    "_FunProgressions__itemsCache", 
    "_FunProgressions__onEventsSyncCompleted", 
    "_FunProgressions__onProgressionTick", 
    "_FunProgressions__onProgressionUpdate", 
    "_FunProgressions__onTokensUpdate", 
    "_FunProgressions__recalculateProgressionTimer", 
    "clear", 
    "fini", 
    "getActiveProgression", 
    "getProgressionTimer", 
    "getSettings", 
    "isProgressionExecutor", 
    "startProgressListening", 
    "stopProgressListening", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunProgressions", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pConfig, isFirst, isLast, quests, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invalidateProgressions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Security and Validation

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invokeProgressionEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onEventsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__recalculateProgressionTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests, newProgression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getProgressionTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.isProgressionExecutor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.startProgressListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.stopProgressListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progressionSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.sub_systems.fun_progressions.FunTimersShifts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "NOTIFICATIONS", 
    "PROGRESSION", 
    "SUB_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, User Interface

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Platform and System Integration

### fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable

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

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.Notifiable"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_COUNTER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_counter_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_EXECUTOR_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_executor_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_TRIGGER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_trigger_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_UNLIMITED_COUNTER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_counter_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_UNLIMITED_EXECUTOR_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_executor_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.PROGRESSION_UNLIMITED_TRIGGER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_trigger_{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Timers and Scheduling

### fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier"
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Social Features and Communication

### fun_random.gui.feature.sub_systems.fun_progressions.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, User Interface, Platform and System Integration, Progression and Economy

### fun_random.gui.feature.sub_systems.fun_progressions.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy

## Relationships

- fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.unlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.activeStage (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.hasUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.setResetTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.getAllBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimer (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isInUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.conditions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.statusTimer (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.resetTimestamp (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.state (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.isNotifiable (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.updateCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.stages (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgression - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgression.config (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig - **INHERITS** -> fun_random.helpers.server_settings._FunMetaProgressionConfig (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig._FunMetaProgressionConfig__packProgressionsConfigs (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunMetaProgressionConfig.defaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **INHERITS** -> skeletons.gui.game_control.IFunProgressions (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getProgressionTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionTick (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.startProgressListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getActiveProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invalidateProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onTokensUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__invokeProgressionEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__recalculateProgressionTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.isProgressionExecutor (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.stopProgressListening (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__buildActiveProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onProgressionUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressions._FunProgressions__onEventsSyncCompleted (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunTimersShifts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.dailyQuests (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getGroups (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.prefetcher (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActiveQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.questsProgress (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCompensation (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBattleQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isStarted (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.start (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.stop (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActionEntities (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRankedQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAllEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestByID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAffectedAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getRentAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getActions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getItemAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getBoosterAction (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.IEventsCache.getFutureEvents (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificators (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.Notifiable.addNotificator (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions.FunEventType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunEventType - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunEventType._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig - **INHERITS** -> fun_random.helpers.server_settings._FunProgressionConfig (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.FunProgressionConfig.defaults (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- fun_random.gui.feature.sub_systems.fun_progressions - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier - **DECLARES_METHOD** -> fun_random.gui.feature.sub_systems.fun_progressions.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_progressions - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)