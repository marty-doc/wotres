# grinch.messenger.formatters.token_quest_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.messenger.formatters.token_quest_subformatters
- **Objects:** 55
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.messenger.formatters.token_quest_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/messenger/formatters/token_quest_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GrinchProgressionRewardsBaseFormatter", 
    "GrinchProgressionRewardsSyncFormatter", 
    "IGrinchProgressionController", 
    "MessageData", 
    "NotificationPriorityLevel", 
    "PREFIX", 
    "ServiceChannelFormatter", 
    "SyncTokenQuestsSubFormatter", 
    "TokenQuestsSubFormatter", 
    "absolute_import", 
    "dependency", 
    "g_settings", 
    "getRewardsForQuests"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_GrinchProgressionRewardsBaseFormatter__gpController", 
    "_format", 
    "_formatSingleQuestCompletion", 
    "_isQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._formatSingleQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter", 
    "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter"
}

**Additional Topics:** Progression and Economy, Client-Server Communication, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Resources and Configuration

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### grinch.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Missions and Objectives

### grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel"
}

**Additional Topics:** Social Features and Communication, Missions and Objectives

### grinch.messenger.formatters.token_quest_subformatters.PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDossierPopUps", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierData, popUpRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### grinch.messenger.formatters.token_quest_subformatters.getRewardsForQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, questIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

## Relationships

- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter - **INHERITS** -> grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsSyncFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.format (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._isQuestOfThisGroup (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._format (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.GrinchProgressionRewardsBaseFormatter._formatSingleQuestCompletion (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.SyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> grinch.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- grinch.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> grinch.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- grinch.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> grinch.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)