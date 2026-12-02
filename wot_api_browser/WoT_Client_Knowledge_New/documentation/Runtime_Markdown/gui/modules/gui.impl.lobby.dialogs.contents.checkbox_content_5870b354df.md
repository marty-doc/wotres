# gui.impl.lobby.dialogs.contents.checkbox_content

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.contents.checkbox_content
- **Objects:** 17
- **Updated:** 2026-12-02 11:11:46

## Objects

### gui.impl.lobby.dialogs.contents.checkbox_content

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/contents/checkbox_content.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CheckBoxDialogContent", 
    "CheckBoxModel", 
    "DialogContent", 
    "R", 
    "ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_CheckBoxDialogContent__onCheckBoxSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogContent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._CheckBoxDialogContent__onCheckBoxSelected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.button_common_model.ButtonCommonModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.DialogContent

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.dialogs.contents.checkbox_content.R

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

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings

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

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

### gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings"
}

## Relationships

- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.checkbox_content.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.DialogContent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel - **INHERITS** -> gui.impl.gen.view_models.ui_kit.button_common_model.ButtonCommonModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent - **INHERITS** -> gui.impl.pub.dialog_window.DialogContent (Runtime class __bases__)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.contents.checkbox_content.CheckBoxDialogContent._CheckBoxDialogContent__onCheckBoxSelected (Runtime class dictionary)