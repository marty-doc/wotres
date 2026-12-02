# gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip
- **Objects:** 71
- **Updated:** 2026-12-02 11:12:27

## Objects

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/box_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BoxCompensationTooltip", 
    "BoxCompensationTooltipModel", 
    "BoxTooltip", 
    "BoxTooltipBase", 
    "BoxTooltipModel", 
    "ILootBoxSystemController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxesCountToGuaranteed", 
    "getEventName", 
    "setBoxCategory", 
    "setBoxesCountToGuaranteed", 
    "setEventName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BoxTooltipBase__boxCategory", 
    "_BoxTooltipBase__eventName", 
    "_BoxTooltipBase__lootBoxes", 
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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxesCountToGuaranteed", 
    "getEventName", 
    "setBoxCategory", 
    "setBoxesCountToGuaranteed", 
    "setEventName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltip - **INHERITS** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltip - **INHERITS** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)