# messenger.gui.Scaleform.meta.ContactsListPopoverMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.meta.ContactsListPopoverMeta
- **Objects:** 13
- **Updated:** 2026-12-02 11:21:50

## Objects

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/meta/ContactsListPopoverMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ContactsListPopoverMeta", 
    "SmartPopOverView"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "addToFriends", 
    "addToIgnored", 
    "as_createContactNoteS", 
    "as_editContactNoteS", 
    "as_editGroupS", 
    "as_removeGroupS", 
    "as_setInitInfoS", 
    "changeGroup", 
    "copyIntoGroup", 
    "isEnabledInRoaming"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_createContactNoteS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editContactNoteS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userName, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editGroupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_removeGroupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_setInitInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.changeGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbId, contactName, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.copyIntoGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contactDbId, groupData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.isEnabledInRoaming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.gui.Scaleform.meta.ContactsListPopoverMeta.SmartPopOverView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.SmartPopOverView - **INHERITS** -> gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.copyIntoGroup (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_setInitInfoS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_removeGroupS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.changeGroup (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_createContactNoteS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToIgnored (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.addToFriends (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.isEnabledInRoaming (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.meta.ContactsListPopoverMeta.ContactsListPopoverMeta.as_editContactNoteS (Runtime class dictionary)