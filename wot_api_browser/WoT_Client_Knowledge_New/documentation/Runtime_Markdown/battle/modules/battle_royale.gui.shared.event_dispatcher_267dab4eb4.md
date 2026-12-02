# battle_royale.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.shared.event_dispatcher
- **Objects:** 38
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IGuiLoader", 
    "INotificationWindowController", 
    "WindowNotificationCommand", 
    "absolute_import", 
    "dependency", 
    "showAwardsView", 
    "showBattleRoyalePrimeTime", 
    "showBattleRoyaleResults", 
    "showHangar", 
    "showHangarVehicleConfigurator", 
    "showInfoPage", 
    "showProgressionView"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Social Features and Communication

### battle_royale.gui.shared.event_dispatcher.showAwardsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.shared.event_dispatcher.showBattleRoyalePrimeTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.showBattleRoyaleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### battle_royale.gui.shared.event_dispatcher.showHangarVehicleConfigurator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.showInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### battle_royale.gui.shared.event_dispatcher.showProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (activeTab=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

## Relationships

- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> battle_royale.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)