# gui.impl.lobby.clan_supply.clan_supply_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.impl.lobby.clan_supply.clan_supply_helpers
- **Objects:** 21
- **Updated:** 2026-12-02 11:11:02

## Objects

### gui.impl.lobby.clan_supply.clan_supply_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/clan_supply/clan_supply_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "INotificationWindowController", 
    "WindowNotificationCommand", 
    "dependency", 
    "showClanSupplyRewardWindow", 
    "showClanSupplyView", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand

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

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.clan_supply.clan_supply_helpers.showClanSupplyRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.clan_supply.clan_supply_helpers.showClanSupplyView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.clan_supply.clan_supply_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.clan_supply_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.lock (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.append (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand - **DECLARES_METHOD** -> gui.impl.lobby.clan_supply.clan_supply_helpers.WindowNotificationCommand.getWindow (Runtime class dictionary)