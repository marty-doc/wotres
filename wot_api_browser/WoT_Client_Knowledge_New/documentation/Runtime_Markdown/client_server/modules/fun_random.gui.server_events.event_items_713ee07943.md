# fun_random.gui.server_events.event_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/fun_random.gui.server_events.event_items
- **Objects:** 75
- **Updated:** 2026-12-02 10:59:52

## Objects

### fun_random.gui.server_events.event_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/server_events/event_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "FunProgressionTriggerQuest", 
    "FunProgressionTriggerQuestBuilder", 
    "FunProgressionUnlimitedTriggerQuest", 
    "FunProgressionUnlimitedTriggerQuestBuilder", 
    "FunProgressionWatcher", 
    "IQuestBuilder", 
    "PROGRESSION_COUNTER_TEMPLATE", 
    "PROGRESSION_UNLIMITED_COUNTER_TEMPLATE", 
    "Quest", 
    "absolute_import", 
    "getIdByTrigger", 
    "getProgressionNameByTrigger", 
    "hasActiveProgression", 
    "isFunProgressionTrigger", 
    "isFunProgressionUnlimitedTrigger", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_alt_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_alt_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ALT_TRIGGER_QUEST_ID", 
    "COUNTER_TEMPLATE", 
    "MAIN_TRIGGER_QUEST_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "findAndSaveAltQuest", 
    "getAltQuest", 
    "getBonusCounterNumber", 
    "getCurrentProgress", 
    "getDetailedProgress", 
    "getEarnedPoints", 
    "getQuestCondition", 
    "getTotalProgress", 
    "isCompleted", 
    "isForActiveProgression", 
    "isMain", 
    "isShowedPostBattle", 
    "showMissionAction"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.findAndSaveAltQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getAltQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getBonusCounterNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getDetailedProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getEarnedPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getQuestCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isForActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isMain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isShowedPostBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALT_TRIGGER_QUEST_ID", 
    "COUNTER_TEMPLATE", 
    "MAIN_TRIGGER_QUEST_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "getQuestCondition"
  ], 
  "bases": [
    "fun_random.gui.server_events.event_items.FunProgressionTriggerQuest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest.getQuestCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.IQuestBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.IQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.PROGRESSION_COUNTER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_counter_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.PROGRESSION_UNLIMITED_COUNTER_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_counter_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### fun_random.gui.server_events.event_items.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.server_events.event_items.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.getIdByTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (triggerQuestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.server_events.event_items.getProgressionNameByTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (triggerQuestID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.isFunProgressionTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.isFunProgressionUnlimitedTrigger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### fun_random.gui.server_events.event_items.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

## Relationships

- fun_random.gui.server_events.event_items.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.server_events.event_items.IQuestBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_PROPERTY** -> fun_random.gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- fun_random.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest - **INHERITS** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionUnlimitedTriggerQuest.getQuestCondition (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isCompleted (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isForActiveProgression (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getDetailedProgress (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getAltQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.findAndSaveAltQuest (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getBonusCounterNumber (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getEarnedPoints (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.showMissionAction (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getQuestCondition (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isShowedPostBattle (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.isMain (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getCurrentProgress (Runtime class dictionary)
- fun_random.gui.server_events.event_items.FunProgressionTriggerQuest - **DECLARES_METHOD** -> fun_random.gui.server_events.event_items.FunProgressionTriggerQuest.getTotalProgress (Runtime class dictionary)