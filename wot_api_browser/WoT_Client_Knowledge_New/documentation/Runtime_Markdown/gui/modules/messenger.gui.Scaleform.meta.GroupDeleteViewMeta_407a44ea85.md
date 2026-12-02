# messenger.gui.Scaleform.meta.GroupDeleteViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.GroupDeleteViewMeta
- **Objects:** 7
- **Updated:** 2026-12-02 11:21:51

## Objects

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/GroupDeleteViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseContactView", 
    "GroupDeleteViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView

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

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getDefaultInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.GroupDeleteViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

## Relationships

- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.GroupDeleteViewMeta - **INHERITS** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView - **INHERITS** -> messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)