# gui.prb_control.entities.base.squad.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.actions_validator
- **Objects:** 99
- **Updated:** 2026-12-02 11:15:12

## Objects

### gui.prb_control.entities.base.squad.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseActionsValidator", 
    "IEventsCache", 
    "SquadActionsValidator", 
    "SquadBalanceValidator", 
    "SquadVehiclesValidator", 
    "UNIT_RESTRICTION", 
    "UnitActionsValidator", 
    "UnitVehiclesValidator", 
    "VEHICLE_CLASS_INDICES", 
    "ValidationResult", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "unit_items"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "eventsCache"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getVehiclesInfo"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createLevelsValidator", 
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator", 
    "getLevelsValidator", 
    "getPlayerValidator", 
    "getSlotsValidator", 
    "getStateValidator", 
    "getVehiclesValidator", 
    "validateStateToStartBattle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getLevelsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.validateStateToStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator"
}

**Additional Topics:** Battle Logic, User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_getVehiclesInfo", 
    "_isCheckForRent", 
    "_isValidMode", 
    "_isVehicleSuitableForMode", 
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isCheckForRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isValidMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.squad.actions_validator.ValidationResult"
}

**Additional Topics:** User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_validator.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.actions_validator.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitVehiclesValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.SquadVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.SquadBalanceValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.ValidationResult._make (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.ValidationResult._replace (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.ValidationResult - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.prefetcher (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.questsProgress (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isStarted (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.start (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.stop (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getRentAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getActions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getItemAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isCheckForRent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._getVehiclesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._validate (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isVehicleSuitableForMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitVehiclesValidator._isValidMode (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.unit.actions_validator.UnitActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.actions_validator - **IMPORTS** -> gui.prb_control.items.unit_items (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getStateValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createSlotsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator._createLevelsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getPlayerValidator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.validateStateToStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_validator.UnitActionsValidator.getLevelsValidator (Runtime class dictionary)