# story_mode.gui.prb_control.entities.pre_queue.actions_validator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.prb_control.entities.pre_queue.actions_validator
- **Objects:** 65
- **Updated:** 2026-12-02 11:22:59

## Objects

### story_mode.gui.prb_control.entities.pre_queue.actions_validator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/actions_validator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsValidatorComposite", 
    "BaseActionsValidator", 
    "IStoryModeController", 
    "InQueueValidator", 
    "StoryModeActionsValidator", 
    "StoryModeStateValidator", 
    "ValidationResult", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_validate", 
    "addValidator", 
    "addWarning", 
    "removeValidator", 
    "removeWarning"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, validator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_isEnabled", 
    "_validate", 
    "canPlayerDoAction"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController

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

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.BaseActionsValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ValidationResult(isValid, restriction, ctx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "isValid", 
    "restriction"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ValidationResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ValidationResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

### story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Security and Validation

## Relationships

- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.StoryModeStateValidator._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator.canPlayerDoAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.BaseActionsValidator._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.InQueueValidator._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.restriction (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._make (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.isValid (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult.ctx (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._replace (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ValidationResult._asdict (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **INHERITS** -> gui.prb_control.entities.base.actions_validator.BaseActionsValidator (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeWarning (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite._validate (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.removeValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.actions_validator.ActionsValidatorComposite.addWarning (Runtime class dictionary)