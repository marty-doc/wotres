# gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip
- **Objects:** 31
- **Updated:** 2026-12-02 11:11:36

## Objects

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tooltips/retire_undertrained_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "R", 
    "RetireUndertrainedTooltip", 
    "RetireUndertrainedTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getHasUndertrainedCrewMembers", 
    "setHasUndertrainedCrewMembers"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel.getHasUndertrainedCrewMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel.setHasUndertrainedCrewMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel.getHasUndertrainedCrewMembers (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel.setHasUndertrainedCrewMembers (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.retire_undertrained_tooltip.RetireUndertrainedTooltip.viewModel (Runtime property descriptor)