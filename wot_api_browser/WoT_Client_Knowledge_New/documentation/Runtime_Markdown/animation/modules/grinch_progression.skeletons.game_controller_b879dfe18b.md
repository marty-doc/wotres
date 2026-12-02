# grinch_progression.skeletons.game_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/grinch_progression.skeletons.game_controller
- **Objects:** 40
- **Updated:** 2026-12-02 11:00:39

## Objects

### grinch_progression.skeletons.game_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IGrinchProgressionController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### grinch_progression.skeletons.game_controller.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

## Relationships

- grinch_progression.skeletons.game_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.fini (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.init (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onConnected (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onDisconnected (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGameController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGameController.onLobbyInited (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.skeletons.game_controller.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.skeletons.game_controller - **IMPORTS** -> typing (Runtime module namespace reference)