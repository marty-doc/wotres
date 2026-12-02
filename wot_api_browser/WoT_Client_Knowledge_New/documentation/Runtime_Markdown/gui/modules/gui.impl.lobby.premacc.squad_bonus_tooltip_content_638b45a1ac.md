# gui.impl.lobby.premacc.squad_bonus_tooltip_content

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.premacc.squad_bonus_tooltip_content
- **Objects:** 143
- **Updated:** 2026-12-02 11:13:11

## Objects

### gui.impl.lobby.premacc.squad_bonus_tooltip_content

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/premacc/squad_bonus_tooltip_content.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BonusState", 
    "IEventsCache", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "R", 
    "SquadBonusTooltipContent", 
    "SquadBonusTooltipContentModel", 
    "SquadBonusTooltipType", 
    "ViewImpl", 
    "ViewSettings", 
    "_floatToPercents", 
    "_getHeaderInfoTooltipType", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.BonusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBattleType", 
    "getCreditsBonusWithPremium", 
    "getCreditsBonusWithoutPremium", 
    "getExperienceBonus", 
    "getType", 
    "setBattleType", 
    "setCreditsBonusWithPremium", 
    "setCreditsBonusWithoutPremium", 
    "setExperienceBonus", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithoutPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getExperienceBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithoutPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setExperienceBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMMON", 
    "SIMPLE", 
    "SIMPLEWITHBONUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.squad_bonus_tooltip_content._floatToPercents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.premacc.squad_bonus_tooltip_content._getHeaderInfoTooltipType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setExperienceBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithoutPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getCreditsBonusWithPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithoutPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.setCreditsBonusWithPremium (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipContentModel.getExperienceBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.SquadBonusTooltipType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.BonusState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.premacc.squad_bonus_tooltip_content.IEventsCache.getFutureEvents (Runtime class dictionary)