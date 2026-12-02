# comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip
- **Objects:** 31
- **Updated:** 2026-12-02 10:58:23

## Objects

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/tooltips/sixth_rank_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "R", 
    "SixthRankTooltip", 
    "SixthRankTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "comp7_model_helpers"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.R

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

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getTopPercentage", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel.getTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel.setTopPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip - **IMPORTS** -> comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.SixthRankTooltipModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl - **DECLARES_METHOD** -> comp7.gui.impl.lobby.tooltips.sixth_rank_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)