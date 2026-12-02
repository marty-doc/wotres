# gui.shared.lock_overlays

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.lock_overlays
- **Objects:** 15
- **Updated:** 2026-12-02 11:17:05

## Objects

### gui.shared.lock_overlays

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/lock_overlays.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "INotificationWindowController", 
    "absolute_import", 
    "dependency", 
    "lockNotificationManager"
  ]
}

**Additional Topics:** User Interface

### gui.shared.lock_overlays.INotificationWindowController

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

### gui.shared.lock_overlays.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Matchmaker and Matchmaking, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.lock_overlays.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Social Features and Communication

### gui.shared.lock_overlays.lockNotificationManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.shared.lock_overlays - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.lock_overlays.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.lock (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.clear (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_PROPERTY** -> gui.shared.lock_overlays.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.unlock (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.append (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_PROPERTY** -> gui.shared.lock_overlays.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.shared.lock_overlays.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.lock_overlays.INotificationWindowController.hasWindow (Runtime class dictionary)