# gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta
- **Objects:** 11
- **Updated:** 2026-12-02 11:02:57

## Objects

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/meta/LoginQueueWindowMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "LoginQueueWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setCancelLabelS", 
    "as_setMessageS", 
    "as_setTitleS", 
    "as_showAutoLoginBtnS", 
    "onAutoLoginClick", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setCancelLabelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cancelLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_showAutoLoginBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onAutoLoginClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView - **INHERITS** -> gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onAutoLoginClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setCancelLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_showAutoLoginBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta.as_setMessageS (Runtime class dictionary)