# holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog
- **Objects:** 28
- **Updated:** 2026-12-02 11:19:13

## Objects

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/challenge/discount_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DialogButtons", 
    "DiscountDialogModel", 
    "DiscountDialogView", 
    "FullScreenDialogBaseView", 
    "R", 
    "ViewSettings", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DialogButtons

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getDiscountInPercent", 
    "getVehicleInfoType", 
    "onAccept", 
    "onCancel", 
    "setDiscountInPercent", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getDiscountInPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getVehicleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.setDiscountInPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.vehicleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onAccept", 
    "_onCancel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, discountValue, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView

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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.R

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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings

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

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

### holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings"
}

## Relationships

- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getVehicleInfoType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.setDiscountInPercent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.getDiscountInPercent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.challenge.discount_dialog.DiscountDialogModel.vehicleInfo (Runtime property descriptor)