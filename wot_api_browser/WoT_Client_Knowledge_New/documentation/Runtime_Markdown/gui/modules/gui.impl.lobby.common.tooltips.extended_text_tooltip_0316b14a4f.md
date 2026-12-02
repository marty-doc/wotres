# gui.impl.lobby.common.tooltips.extended_text_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.common.tooltips.extended_text_tooltip
- **Objects:** 33
- **Updated:** 2026-12-02 11:11:11

## Objects

### gui.impl.lobby.common.tooltips.extended_text_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ExtendedTextTooltip", 
    "ExtendedTextTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getStringifyKwargs", 
    "getText", 
    "setStringifyKwargs", 
    "setText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.getStringifyKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.setStringifyKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.setText (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.getText (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.getStringifyKwargs (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel.setStringifyKwargs (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ExtendedTextTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.common.tooltips.extended_text_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)