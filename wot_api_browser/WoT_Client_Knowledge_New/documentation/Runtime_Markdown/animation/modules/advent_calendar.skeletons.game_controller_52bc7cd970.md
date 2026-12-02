# advent_calendar.skeletons.game_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/advent_calendar.skeletons.game_controller
- **Objects:** 40
- **Updated:** 2026-12-02 10:57:22

## Objects

### advent_calendar.skeletons.game_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IAdventCalendarController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.skeletons.game_controller.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.skeletons.game_controller.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.skeletons.game_controller.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar.skeletons.game_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

### advent_calendar.skeletons.game_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Replays and Battle Recording

## Relationships

- advent_calendar.skeletons.game_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.fini (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.init (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onConnected (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onDisconnected (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IGameController.onLobbyInited (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.skeletons.game_controller.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.skeletons.game_controller - **IMPORTS** -> typing (Runtime module namespace reference)