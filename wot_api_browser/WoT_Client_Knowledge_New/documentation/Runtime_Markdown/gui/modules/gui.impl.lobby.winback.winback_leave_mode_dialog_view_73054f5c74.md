# gui.impl.lobby.winback.winback_leave_mode_dialog_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.winback.winback_leave_mode_dialog_view
- **Objects:** 24
- **Updated:** 2026-12-02 11:14:13

## Objects

### gui.impl.lobby.winback.winback_leave_mode_dialog_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/winback/winback_leave_mode_dialog_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DialogButtons", 
    "FullScreenDialogBaseView", 
    "R", 
    "ViewFlags", 
    "ViewSettings", 
    "WinbackLeaveModeDialogView", 
    "WinbackLeaveModeDialogViewModel", 
    "partial"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.R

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

**Additional Topics:** XML and Game Configuration

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings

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

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView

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
    "_getEvents", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "onClose", 
    "onLeaveMode"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel"
}

### gui.impl.lobby.winback.winback_leave_mode_dialog_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView._getEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView - **DECLARES_PROPERTY** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel - **DECLARES_METHOD** -> gui.impl.lobby.winback.winback_leave_mode_dialog_view.WinbackLeaveModeDialogViewModel._initialize (Runtime class dictionary)