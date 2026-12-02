# gui.impl.lobby.premacc.dashboard.parent_control_info_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.premacc.dashboard.parent_control_info_popover
- **Objects:** 24
- **Updated:** 2026-12-02 11:13:10

## Objects

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/premacc/dashboard/parent_control_info_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IExternalLinksController", 
    "ParentControlInfoPopoverContent", 
    "ParentControlInfoPopoverModel", 
    "PopOverViewImpl", 
    "R", 
    "ViewSettings", 
    "_PARENT_CONTROL_HELP_URL", 
    "adisp_process", 
    "dependency"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ParentControlInfoPopoverContent__links", 
    "_ParentControlInfoPopoverContent__onLinkClicked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._ParentControlInfoPopoverContent__onLinkClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onLinkClicked"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl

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
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover._PARENT_CONTROL_HELP_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

parentControlHelpURL

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.dashboard.parent_control_info_popover.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

## Relationships

- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverModel._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent - **DECLARES_PROPERTY** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._ParentControlInfoPopoverContent__onLinkClicked (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.ParentControlInfoPopoverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.getURL (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.premacc.dashboard.parent_control_info_popover.IExternalLinksController.open (Runtime class dictionary)