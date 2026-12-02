# messenger.gui.Scaleform.meta.ContactNoteManageViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.ContactNoteManageViewMeta
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/ContactNoteManageViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseManageContactViewMeta", 
    "ContactNoteManageViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta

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

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setInputTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setLabelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.checkText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, txt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setUserPropsS", 
    "sendData"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.as_setUserPropsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta - **INHERITS** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.sendData (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.as_setUserPropsS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta - **INHERITS** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setInputTextS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.checkText (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setLabelS (Runtime class dictionary)