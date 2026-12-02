# comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer
- **Objects:** 65
- **Updated:** 2026-12-02 10:58:42

## Objects

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/comp7_light_mission_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONDITION_GROUP_AND", 
    "IEventsCache", 
    "MISSIONS_STATES", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "findFirstConditionModel", 
    "getEventUIDataPacker", 
    "getFirstConditionModelFromQuestModel", 
    "packMissionItem"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.CONDITION_GROUP_AND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

and

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.MISSIONS_STATES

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

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Resources and Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.getFirstConditionModelFromQuestModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.packMissionItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getFutureEvents (Runtime class dictionary)