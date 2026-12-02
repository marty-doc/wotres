# gui.impl.pub.pure_dialog_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.pure_dialog_window
- **Objects:** 34
- **Updated:** 2026-12-02 11:14:16

## Objects

### gui.impl.pub.pure_dialog_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/pure_dialog_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DialogFlags", 
    "DialogPresets", 
    "DialogWindow", 
    "PureDialogWindow", 
    "R", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.pub.pure_dialog_window.DialogFlags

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

### gui.impl.pub.pure_dialog_window.DialogPresets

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

### gui.impl.pub.pure_dialog_window.DialogPresets._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogPresets"
}

### gui.impl.pub.pure_dialog_window.DialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.pub.pure_dialog_window.DialogWindow._addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._removeAllButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setAnimationHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setIconHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow._setShowSoundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.bottomContentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.DialogWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.DialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow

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

### gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arrModel, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, backImg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setFormattedTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.PureDialogWindow.setTitle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.pure_dialog_window.PureDialogWindow"
}

### gui.impl.pub.pure_dialog_window.R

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

## Relationships

- gui.impl.pub.pure_dialog_window.DialogWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.pure_dialog_window.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.pure_dialog_window.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow.wait (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.pub.pure_dialog_window.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.DialogPresets - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.DialogPresets - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.DialogPresets._initialize (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.pure_dialog_window.DialogFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfModel (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow._addArgsOfString (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow.setTitle (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow._getResultData (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow.setFormattedTitle (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow.addButton (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow.setBackground (Runtime class dictionary)
- gui.impl.pub.pure_dialog_window.PureDialogWindow - **DECLARES_METHOD** -> gui.impl.pub.pure_dialog_window.PureDialogWindow.setIcon (Runtime class dictionary)