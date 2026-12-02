# story_mode.gui.prb_control.entities.pre_queue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.prb_control.entities.pre_queue
- **Objects:** 52
- **Updated:** 2026-12-02 11:22:59

## Objects

### story_mode.gui.prb_control.entities.pre_queue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "IStoryModeController", 
    "LogButtons", 
    "R", 
    "TasksCompletedWarningLogger", 
    "WarningDialogBuilder", 
    "absolute_import", 
    "actions_validator", 
    "adisp_async", 
    "adisp_process", 
    "checkTasksAvailable", 
    "ctx", 
    "dependency", 
    "dialogs", 
    "entity", 
    "future_async", 
    "permissions", 
    "tasksAvailableCheck"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.LogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.LogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.LogButtons"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.TasksCompletedWarningLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.WarningDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.builders.ResSimpleDialogBuilder"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Platform and System Integration

### story_mode.gui.prb_control.entities.pre_queue.checkTasksAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.tasksAvailableCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> story_mode.gui.prb_control.entities.pre_queue.ctx (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> wg_async (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue.TasksCompletedWarningLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.LogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.LogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.LogButtons - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.LogButtons._member_type_ (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> story_mode.gui.prb_control.entities.pre_queue.entity (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue.WarningDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.ResSimpleDialogBuilder (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue - **IMPORTS** -> story_mode.gui.prb_control.entities.pre_queue.permissions (Runtime module namespace reference)