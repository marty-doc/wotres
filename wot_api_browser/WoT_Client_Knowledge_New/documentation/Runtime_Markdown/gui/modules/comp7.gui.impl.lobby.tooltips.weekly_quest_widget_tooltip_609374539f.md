# comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip
- **Objects:** 59
- **Updated:** 2026-12-02 10:58:24

## Objects

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/weekly_quest_widget_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Comp7WeeklyQuestPacker", 
    "IComp7WeeklyQuestsController", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "WeeklyQuestWidgetTooltip", 
    "WeeklyQuestWidgetTooltipModel", 
    "absolute_import", 
    "dependency", 
    "fillIntsArray", 
    "fillViewModelsArray", 
    "getComp7BonusPacker", 
    "packQuestBonuses"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Comp7WeeklyQuestPacker__comp7Controller", 
    "_Comp7WeeklyQuestPacker__getQuestState", 
    "_Comp7WeeklyQuestPacker__hasSuitableVehicles", 
    "_Comp7WeeklyQuestPacker__isComp7Available", 
    "_Comp7WeeklyQuestPacker__isUnavailablePeriod", 
    "getData", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getQuests", 
    "onWeeklyQuestsUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "REWARD", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl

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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings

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

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_WeeklyQuestWidgetTooltip__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestWidgetTooltip__getQuestsState", 
    "_WeeklyQuestWidgetTooltip__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip"
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "QUESTS_PER_WEEK", 
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getDescription", 
    "getQuestNumbersToRewards", 
    "getQuestNumbersToRewardsType", 
    "getQuestsPassed", 
    "getState", 
    "getTimeToNewQuests", 
    "getTotalQuests", 
    "setBonuses", 
    "setDescription", 
    "setQuestNumbersToRewards", 
    "setQuestsPassed", 
    "setState", 
    "setTimeToNewQuests", 
    "setTotalQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestsPassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTimeToNewQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTotalQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestNumbersToRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestsPassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTimeToNewQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTotalQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.getComp7BonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.IComp7WeeklyQuestsController.getQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__updateModel (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltip._WeeklyQuestWidgetTooltip__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.pack (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker.getData (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.Comp7WeeklyQuestPacker._Comp7WeeklyQuestPacker__getQuestState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTotalQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewardsType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTimeToNewQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestNumbersToRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonusesType (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.getTimeToNewQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setTotalQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setQuestNumbersToRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.WeeklyQuestWidgetTooltipModel.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.State._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.weekly_quest_widget_tooltip.ViewSettings.model (Runtime property descriptor)