# gui.impl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl
- **Objects:** 35
- **Updated:** 2026-12-02 11:06:01

## Objects

### gui.impl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "IFullscreenManager", 
    "IGameStateTracker", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "absolute_import", 
    "auxiliary", 
    "backport", 
    "battle", 
    "common", 
    "dialogs", 
    "gen", 
    "getGuiImplConfig", 
    "gui_decorators", 
    "gui_factories", 
    "gui_loader", 
    "lobby", 
    "optimization_manager", 
    "pub", 
    "typing", 
    "utils", 
    "wrappers"
  ]
}

**Additional Topics:** User Interface

### gui.impl.IFullscreenManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.IFullscreenManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IFullscreenManager"
}

**Additional Topics:** User Interface

### gui.impl.IFullscreenManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IFullscreenManager"
}

**Additional Topics:** User Interface

### gui.impl.IFullscreenManager.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IFullscreenManager"
}

**Additional Topics:** User Interface

### gui.impl.IGameStateTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "addController", 
    "onAccountShowGUI", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.impl.IGameStateTracker.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IGameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.impl.IGameStateTracker.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IGameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.impl.IGameStateTracker.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IGameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.impl.IGuiLoader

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

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration

### gui.impl.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Platform and System Integration

### gui.impl.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.impl.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics

### gui.impl.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Platform and System Integration

### gui.impl.INotificationWindowController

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

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Social Features and Communication

### gui.impl.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.impl.getGuiImplConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.impl - **IMPORTS** -> gui.impl.wrappers (Runtime module namespace reference)
- gui.impl.IGameStateTracker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.IGameStateTracker - **DECLARES_METHOD** -> gui.impl.IGameStateTracker.removeController (Runtime class dictionary)
- gui.impl.IGameStateTracker - **DECLARES_METHOD** -> gui.impl.IGameStateTracker.addController (Runtime class dictionary)
- gui.impl.IGameStateTracker - **DECLARES_METHOD** -> gui.impl.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.impl.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.lock (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.clear (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.append (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_PROPERTY** -> gui.impl.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.INotificationWindowController - **DECLARES_METHOD** -> gui.impl.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl - **IMPORTS** -> gui.impl.gui_loader (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.pub (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.optimization_manager (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.IFullscreenManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.IFullscreenManager - **DECLARES_METHOD** -> gui.impl.IFullscreenManager.fini (Runtime class dictionary)
- gui.impl.IFullscreenManager - **DECLARES_METHOD** -> gui.impl.IFullscreenManager.setEnabled (Runtime class dictionary)
- gui.impl.IFullscreenManager - **DECLARES_METHOD** -> gui.impl.IFullscreenManager.init (Runtime class dictionary)
- gui.impl - **IMPORTS** -> gui.impl.battle (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.gen (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.lobby (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.utils (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.gui_factories (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.dialogs (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.auxiliary (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> gui.impl.common (Runtime module namespace reference)
- gui.impl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_METHOD** -> gui.impl.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.IGuiLoader - **DECLARES_METHOD** -> gui.impl.IGuiLoader.init (Runtime class dictionary)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl - **IMPORTS** -> gui.impl.gui_decorators (Runtime module namespace reference)