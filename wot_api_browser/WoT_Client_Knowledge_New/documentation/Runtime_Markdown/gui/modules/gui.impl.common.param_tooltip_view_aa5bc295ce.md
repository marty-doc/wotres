# gui.impl.common.param_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.param_tooltip_view
- **Objects:** 34
- **Updated:** 2026-12-02 11:06:11

## Objects

### gui.impl.common.param_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/param_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ParamTooltipModel", 
    "ParamTooltipView", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getResId", 
    "getType", 
    "setParams", 
    "setResId", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel.getResId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel.setResId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipView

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

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ParamTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.param_tooltip_view.ParamTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl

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

### gui.impl.common.param_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

### gui.impl.common.param_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

### gui.impl.common.param_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.common.param_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.common.param_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.param_tooltip_view.ViewSettings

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

### gui.impl.common.param_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.param_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.param_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.param_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.param_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.param_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.param_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.param_tooltip_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.param_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.param_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.param_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.common.param_tooltip_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.common.param_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.param_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.param_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.common.param_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.param_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.common.param_tooltip_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.param_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.common.param_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.param_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.common.param_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.common.param_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel.getResId (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel.getParams (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel.setResId (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel._initialize (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel.getType (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel.setParams (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipModel - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipModel.setType (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.common.param_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.common.param_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ViewImpl - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.common.param_tooltip_view.ParamTooltipView - **DECLARES_METHOD** -> gui.impl.common.param_tooltip_view.ParamTooltipView._onLoading (Runtime class dictionary)
- gui.impl.common.param_tooltip_view.ParamTooltipView - **DECLARES_PROPERTY** -> gui.impl.common.param_tooltip_view.ParamTooltipView.viewModel (Runtime property descriptor)