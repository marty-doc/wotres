# grinch_progression.gui.server_events.event_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/grinch_progression.gui.server_events.event_items
- **Objects:** 74
- **Updated:** 2026-12-02 11:00:38

## Objects

### grinch_progression.gui.server_events.event_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/server_events/event_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AccountRequirements", 
    "EVENT_TYPE", 
    "GRINCH_PROGRESSION_QUEST_PREFIX", 
    "GRINCH_TOKEN_STYLE_BY_ID", 
    "GrinchAccountRequirements", 
    "GrinchQuest", 
    "GrinchQuestBuilder", 
    "GrinchToken", 
    "IQuestBuilder", 
    "Quest", 
    "Token", 
    "TokenComplex", 
    "absolute_import", 
    "registerGrinchQuestBuilder", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.AccountRequirements

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_handleCondition", 
    "clearItemsCache", 
    "getTokens", 
    "hasIGRCondition", 
    "isAvailable"
  ], 
  "bases": [
    "gui.server_events.parsers.ConditionsParser"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.AccountRequirements._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.AccountRequirements.clearItemsCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.AccountRequirements.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.AccountRequirements.hasIGRCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.AccountRequirements.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.AccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.GRINCH_PROGRESSION_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch:progression:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.GrinchAccountRequirements

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_handleCondition"
  ], 
  "bases": [
    "gui.server_events.parsers.AccountRequirements"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.GrinchAccountRequirements._handleCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, uniqueName, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.GrinchAccountRequirements"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.GrinchQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.server_events.event_items.Quest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.GrinchQuestBuilder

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

### grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.GrinchQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.GrinchQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.GrinchToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.server_events.conditions.Token"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.IQuestBuilder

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

### grinch_progression.gui.server_events.event_items.IQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest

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

### grinch_progression.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.event_items.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.event_items.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.event_items.Token

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_isAvailable", 
    "eventsCache", 
    "getConsumeCount", 
    "getID", 
    "getImage", 
    "getNeededCount", 
    "getReceivedCount", 
    "getStyleID", 
    "getUserName", 
    "getWebID", 
    "isConsumable", 
    "isDailyQuest", 
    "isDisplayable", 
    "isOnSale", 
    "negate"
  ], 
  "bases": [
    "gui.server_events.conditions._Requirement"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token._isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getConsumeCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getNeededCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getReceivedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.event_items.Token.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.getWebID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.isConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.isDailyQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.event_items.Token.isDisplayable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.isOnSale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.Token.negate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.Token"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.TokenComplex

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TokenComplex(isDisplayable, styleID, webID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDisplayable", 
    "styleID", 
    "webID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.event_items.TokenComplex._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.TokenComplex._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TokenComplex object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.TokenComplex._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TokenComplex object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.TokenComplex.isDisplayable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.TokenComplex.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.event_items.TokenComplex.webID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.event_items.TokenComplex"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.server_events.event_items.registerGrinchQuestBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- grinch_progression.gui.server_events.event_items.TokenComplex - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.TokenComplex - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.TokenComplex._make (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.TokenComplex - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.event_items.TokenComplex.webID (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.TokenComplex - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.TokenComplex._replace (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.TokenComplex - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.event_items.TokenComplex.isDisplayable (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.TokenComplex - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.TokenComplex._asdict (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.TokenComplex - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.event_items.TokenComplex.styleID (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.IQuestBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchQuestBuilder - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.buildQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchQuestBuilder - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.GrinchQuestBuilder.isSuitableQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **INHERITS** -> gui.server_events.conditions._Requirement (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getNeededCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getStyleID (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getConsumeCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getID (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.isDisplayable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getWebID (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.isOnSale (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.negate (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getUserName (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getReceivedCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.isDailyQuest (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token._isAvailable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.isConsumable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Token - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Token.getImage (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchToken - **INHERITS** -> gui.server_events.conditions.Token (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.server_events.event_items.AccountRequirements - **INHERITS** -> gui.server_events.parsers.ConditionsParser (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.AccountRequirements.getTokens (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.AccountRequirements._handleCondition (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.AccountRequirements.clearItemsCache (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.AccountRequirements.hasIGRCondition (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.AccountRequirements - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.AccountRequirements.isAvailable (Runtime class dictionary)
- grinch_progression.gui.server_events.event_items.GrinchAccountRequirements - **INHERITS** -> gui.server_events.parsers.AccountRequirements (Runtime class __bases__)
- grinch_progression.gui.server_events.event_items.GrinchAccountRequirements - **DECLARES_METHOD** -> grinch_progression.gui.server_events.event_items.GrinchAccountRequirements._handleCondition (Runtime class dictionary)