# story_mode.gui.impl.lobby.difficulty_hint_checker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.difficulty_hint_checker
- **Objects:** 50
- **Updated:** 2026-12-02 11:22:57

## Objects

### story_mode.gui.impl.lobby.difficulty_hint_checker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/difficulty_hint_checker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DifficultyHintChecker", 
    "IStoryModeController", 
    "MissionLockCondition", 
    "MissionType", 
    "absolute_import", 
    "dependency", 
    "first"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "BY_MISSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.difficulty_hint_checker.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.MissionType._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.MissionLockCondition._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.difficulty_hint_checker.DifficultyHintChecker.check (Runtime class dictionary)
- story_mode.gui.impl.lobby.difficulty_hint_checker - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)