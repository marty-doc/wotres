# last_stand.gui.game_control.ls_story_point_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_story_point_controller
- **Objects:** 111
- **Updated:** 2026-12-02 11:20:35

## Objects

### last_stand.gui.game_control.ls_story_point_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_story_point_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Event", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "IGlobalListener", 
    "ILSController", 
    "ILSStoryPointController", 
    "LSStoryPointController", 
    "StoryPointsSettings", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache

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

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_story_point_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_story_point_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "isStoryPointReceived", 
    "onStoryPointStatusUpdated", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.storyPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "FIRST_STORY_POINT_INDEX", 
    "_LSStoryPointController__handleTokensUpdate", 
    "_initStoryPoints", 
    "eventsCache", 
    "fini", 
    "getIndex", 
    "getStoryPointIDByIndex", 
    "getStoryPointsCount", 
    "init", 
    "isStoryPointReceived", 
    "lsCtrl", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "selectedStoryPointID", 
    "storyPoints"
  ], 
  "bases": [
    "last_stand.skeletons.ls_story_point_controller.ILSStoryPointController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._LSStoryPointController__handleTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._initStoryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointIDByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.isStoryPointReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, storyPointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.selectedStoryPointID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.storyPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_story_point_controller.StoryPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TOKEN_LIMIT", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_story_point_controller.g_clientUpdateManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **INHERITS** -> last_stand.skeletons.ls_story_point_controller.ILSStoryPointController (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._LSStoryPointController__handleTokensUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.isStoryPointReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController._initStoryPoints (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.LSStoryPointController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_story_point_controller.StoryPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointsCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.getStoryPointIDByIndex (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.selectedStoryPointID (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.storyPoints (Runtime property descriptor)
- last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_story_point_controller.ILSStoryPointController.isStoryPointReceived (Runtime class dictionary)
- last_stand.gui.game_control.ls_story_point_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.game_control.ls_story_point_controller - **IMPORTS** -> Event (Runtime module namespace reference)