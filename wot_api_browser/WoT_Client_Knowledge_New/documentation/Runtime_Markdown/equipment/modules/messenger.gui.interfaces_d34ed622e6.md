# messenger.gui.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.gui.interfaces
- **Objects:** 53
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.gui.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FILL_COLORS", 
    "IBattleChannelView", 
    "IChannelController", 
    "IControllerFactory", 
    "IControllersCollection", 
    "IEntityController", 
    "IGUIEntry", 
    "IGUIEntryDecorator", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.FILL_COLORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BLACK", 
    "BROWN", 
    "GREEN", 
    "RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IBattleChannelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addController", 
    "addMessage", 
    "removeController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Social Features and Communication

### messenger.gui.interfaces.IBattleChannelView.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IBattleChannelView"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Social Features and Communication

### messenger.gui.interfaces.IBattleChannelView.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IBattleChannelView"
}

**Additional Topics:** User Interface, Battle Logic, Social Features and Communication

### messenger.gui.interfaces.IBattleChannelView.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IBattleChannelView"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Social Features and Communication

### messenger.gui.interfaces.IChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "activate", 
    "addCommand", 
    "addMessage", 
    "canSendMessage", 
    "deactivate", 
    "exit", 
    "getChannel", 
    "getHistory", 
    "hasUnreadMessages", 
    "hasUntrustedMembers", 
    "isEnabled", 
    "isJoined", 
    "join", 
    "removeMembersDP", 
    "sendCommand", 
    "sendMessage", 
    "setHistory", 
    "setMembersDP"
  ], 
  "bases": [
    "messenger.gui.interfaces.IEntityController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.hasUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.hasUntrustedMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.removeMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IChannelController.setMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IChannelController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllerFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "factory", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllerFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllerFactory"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllerFactory.factory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllerFactory"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllerFactory.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllerFactory"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllersCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getControllerByCriteria", 
    "getControllersIterator", 
    "hasController", 
    "removeControllers"
  ], 
  "bases": [
    "messenger.gui.interfaces.IControllerFactory"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllersCollection.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllersCollection"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllersCollection.getControllerByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllersCollection"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllersCollection.getControllersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllersCollection"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllersCollection.hasController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllersCollection"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IControllersCollection.removeControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IControllersCollection"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### messenger.gui.interfaces.IEntityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "removeView", 
    "setView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Social Features and Communication

### messenger.gui.interfaces.IEntityController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IEntityController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Social Features and Communication

### messenger.gui.interfaces.IEntityController.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IEntityController"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Social Features and Communication

### messenger.gui.interfaces.IEntityController.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IEntityController"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.gui.interfaces.IGUIEntryDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getEntry", 
    "setEntry", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.interfaces.IGUIEntryDecorator.getEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntryDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.interfaces.IGUIEntryDecorator.setEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntryDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.gui.interfaces.IGUIEntryDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.interfaces.IGUIEntryDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

## Relationships

- messenger.gui.interfaces.IControllerFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllerFactory.init (Runtime class dictionary)
- messenger.gui.interfaces.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllerFactory.clear (Runtime class dictionary)
- messenger.gui.interfaces.IControllerFactory - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllerFactory.factory (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.invoke (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_PROPERTY** -> messenger.gui.interfaces.IGUIEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.clear (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.show (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.isFocused (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.init (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.handleKey (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntry - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntry.close (Runtime class dictionary)
- messenger.gui.interfaces.IBattleChannelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IBattleChannelView - **DECLARES_METHOD** -> messenger.gui.interfaces.IBattleChannelView.removeController (Runtime class dictionary)
- messenger.gui.interfaces.IBattleChannelView - **DECLARES_METHOD** -> messenger.gui.interfaces.IBattleChannelView.addMessage (Runtime class dictionary)
- messenger.gui.interfaces.IBattleChannelView - **DECLARES_METHOD** -> messenger.gui.interfaces.IBattleChannelView.addController (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntryDecorator - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.interfaces.IGUIEntryDecorator - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntryDecorator.setEntry (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntryDecorator - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntryDecorator.getEntry (Runtime class dictionary)
- messenger.gui.interfaces.IGUIEntryDecorator - **DECLARES_METHOD** -> messenger.gui.interfaces.IGUIEntryDecorator.switch (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **INHERITS** -> messenger.gui.interfaces.IEntityController (Runtime class __bases__)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.activate (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.hasUntrustedMembers (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.getChannel (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.setHistory (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.setMembersDP (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.addMessage (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.isJoined (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.removeMembersDP (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.join (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.deactivate (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.addCommand (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.getHistory (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.sendMessage (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.exit (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.hasUnreadMessages (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.isEnabled (Runtime class dictionary)
- messenger.gui.interfaces.IChannelController - **DECLARES_METHOD** -> messenger.gui.interfaces.IChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.interfaces.FILL_COLORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IControllersCollection - **INHERITS** -> messenger.gui.interfaces.IControllerFactory (Runtime class __bases__)
- messenger.gui.interfaces.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllersCollection.removeControllers (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllersCollection.getControllerByCriteria (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllersCollection.getController (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllersCollection.getControllersIterator (Runtime class dictionary)
- messenger.gui.interfaces.IControllersCollection - **DECLARES_METHOD** -> messenger.gui.interfaces.IControllersCollection.hasController (Runtime class dictionary)
- messenger.gui.interfaces.IEntityController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.interfaces.IEntityController - **DECLARES_METHOD** -> messenger.gui.interfaces.IEntityController.removeView (Runtime class dictionary)
- messenger.gui.interfaces.IEntityController - **DECLARES_METHOD** -> messenger.gui.interfaces.IEntityController.clear (Runtime class dictionary)
- messenger.gui.interfaces.IEntityController - **DECLARES_METHOD** -> messenger.gui.interfaces.IEntityController.setView (Runtime class dictionary)