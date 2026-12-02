# gui.impl.pub.notification_commands

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.pub.notification_commands
- **Objects:** 37
- **Updated:** 2026-12-02 11:14:15

## Objects

### gui.impl.pub.notification_commands

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/pub/notification_commands.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "EventNotificationCommand", 
    "LobbyNotificationWindow", 
    "NonPersistentEventNotificationCommand", 
    "NotificationCommand", 
    "NotificationEvent", 
    "SFWindow", 
    "WindowNotificationCommand", 
    "WindowStatus", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.EventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.EventNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.EventNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.EventNotificationCommand.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.EventNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.EventNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.EventNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.LobbyNotificationWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyNotificationWindow__appLoader", 
    "_LobbyNotificationWindow__initialParent", 
    "_getParent", 
    "load"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.LobbyNotificationWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.LobbyNotificationWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.LobbyNotificationWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.LobbyNotificationWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.NonPersistentEventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isPersistent"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.EventNotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "execute", 
    "fini", 
    "getWindow", 
    "init", 
    "isPersistent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.NotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.NotificationEvent.isEventSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.NotificationEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow._SFWindow__onViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

### gui.impl.pub.notification_commands.SFWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.isParamsEqual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.loadParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.setViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

### gui.impl.pub.notification_commands.SFWindow.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.SFWindow.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_commands.SFWindow"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### gui.impl.pub.notification_commands.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.pub.notification_commands.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.pub.notification_commands.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

## Relationships

- gui.impl.pub.notification_commands.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_commands.EventNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.EventNotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.EventNotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.EventNotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_commands.EventNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_commands.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.pub.notification_commands.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.impl.pub.notification_commands.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.impl.pub.notification_commands - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.pub.notification_commands.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_commands.NotificationEvent - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.impl.pub.notification_commands.NonPersistentEventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.EventNotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_commands.NotificationCommand - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_commands.NotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.NotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.NotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.NotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_commands.NotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.NotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_commands.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.WindowNotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_commands.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.notification_commands.SFWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow.load (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow._finalize (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow.setContent (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow.wait (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_PROPERTY** -> gui.impl.pub.notification_commands.SFWindow.loadParams (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_PROPERTY** -> gui.impl.pub.notification_commands.SFWindow.showingStatus (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow.getName (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_PROPERTY** -> gui.impl.pub.notification_commands.SFWindow.content (Runtime property descriptor)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_METHOD** -> gui.impl.pub.notification_commands.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.impl.pub.notification_commands.SFWindow - **DECLARES_PROPERTY** -> gui.impl.pub.notification_commands.SFWindow.windowStatus (Runtime property descriptor)