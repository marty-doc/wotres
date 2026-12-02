# messenger.gui.Scaleform.meta.BaseManageContactViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.BaseManageContactViewMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/BaseManageContactViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseContactView", 
    "BaseManageContactViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView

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

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView._getDefaultInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setInputTextS", 
    "as_setLabelS", 
    "checkText"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta.as_setInputTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta.as_setLabelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta.checkText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, txt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta - **INHERITS** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta.as_setInputTextS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta.checkText (Runtime class dictionary)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta.as_setLabelS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView - **INHERITS** -> messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)