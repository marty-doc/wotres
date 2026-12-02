# grinch_progression.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.game_control
- **Objects:** 53
- **Updated:** 2026-12-02 11:00:35

## Objects

### grinch_progression.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GrinchProgressionController", 
    "GrinchSoundController", 
    "absolute_import", 
    "grinch_progression_controller", 
    "registerGameControllers", 
    "registerGrinchProgressionGameControllers"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_GrinchProgressionController__anyChapterAvailable", 
    "_GrinchProgressionController__eventsCache", 
    "_GrinchProgressionController__getCurrentSeasonData", 
    "_GrinchProgressionController__grinchCtrl", 
    "_GrinchProgressionController__itemsCache", 
    "_GrinchProgressionController__lobbyContext", 
    "_GrinchProgressionController__onClientUpdated", 
    "_GrinchProgressionController__onServerSettingsChange", 
    "_GrinchProgressionController__onUpdatePrimeTime", 
    "_GrinchProgressionController__resetCompletedQuests", 
    "_GrinchProgressionController__setUpdateTimer", 
    "_GrinchProgressionController__systemMessages", 
    "_GrinchProgressionController__updateGrinchConfig", 
    "claimReward", 
    "enoughForClaimReward", 
    "fini", 
    "getActiveChapters", 
    "getChapterDates", 
    "getClaimStats", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentChapterData", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getMaxPointsForCurChapter", 
    "getNumberOfClaimableRewards", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isAnyRewardAvailable", 
    "isEnabled", 
    "isPostProgression", 
    "isStepClaimed", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "showClaimableRewards", 
    "token"
  ], 
  "bases": [
    "grinch_progression.skeletons.game_controller.IGrinchProgressionController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__setUpdateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Timers and Scheduling

### grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.GrinchProgressionController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getActiveChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getClaimStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapterData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Vehicles

### grinch_progression.gui.game_control.GrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getMaxPointsForCurChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getNumberOfClaimableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.isAnyRewardAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.isPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchProgressionController.showClaimableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface

### grinch_progression.gui.game_control.GrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.game_control.GrinchProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchSoundController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onAccountBecomePlayer"
  ], 
  "bases": [
    "grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController"
  ]
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.GrinchSoundController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.game_control.GrinchSoundController"
}

**Additional Topics:** Sound and Audio, Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.registerGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (controllersList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### grinch_progression.gui.game_control.registerGrinchProgressionGameControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

## Relationships

- grinch_progression.gui.game_control - **IMPORTS** -> grinch_progression.gui.game_control.grinch_progression_controller (Runtime module namespace reference)
- grinch_progression.gui.game_control.GrinchSoundController - **INHERITS** -> grinch_progression.skeletons.grinch_sound_controller.IGrinchSoundController (Runtime class __bases__)
- grinch_progression.gui.game_control.GrinchSoundController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchSoundController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **INHERITS** -> grinch_progression.skeletons.game_controller.IGrinchProgressionController (Runtime class __bases__)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getClaimStats (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.claimReward (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.fini (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomePlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__setUpdateTimer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapterData (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.GrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.GrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__anyChapterAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__resetCompletedQuests (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getNumberOfClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onUpdatePrimeTime (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__updateGrinchConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onServerSettingsChange (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getActiveChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.isPostProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.showClaimableRewards (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.onLobbyInited (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.game_control.GrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__getCurrentSeasonData (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.isAnyRewardAvailable (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getMaxPointsForCurChapter (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController._GrinchProgressionController__onClientUpdated (Runtime class dictionary)
- grinch_progression.gui.game_control.GrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.game_control.GrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)