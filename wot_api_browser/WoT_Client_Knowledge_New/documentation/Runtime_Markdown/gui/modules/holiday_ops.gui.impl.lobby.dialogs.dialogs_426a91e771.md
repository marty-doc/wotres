# holiday_ops.gui.impl.lobby.dialogs.dialogs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.dialogs.dialogs
- **Objects:** 40
- **Updated:** 2026-12-02 11:19:13

## Objects

### holiday_ops.gui.impl.lobby.dialogs.dialogs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/dialogs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AsyncReturn", 
    "DiscountDialogView", 
    "FullScreenDialogWindowWrapper", 
    "NameChangeDialog", 
    "ResourcesConvertDialogView", 
    "WindowLayer", 
    "absolute_import", 
    "dialogs", 
    "showBuyDialog", 
    "showDiscountDialog", 
    "showFullscreenConfirmDialog", 
    "showHangarNameChangeConfirmDialog", 
    "showResourcesConvertDialog", 
    "showSimple", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView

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

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, discountValue, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_NameChangeDialog__descriptionId", 
    "_NameChangeDialog__hasChanges", 
    "_NameChangeDialog__onAccept", 
    "_NameChangeDialog__onCancel", 
    "_NameChangeDialog__titleId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog"
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ResourcesConvertDialogView__fromResourceType", 
    "_ResourcesConvertDialogView__hoController", 
    "_ResourcesConvertDialogView__onBalanceUpdated", 
    "_ResourcesConvertDialogView__onWalletChanged", 
    "_ResourcesConvertDialogView__updateBalance", 
    "_ResourcesConvertDialogView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onAccept", 
    "_onCancel", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromResourceType, fromValue, toResourceType, toValue, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.dialogs.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showBuyDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showDiscountDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showFullscreenConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showHangarNameChangeConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showResourcesConvertDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.showSimple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.dialogs.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._NameChangeDialog__onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.NameChangeDialog._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.ResourcesConvertDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.dialogs.DiscountDialogView._onCancel (Runtime class dictionary)