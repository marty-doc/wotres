# comp7_light.gui.impl.lobby.progression_main_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.progression_main_view
- **Objects:** 89
- **Updated:** 2026-12-02 10:58:44

## Objects

### comp7_light.gui.impl.lobby.progression_main_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/progression_main_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "GENERAL_SOUND_SPACE", 
    "LeaderboardRewardTooltipView", 
    "LobbyWindow", 
    "MainViews", 
    "ProgressionMainView", 
    "ProgressionMainViewModel", 
    "ProgressionView", 
    "ProgressionViewWindow", 
    "R", 
    "SubModelPresenter", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "absolute_import", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.GENERAL_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_LeaderboardRewardTooltipView__comp7LightController", 
    "_LeaderboardRewardTooltipView__state", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, Equipment and Consumables

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow"
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow"
}

### comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow"
}

### comp7_light.gui.impl.lobby.progression_main_view.MainViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.MainViews._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.MainViews"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_ProgressionMainView__loadersMap", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentPresenter", 
    "loadProgression", 
    "switchSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._ProgressionMainView__loadersMap

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.currentPresenter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.loadProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.switchSubView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getProgressionModelType", 
    "getViewType", 
    "progressionModel", 
    "setViewType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getProgressionModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.progressionModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.setViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_ProgressionView__bonuses", 
    "_ProgressionView__comp7LightController", 
    "_ProgressionView__comp7LightProgressionController", 
    "_ProgressionView__eventsCache", 
    "_ProgressionView__markAsVisited", 
    "_ProgressionView__onAboutClicked", 
    "_ProgressionView__onClose", 
    "_ProgressionView__onSyncCompleted", 
    "_ProgressionView__tooltipData", 
    "_ProgressionView__updateBattleQuestsCards", 
    "_ProgressionView__updateMissionVisitedArray", 
    "_ProgressionView__updateModel", 
    "_ProgressionView__updateProgression", 
    "_ProgressionView__updateProgressionPoints", 
    "_ProgressionView__updateSchedule", 
    "_getEvents", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__markAsVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onAboutClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleQuestsModel, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateMissionVisitedArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionVisitedArray, questsIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgressionPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateSchedule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Timers and Scheduling

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ProgressionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ProgressionViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.isLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.parentView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.progression_main_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.progression_main_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.impl.lobby.progression_main_view.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- comp7_light.gui.impl.lobby.progression_main_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewFlags - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewFlags.getViewType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewImpl - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.parentView (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._getParent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.LobbyWindow.getInstances (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.currentPresenter (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView._ProgressionMainView__loadersMap (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.switchSubView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainView.loadProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.layoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.flags (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.proxy (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ViewSettings - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ViewSettings.model (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getViewType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.setViewType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.progressionModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionMainViewModel.getProgressionModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionViewWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.progression_main_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.getParentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateMissionVisitedArray (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onSyncCompleted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateBattleQuestsCards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateSchedule (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__markAsVisited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onClose (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateProgressionPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.ProgressionView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.ProgressionView._ProgressionView__onAboutClicked (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.MainViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.MainViews - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.MainViews._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.progression_main_view.LeaderboardRewardTooltipView._fillViewModel (Runtime class dictionary)