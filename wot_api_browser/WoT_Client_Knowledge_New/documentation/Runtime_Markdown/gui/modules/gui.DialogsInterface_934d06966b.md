# gui.DialogsInterface

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.DialogsInterface
- **Objects:** 36
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.DialogsInterface

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/DialogsInterface.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ACCOUNT_KICK_REASONS", 
    "CheckBoxDialogMeta", 
    "DisconnectMeta", 
    "I18nConfirmDialogMeta", 
    "I18nInfoDialogMeta", 
    "Waiting", 
    "_DialogCallbackWrapper", 
    "absolute_import", 
    "decorators", 
    "events", 
    "g_eventBus", 
    "showDialog", 
    "showDisconnect", 
    "showI18nCheckBoxDialog", 
    "showI18nConfirmDialog", 
    "showI18nInfoDialog"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.ACCOUNT_KICK_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "BAN", 
    "BAN_RANGE", 
    "CLIENT_INACTIVE", 
    "CURFEW_BAN", 
    "DEMO_ACCOUNT_BOOTCAMP_FAILURE", 
    "DOSSIERS_UNAVAILABLE", 
    "LOGIN_TO_OTHER_GAME", 
    "NO_CONNECTION", 
    "PRIVATE_CHANNEL_IS_DISABLED", 
    "PRIVATE_CHANNEL_NAME_PROTECTION", 
    "SERVER_SHUT_DOWN", 
    "SESSION_TRACKER_KICK", 
    "SPAM_PROTECTION_DOSSIER", 
    "SPAM_PROTECTION_PDATA", 
    "SPAM_PROTECTION_SHOP", 
    "STEAM_LOGIN_NOT_ALLOWED", 
    "SYSTEM_FAILURE", 
    "UNAVAILABLE_PERIPHERY", 
    "UNKNOWN", 
    "VERSION_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.CheckBoxDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getButtonsSubmitCancel", 
    "getCheckBoxButtonLabel", 
    "getCheckBoxSelected", 
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.CheckBoxDialogMeta.getButtonsSubmitCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.CheckBoxDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.DialogsInterface.CheckBoxDialogMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.CheckBoxDialogMeta"
}

### gui.DialogsInterface.DisconnectMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCallbackWrapper", 
    "getMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nInfoDialogMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.DisconnectMeta.getCallbackWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.DisconnectMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.DialogsInterface.DisconnectMeta.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.DisconnectMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.I18nConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.I18nInfoDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.DialogsInterface.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

### gui.DialogsInterface.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.DialogsInterface.Waiting"
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface._DialogCallbackWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.DialogsInterface.showDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.showDisconnect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reason=, kickReasonType=0, expiryTime=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.showI18nCheckBoxDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.showI18nConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.DialogsInterface.showI18nInfoDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.DialogsInterface.ACCOUNT_KICK_REASONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.DialogsInterface._DialogCallbackWrapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.DialogsInterface.DisconnectMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nInfoDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.DisconnectMeta - **DECLARES_METHOD** -> gui.DialogsInterface.DisconnectMeta.getMessage (Runtime class dictionary)
- gui.DialogsInterface.DisconnectMeta - **DECLARES_METHOD** -> gui.DialogsInterface.DisconnectMeta.getCallbackWrapper (Runtime class dictionary)
- gui.DialogsInterface - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.DialogsInterface.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.cancelCallback (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.isOpened (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.rollback (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.show (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.isResumeLocked (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.snapshort (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.close (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.hide (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.resume (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.isSuspended (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.isVisible (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.suspend (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.getWaiting (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting.getWaitingView (Runtime class dictionary)
- gui.DialogsInterface.Waiting - **DECLARES_METHOD** -> gui.DialogsInterface.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.DialogsInterface.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.CheckBoxDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.DialogsInterface.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.DialogsInterface.CheckBoxDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxSelected (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.DialogsInterface.CheckBoxDialogMeta.getEventType (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.DialogsInterface.CheckBoxDialogMeta.getButtonsSubmitCancel (Runtime class dictionary)
- gui.DialogsInterface.CheckBoxDialogMeta - **DECLARES_METHOD** -> gui.DialogsInterface.CheckBoxDialogMeta.getCheckBoxButtonLabel (Runtime class dictionary)
- gui.DialogsInterface - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.DialogsInterface.I18nInfoDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)