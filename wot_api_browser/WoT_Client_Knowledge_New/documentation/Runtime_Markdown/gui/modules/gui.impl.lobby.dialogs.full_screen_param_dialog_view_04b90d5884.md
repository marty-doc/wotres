# gui.impl.lobby.dialogs.full_screen_param_dialog_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.dialogs.full_screen_param_dialog_view
- **Objects:** 30
- **Updated:** 2026-12-02 11:11:48

## Objects

### gui.impl.lobby.dialogs.full_screen_param_dialog_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/dialogs/full_screen_param_dialog_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DialogButtons", 
    "DialogTemplateParamViewModel", 
    "FullScreenDialogBaseView", 
    "FullScreenParamDialogView", 
    "ViewSettings", 
    "_logger", 
    "logging"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogButtons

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

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getParams", 
    "getType", 
    "onAction", 
    "onClose", 
    "setParams", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView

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

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView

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

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._actionHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._closeHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings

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

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings"
}

### gui.impl.lobby.dialogs.full_screen_param_dialog_view._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Relationships

- gui.impl.lobby.dialogs.full_screen_param_dialog_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setParams (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.DialogTemplateParamViewModel.setType (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._closeHandler (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._finalize (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._onLoading (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_PROPERTY** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView.viewModel (Runtime property descriptor)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._actionHandler (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView - **DECLARES_METHOD** -> gui.impl.lobby.dialogs.full_screen_param_dialog_view.FullScreenParamDialogView._getAdditionalData (Runtime class dictionary)