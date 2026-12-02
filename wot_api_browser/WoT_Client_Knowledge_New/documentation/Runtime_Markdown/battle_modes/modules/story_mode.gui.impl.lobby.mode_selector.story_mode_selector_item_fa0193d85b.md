# story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item
- **Objects:** 73
- **Updated:** 2026-12-02 11:22:58

## Objects

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/mode_selector/story_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EVENT_SUFFIX", 
    "GUI_SETTINGS", 
    "IStoryModeController", 
    "ModeSelectorLegacyItem", 
    "R", 
    "SelectorCardLogger", 
    "StoryModeSelectorItem", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_rMode", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "isWelcomeScreenSeen", 
    "missionsSchema", 
    "settingsSchema", 
    "showBrowserOverlayView"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.EVENT_SUFFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController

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

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logInfoClick", 
    "logSelfClick"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logSelfClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getModeStringsRoot", 
    "_getPositionByModeName", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_setModeDescription", 
    "_setResourcesFolderName", 
    "_storyModeCtrl", 
    "_uiLogger", 
    "eventSuffix", 
    "handleClick", 
    "handleInfoPageClick"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getModeStringsRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getPositionByModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isNewLabelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setModeDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeStrings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setResourcesFolderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.eventSuffix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item._rMode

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.isWelcomeScreenSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logSelfClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.SelectorCardLogger.logInfoClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setResourcesFolderName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._isNewLabelVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem.eventSuffix (Runtime property descriptor)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getPositionByModeName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._setModeDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mode_selector.story_mode_selector_item.StoryModeSelectorItem._getModeStringsRoot (Runtime class dictionary)