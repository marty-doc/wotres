# battle_royale.gui.impl.lobby.views.quests_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.quests_packer
- **Objects:** 105
- **Updated:** 2026-12-02 10:57:45

## Objects

### battle_royale.gui.impl.lobby.views.quests_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/quests_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BRDailyQuestUIDataPacker", 
    "BattleQuestUIDataPacker", 
    "BonusUIPacker", 
    "DECORATION_SIZES", 
    "DailyQuestModel", 
    "IEventsCache", 
    "PreformattedConditionModel", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "findFirstConditionModel", 
    "getBonusPacker", 
    "getEventUIDataPacker", 
    "logging", 
    "packQuestBonusModelAndTooltipData"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BRDailyQuestUIDataPacker__resolveQuestIcon", 
    "_packBonuses", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonusConds", 
    "_packBonuses", 
    "_packDefaultConds", 
    "_packModel", 
    "_packPostBattleConds", 
    "getTooltipData", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonusConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packDefaultConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packPostBattleConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.DECORATION_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BONUS", 
    "CARDS", 
    "DAILY", 
    "DETAILS", 
    "DISCOUNT", 
    "MARATHON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getDescrData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTitleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setDescrData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setIconKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setProgressType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTitleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.quests_packer.packQuestBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

## Relationships

- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.quests_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.quests_packer.DECORATION_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._packBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker._BRDailyQuestUIDataPacker__resolveQuestIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BRDailyQuestUIDataPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.getIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.DailyQuestModel.setIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.BonusUIPacker.pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer - **IMPORTS** -> constants (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setEarned (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getEarned (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTotal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.setTotal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.quests_packer.PreformattedConditionModel.getSortKey (Runtime class dictionary)