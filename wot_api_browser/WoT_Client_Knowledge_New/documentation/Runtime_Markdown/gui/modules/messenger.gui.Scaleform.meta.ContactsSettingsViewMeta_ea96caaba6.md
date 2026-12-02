# messenger.gui.Scaleform.meta.ContactsSettingsViewMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.ContactsSettingsViewMeta
- **Objects:** 10
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/ContactsSettingsViewMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseContactView", 
    "ContactsSettingsViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView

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

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getDefaultInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "messagesNotFromContacts", 
    "showOfflineUsers", 
    "showOthers"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.messagesNotFromContacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOfflineUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOthers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta - **INHERITS** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOthers (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOfflineUsers (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.messagesNotFromContacts (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView - **INHERITS** -> messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)