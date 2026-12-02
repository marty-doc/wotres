# gui.server_events.cond_formatters.bonus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.cond_formatters.bonus
- **Objects:** 156
- **Updated:** 2026-12-02 11:16:06

## Objects

### gui.server_events.cond_formatters.bonus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/cond_formatters/bonus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_RESULTS_KEYS", 
    "BattlesCountFormatter", 
    "CONDITION_ICON", 
    "CumulativableFormatter", 
    "DEFAULT_GROUP_BY_KEY", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "GROUP_BY_FORMATTERS_DATA", 
    "IEventsCache", 
    "IItemsCache", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MISSIONS_ALIASES", 
    "MissionFormatter", 
    "MissionsBattleConditionsFormatter", 
    "MissionsBonusConditionsFormatter", 
    "MissionsVehicleListFormatter", 
    "POSSIBLE_BATTLE_RESUTLS_KEYS", 
    "QUESTS", 
    "VehiclesDamageFormatter", 
    "VehiclesKillFormatter", 
    "VehiclesStunFormatter", 
    "ZERO_COUNT", 
    "_CumulativableFormatter", 
    "_CumulativeResultFormatter", 
    "_CumulativeSumFormatter", 
    "_VehicleCumulativeFormatter", 
    "_VehicleDamageCumulativeFormatter", 
    "_VehicleKillsCumulativeFormatter", 
    "_VehicleStunCumulativeFormatter", 
    "dependency", 
    "formatters", 
    "i18n", 
    "packDescriptionField", 
    "packMissionClassProgress", 
    "packMissionLevelProgress", 
    "packMissionNationProgress", 
    "packMissionVehicleProgress"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.BattlesCountFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.BattlesCountFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.BattlesCountFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.CONDITION_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.CumulativableFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_formatByGroup", 
    "formatByGroup", 
    "getGroupByValue"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.CumulativableFormatter._formatByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, groupByKey, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.CumulativableFormatter.formatByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, groupByKey, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.CumulativableFormatter.getGroupByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.DEFAULT_GROUP_BY_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FORMATTER_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX", 
    "COMPLEX_RELATION", 
    "CUMULATIVE", 
    "DESCRIPTION", 
    "RELATION", 
    "SIMPLE_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FormattableField

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FormattableField(formatterID, args)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "formatterID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FormattableField._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FormattableField._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FormattableField object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FormattableField._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FormattableField object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FormattableField.args

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.FormattableField.formatterID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.FormattableField"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache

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

### gui.server_events.cond_formatters.bonus.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.cond_formatters.bonus.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.cond_formatters.bonus.MISSIONS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle", 
    "_packGui", 
    "getDescription", 
    "getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.getConditionFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.MissionsBonusConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_MissionsVehicleListFormatter__makeVehicleVO", 
    "_format", 
    "_formatClassesEnumeration", 
    "_formatData", 
    "_getConditionClassesList", 
    "_getConditionData", 
    "_getConditionLevelsList", 
    "_getConditionNationsList", 
    "_getDescription", 
    "_getLabelKey", 
    "_getTitle", 
    "_getTitleKey", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._MissionsVehicleListFormatter__makeVehicleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatClassesEnumeration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionClassesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, classNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionLevelsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, levelNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionNationsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getLabelKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitleKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "UTILITY_DAMAGE_TAGS", 
    "_getIconKey", 
    "_getTitleKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getTitleKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.VehiclesKillFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getIconKey", 
    "_getTitleKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesKillFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getTitleKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesKillFormatter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.VehiclesStunFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getIconKey", 
    "_getTitleKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesStunFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getTitleKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus.VehiclesStunFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus.ZERO_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CumulativableFormatter__eventsCache", 
    "_cumulativeFormat", 
    "_format", 
    "_getComplexTitle", 
    "_getProgressData", 
    "_getTitle", 
    "_groupedByFormat"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter", 
    "gui.server_events.cond_formatters.formatters.CumulativableFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._cumulativeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._getComplexTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, current, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, current, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativableFormatter._groupedByFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getIconKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeSumFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CumulativeSumFormatter__eventsCache", 
    "_getDescription", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativableFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeSumFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._CumulativeSumFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_cumulativeFormat", 
    "_getConditionTitle", 
    "_groupedByFormat"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativableFormatter", 
    "gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._cumulativeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._getConditionTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, condition, current, total)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._groupedByFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition, event, progressData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus._VehicleDamageCumulativeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter", 
    "gui.server_events.cond_formatters.postbattle.VehiclesDamageFormatter"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus._VehicleKillsCumulativeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter", 
    "gui.server_events.cond_formatters.postbattle.VehiclesKillFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabelKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter", 
    "gui.server_events.cond_formatters.postbattle.VehiclesStunFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter._getLabelKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.cond_formatters.bonus.packDescriptionField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (description)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.cond_formatters.bonus.packMissionClassProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupByKey, current, total)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.packMissionLevelProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupByKey, current, total)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.packMissionNationProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupByKey, current, total)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.cond_formatters.bonus.packMissionVehicleProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupByKey, current, total)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.server_events.cond_formatters.bonus._VehicleDamageCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleDamageCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.postbattle.VehiclesDamageFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleKillsCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleKillsCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.postbattle.VehiclesKillFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.CumulativableFormatter._formatByGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.CumulativableFormatter.formatByGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.CumulativableFormatter.getGroupByValue (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativeSumFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativeSumFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeSumFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativeSumFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionFormatter.getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionFormatter.getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IItemsCache.items (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IItemsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IItemsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IItemsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionNationsList (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionData (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getLabelKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionClassesList (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getConditionLevelsList (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatClassesEnumeration (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._MissionsVehicleListFormatter__makeVehicleVO (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsVehicleListFormatter._formatData (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.server_events.cond_formatters.bonus - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter._cumulativeFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter._groupedByFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter._getComplexTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativableFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter._getProgressData (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.MissionsBonusConditionsFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.VehiclesDamageFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.start (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.init (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.update (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.IEventsCache - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.postbattle.VehiclesStunFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._VehicleStunCumulativeFormatter._getLabelKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.BattlesCountFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.BattlesCountFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.BattlesCountFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.BattlesCountFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._getConditionTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._cumulativeFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._VehicleCumulativeFormatter._groupedByFormat (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.QUESTS - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter - **INHERITS** -> gui.server_events.cond_formatters.bonus._CumulativableFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus._CumulativeResultFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus._CumulativeResultFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesStunFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesStunFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesStunFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.VehiclesStunFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FormattableField - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.FormattableField._make (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FormattableField - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.FormattableField.args (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.FormattableField._replace (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FormattableField - **DECLARES_PROPERTY** -> gui.server_events.cond_formatters.bonus.FormattableField.formatterID (Runtime property descriptor)
- gui.server_events.cond_formatters.bonus.FormattableField - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.FormattableField._asdict (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesKillFormatter - **INHERITS** -> gui.server_events.cond_formatters.formatters.MissionsVehicleListFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.bonus.VehiclesKillFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.VehiclesKillFormatter - **DECLARES_METHOD** -> gui.server_events.cond_formatters.bonus.VehiclesKillFormatter._getTitleKey (Runtime class dictionary)
- gui.server_events.cond_formatters.bonus.FORMATTER_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)