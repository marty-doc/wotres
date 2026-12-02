# gui.game_control.state_tracker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.state_tracker
- **Objects:** 35
- **Updated:** 2026-12-02 11:05:32

## Objects

### gui.game_control.state_tracker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/state_tracker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GameStateTracker", 
    "IGameController", 
    "IGameStateTracker", 
    "_logger", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "logging", 
    "operator", 
    "print_function", 
    "safeForEach"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_invoke", 
    "addController", 
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting", 
    "removeController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameStateTracker"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** Client-Server Communication, User Interface, Replays and Battle Recording, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** Client-Server Communication, User Interface, Replays and Battle Recording, Vehicle Physics and Movement

### gui.game_control.state_tracker.GameStateTracker.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.GameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Replays and Battle Recording

### gui.game_control.state_tracker.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Replays and Battle Recording

### gui.game_control.state_tracker.IGameStateTracker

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

### gui.game_control.state_tracker.IGameStateTracker.addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameStateTracker.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameStateTracker"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker.IGameStateTracker.removeController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.state_tracker.IGameStateTracker"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### gui.game_control.state_tracker._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicle Physics and Movement

### gui.game_control.state_tracker.safeForEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

## Relationships

- gui.game_control.state_tracker.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.fini (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.init (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onConnected (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onServerReplayExiting (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onDisconnected (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onServerReplayEntering (Runtime class dictionary)
- gui.game_control.state_tracker.IGameController - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameController.onLobbyInited (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **INHERITS** -> skeletons.gui.game_control.IGameStateTracker (Runtime class __bases__)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.fini (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onServerReplayExiting (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onDisconnected (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onConnected (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onServerReplayEntering (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onLobbyInited (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.removeController (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onLobbyStarted (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker._invoke (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.init (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.addController (Runtime class dictionary)
- gui.game_control.state_tracker.GameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.GameStateTracker.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.state_tracker - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.state_tracker.IGameStateTracker - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.state_tracker.IGameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameStateTracker.removeController (Runtime class dictionary)
- gui.game_control.state_tracker.IGameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameStateTracker.addController (Runtime class dictionary)
- gui.game_control.state_tracker.IGameStateTracker - **DECLARES_METHOD** -> gui.game_control.state_tracker.IGameStateTracker.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.state_tracker - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.state_tracker - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.game_control.state_tracker - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)