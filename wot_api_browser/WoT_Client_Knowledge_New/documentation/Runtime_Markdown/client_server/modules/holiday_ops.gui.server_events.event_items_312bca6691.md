# holiday_ops.gui.server_events.event_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.gui.server_events.event_items
- **Objects:** 41
- **Updated:** 2026-12-02 11:19:39

## Objects

### holiday_ops.gui.server_events.event_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/server_events/event_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CelebrityQuest", 
    "CelebrityQuestBuilder", 
    "IQuestBuilder", 
    "Quest", 
    "absolute_import", 
    "isCelebrityQuest"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.event_items.CelebrityQuest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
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

### holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder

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

### holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.IQuestBuilder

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

### holiday_ops.gui.server_events.event_items.IQuestBuilder.buildQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.IQuestBuilder.isSuitableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.IQuestBuilder"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest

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

### holiday_ops.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.event_items.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.event_items.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.server_events.event_items.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.server_events.event_items.Quest"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.server_events.event_items.isCelebrityQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- holiday_ops.gui.server_events.event_items.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.isCompleted (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.isCompletedByGroup (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getCompensation (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.setParentsName (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getParentsName (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getProgressExpiryTime (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getChildren (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.setParents (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.postBattleInfo (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_PROPERTY** -> holiday_ops.gui.server_events.event_items.Quest.linkedActions (Runtime property descriptor)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest._bonusDecorator (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.shouldBeShown (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getSuitableVehicles (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.isCompensationPossible (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest._checkVehicleConditions (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest._checkConditions (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getParents (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getGroupType (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getProgressData (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getBonuses (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.showMissionAction (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.hasBonusType (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getBonusCount (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getUserType (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getConditionsDescription (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.setChildren (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.isAvailable (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.Quest - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.Quest.getRawBonuses (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.IQuestBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.IQuestBuilder.buildQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.IQuestBuilder - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.IQuestBuilder.isSuitableQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.CelebrityQuest - **INHERITS** -> gui.server_events.event_items.Quest (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder - **INHERITS** -> gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.buildQuest (Runtime class dictionary)
- holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder - **DECLARES_METHOD** -> holiday_ops.gui.server_events.event_items.CelebrityQuestBuilder.isSuitableQuest (Runtime class dictionary)