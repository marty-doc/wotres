# messenger.gui.Scaleform.view.lobby.BaseContactView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.BaseContactView
- **Objects:** 14
- **Updated:** 2026-12-02 11:21:51

## Objects

### messenger.gui.Scaleform.view.lobby.BaseContactView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/BaseContactView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseContactView", 
    "BaseContactViewMeta", 
    "LOG_ERROR", 
    "absolute_import"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultInitData", 
    "_getInitDataObject", 
    "_populate", 
    "onCancel"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView._getDefaultInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_closeViewS", 
    "as_setInitDataS", 
    "as_setOkBtnEnabledS", 
    "as_updateS", 
    "onCancel", 
    "onOk"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_closeViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_setOkBtnEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.onOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.BaseContactView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_closeViewS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_setInitDataS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_setOkBtnEnabledS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.onOk (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactViewMeta.as_updateS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView - **INHERITS** -> messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView._getDefaultInitData (Runtime class dictionary)