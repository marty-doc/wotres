# gui.impl.lobby.user_missions.tooltips.quest_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.tooltips.quest_tooltip
- **Objects:** 62
- **Updated:** 2026-12-02 11:13:58

## Objects

### gui.impl.lobby.user_missions.tooltips.quest_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/tooltips/quest_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseQuestTooltip", 
    "DailyQuestTooltip", 
    "IItemsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "WeeklyQuestTooltip", 
    "WidgetQuestModel", 
    "absolute_import", 
    "dependency", 
    "packQuestBonusModel", 
    "weeklyBonusSortKey"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip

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
    "_fillViewModel", 
    "_finalize", 
    "_getRewardsSortKey", 
    "_getSettings", 
    "_itemsCache", 
    "_onLoading", 
    "_packBonuses", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, data, bonusPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Vehicles

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.R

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

**Additional Topics:** Missions and Objectives, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Localization and Text

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getRewardsSortKey", 
    "_getSettings"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getRewardsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setSpecialConditionIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.packQuestBonusModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.tooltips.quest_tooltip.weeklyBonusSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables

## Relationships

- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WidgetQuestModel.getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._packBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.DailyQuestTooltip._getRewardsSortKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip - **INHERITS** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.BaseQuestTooltip (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.quest_tooltip.WeeklyQuestTooltip._getRewardsSortKey (Runtime class dictionary)