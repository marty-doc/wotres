# resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:38

## Objects

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

resource_well/scripts/client/resource_well/gui/impl/lobby/feature/tooltips/progress_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ProgressTooltip", 
    "ProgressTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip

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

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getNeedShowDiff", 
    "getProgressDiff", 
    "setCurrentProgress", 
    "setNeedShowDiff", 
    "setProgressDiff"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.getNeedShowDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.getProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.setNeedShowDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.setProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.R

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

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl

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

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings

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

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

## Relationships

- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.clear (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.flags (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.proxy (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewSettings.model (Runtime property descriptor)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.setCurrentProgress (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.setNeedShowDiff (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel._initialize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.getProgressDiff (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.getNeedShowDiff (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.setProgressDiff (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltipModel.getCurrentProgress (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._finalize (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip - **DECLARES_METHOD** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip._onLoading (Runtime class dictionary)
- resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip - **DECLARES_PROPERTY** -> resource_well.gui.impl.lobby.feature.tooltips.progress_tooltip.ProgressTooltip.viewModel (Runtime property descriptor)