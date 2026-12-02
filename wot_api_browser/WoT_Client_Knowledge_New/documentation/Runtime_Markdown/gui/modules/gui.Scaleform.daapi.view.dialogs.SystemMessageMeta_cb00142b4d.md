# gui.Scaleform.daapi.view.dialogs.SystemMessageMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.SystemMessageMeta
- **Objects:** 22
- **Updated:** 2026-12-02 11:00:59

## Objects

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IDialogMeta", 
    "R", 
    "SESSION_CONTROL_TYPE", 
    "SessionControlAuxData", 
    "SoftException", 
    "SystemMessageMeta", 
    "absolute_import", 
    "backport", 
    "events", 
    "namedtuple"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.R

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

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SESSION_CONTROL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AOGAS", 
    "KOREA_PARENTAL_CONTROL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SessionControlAuxData(type, timeoutMS)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "timeoutMS", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SessionControlAuxData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SessionControlAuxData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.timeoutMS

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "cleanUp", 
    "getCancelLabel", 
    "getEventType", 
    "getMessageObject", 
    "getSettings", 
    "getTitle", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getCancelLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getMessageObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.timeoutMS (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SessionControlAuxData.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getMessageObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getCancelLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.cleanUp (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SystemMessageMeta.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SESSION_CONTROL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.IDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.SystemMessageMeta.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)