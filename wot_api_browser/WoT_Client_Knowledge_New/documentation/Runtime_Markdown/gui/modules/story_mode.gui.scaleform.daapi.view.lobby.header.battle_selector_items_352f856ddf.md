# story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items
- **Objects:** 58
- **Updated:** 2026-12-02 11:23:01

## Objects

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/lobby/header/battle_selector_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IStoryModeController", 
    "PREBATTLE_ACTION_NAME", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "_StoryModeItem", 
    "absolute_import", 
    "addStoryModeType", 
    "backport", 
    "battle_selector_items", 
    "dependency", 
    "selectorUtils"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController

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

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.R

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

**Additional Topics:** XML and Game Configuration

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_update", 
    "getLargerIcon", 
    "getSmallIcon", 
    "isRandomBattle", 
    "isShowEventIndication", 
    "select", 
    "setLocked", 
    "storyModeCtrl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getLargerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isShowEventIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem"
}

### story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.addStoryModeType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getLargerIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.setLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isRandomBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem._update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.isShowEventIndication (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.getSmallIcon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items._StoryModeItem.select (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)