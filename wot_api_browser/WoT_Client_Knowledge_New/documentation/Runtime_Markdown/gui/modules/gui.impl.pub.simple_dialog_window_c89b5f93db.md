# gui.impl.pub.simple_dialog_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.simple_dialog_window
- **Objects:** 38
- **Updated:** 2026-12-02 11:14:17

## Objects

### gui.impl.pub.simple_dialog_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/simple_dialog_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DialogContent", 
    "DialogFlags", 
    "DialogPresets", 
    "PureDialogWindow", 
    "R", 
    "SimpleDialogWindow", 
    "SimpleDialogWindowModel", 
    "ViewSettings", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogPresets

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "BUY_BATTLE_PASS", 
    "CUSTOMIZATION_INSTALL_BOUND", 
    "DEFAULT", 
    "ERROR", 
    "INFO", 
    "MAPS_BLACKLIST", 
    "QUIT_GAME", 
    "TROPHY_DEVICE_UPGRADE", 
    "WARNING", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.simple_dialog_window.DialogPresets._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.DialogPresets"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_addArgsOfModel", 
    "_addArgsOfString", 
    "_getResultData", 
    "addButton", 
    "setBackground", 
    "setFormattedTitle", 
    "setIcon", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backImg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.PureDialogWindow.setTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.PureDialogWindow"
}

### gui.impl.pub.simple_dialog_window.R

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

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "contentViewModel", 
    "setFormattedMessage", 
    "setMessage"
  ], 
  "bases": [
    "gui.impl.pub.pure_dialog_window.PureDialogWindow"
  ]
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindow"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindow"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindow"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getFormattedMessage", 
    "getIsMessageFmtArgsNamed", 
    "getMessage", 
    "getMessageArgs", 
    "getMessageFmtArgs", 
    "setFormattedMessage", 
    "setIsMessageFmtArgsNamed", 
    "setMessage", 
    "setMessageArgs", 
    "setMessageFmtArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getIsMessageFmtArgsNamed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageFmtArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setIsMessageFmtArgsNamed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageFmtArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel"
}

### gui.impl.pub.simple_dialog_window.ViewSettings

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

### gui.impl.pub.simple_dialog_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

### gui.impl.pub.simple_dialog_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.pub.simple_dialog_window.ViewSettings"
}

## Relationships

- gui.impl.pub.simple_dialog_window.SimpleDialogWindow - **INHERITS** -> gui.impl.pub.pure_dialog_window.PureDialogWindow (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindow.setFormattedMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setIsMessageFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setFormattedMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getIsMessageFmtArgsNamed (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageFmtArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getFormattedMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessage (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.setMessageArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel.getMessageFmtArgs (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.SimpleDialogWindowModel._initialize (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.DialogContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.DialogFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.DialogPresets - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.DialogPresets - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.simple_dialog_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.simple_dialog_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.simple_dialog_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.simple_dialog_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.simple_dialog_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.pub.simple_dialog_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.pub.simple_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.simple_dialog_window.PureDialogWindow.setIcon (Runtime class dictionary)