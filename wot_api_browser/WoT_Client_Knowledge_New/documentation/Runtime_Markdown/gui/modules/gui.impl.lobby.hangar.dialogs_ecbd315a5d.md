# gui.impl.lobby.hangar.dialogs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.dialogs
- **Objects:** 13
- **Updated:** 2026-12-02 11:12:07

## Objects

### gui.impl.lobby.hangar.dialogs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/dialogs/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "FullScreenParamDialogView", 
    "absolute_import", 
    "dialogs", 
    "showTypeParamConfirmDialog", 
    "vehicle_playlists", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.dialogs.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "VIEW_MODEL", 
    "_FullScreenParamDialogView__additionalData", 
    "_FullScreenParamDialogView__params", 
    "_FullScreenParamDialogView__type", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_actionHandler", 
    "_closeHandler", 
    "_finalize", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._actionHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._closeHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView"
}

### gui.impl.lobby.hangar.dialogs.showTypeParamConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.dialogs.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.dialogs.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.dialogs - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.impl.lobby.hangar.dialogs.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.hangar.dialogs - **IMPORTS** -> gui.impl.lobby.hangar.dialogs.vehicle_playlists (Runtime module namespace reference)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._closeHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._actionHandler (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.dialogs.FullScreenParamDialogView._getAdditionalData (Runtime class dictionary)