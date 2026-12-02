# holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip
- **Objects:** 33
- **Updated:** 2026-12-02 11:19:35

## Objects

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/random_resource_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HoRandomResourceTooltipModel", 
    "R", 
    "RandomResourceTooltip", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsShownFromStore", 
    "getResourceValue", 
    "setIsShownFromStore", 
    "setResourceValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.getIsShownFromStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Store and Purchases

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.getResourceValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.setIsShownFromStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, Store and Purchases

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.setResourceValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceValue, isShownFromStore)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.setIsShownFromStore (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.getIsShownFromStore (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.getResourceValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.HoRandomResourceTooltipModel.setResourceValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.random_resource_tooltip.RandomResourceTooltip.viewModel (Runtime property descriptor)