# story_mode.gui.impl.lobby.mission_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.mission_tooltip
- **Objects:** 37
- **Updated:** 2026-12-02 11:22:58

## Objects

### story_mode.gui.impl.lobby.mission_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/mission_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LOG_ERROR", 
    "MissionSelectionTooltipModel", 
    "MissionTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getVehicleDescription", 
    "getVehicleIcon", 
    "getVehicleName", 
    "setVehicleDescription", 
    "setVehicleIcon", 
    "setVehicleName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

## Relationships

- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_tooltip.MissionTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_tooltip.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleIcon (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleIcon (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.setVehicleName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_tooltip.MissionSelectionTooltipModel.getVehicleDescription (Runtime class dictionary)