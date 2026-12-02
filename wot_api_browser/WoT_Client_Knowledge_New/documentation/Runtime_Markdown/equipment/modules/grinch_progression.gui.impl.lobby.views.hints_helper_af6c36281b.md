# grinch_progression.gui.impl.lobby.views.hints_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.impl.lobby.views.hints_helper
- **Objects:** 54
- **Updated:** 2026-12-02 11:00:37

## Objects

### grinch_progression.gui.impl.lobby.views.hints_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "HintState", 
    "HintsHelper", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "readCurrentHintState", 
    "readHintState", 
    "setCurrentHintState", 
    "setHintState"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE", 
    "COINS", 
    "FINISH", 
    "MISSIONS", 
    "MOVE", 
    "NONE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintState"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_HintsHelper__gpController", 
    "_HintsHelper__setState", 
    "_grinchController", 
    "clear", 
    "hideHint", 
    "hintState", 
    "isHintVisible", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper._HintsHelper__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hideHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hintId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hintState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.isHintVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper"
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController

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

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Progression and Economy, Entities and Components

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Progression and Economy, Entities and Components

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Resources and Configuration

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Vehicles

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Progression and Economy, Entities and Components

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.readCurrentHintState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.readHintState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.setCurrentHintState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### grinch_progression.gui.impl.lobby.views.hints_helper.setHintState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintState - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintState._member_type_ (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.hints_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hintState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.isHintVisible (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.hideHint (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper._HintsHelper__setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.hints_helper.HintsHelper.updateState (Runtime class dictionary)