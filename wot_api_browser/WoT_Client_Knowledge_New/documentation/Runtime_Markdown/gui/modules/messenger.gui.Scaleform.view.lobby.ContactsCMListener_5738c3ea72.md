# messenger.gui.Scaleform.view.lobby.ContactsCMListener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.ContactsCMListener
- **Objects:** 15
- **Updated:** 2026-12-02 11:21:52

## Objects

### messenger.gui.Scaleform.view.lobby.ContactsCMListener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/ContactsCMListener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ContactsCMListener", 
    "EVENT_BUS_SCOPE", 
    "EventSystemEntity", 
    "absolute_import", 
    "events"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onCreateContactNote", 
    "_onEditContactNote", 
    "_onEditGroup", 
    "_onRemoveGroup", 
    "startListenContextMenu", 
    "stopListenContextMenu"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onCreateContactNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditContactNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onRemoveGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.startListenContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.stopListenContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addListener", 
    "addRestriction", 
    "fireEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity - **INHERITS** -> gui.Scaleform.framework.entities.DisposableEntity.DisposableEntity (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addListener (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.addRestriction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.fireEvent (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.EventSystemEntity.removeListener (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **INHERITS** -> gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onCreateContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditContactNote (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onEditGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.stopListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener.startListenContextMenu (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ContactsCMListener.ContactsCMListener._onRemoveGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ContactsCMListener - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)