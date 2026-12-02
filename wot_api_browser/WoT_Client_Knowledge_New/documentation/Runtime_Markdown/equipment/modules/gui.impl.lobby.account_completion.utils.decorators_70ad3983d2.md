# gui.impl.lobby.account_completion.utils.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_completion.utils.decorators
- **Objects:** 11
- **Updated:** 2026-12-02 11:10:20

## Objects

### gui.impl.lobby.account_completion.utils.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_completion/utils/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IOverlayController", 
    "_WAITING_DELAY", 
    "delay", 
    "dependency", 
    "waitShowOverlay", 
    "wg_async", 
    "wg_await", 
    "wraps"
  ]
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_completion.utils.decorators.IOverlayController"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController.setOverlayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.decorators.IOverlayController"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.IOverlayController.waitShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.account_completion.utils.decorators.IOverlayController"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators._WAITING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.account_completion.utils.decorators.delay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Timers and Scheduling

### gui.impl.lobby.account_completion.utils.decorators.waitShowOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.lobby.account_completion.utils.decorators.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model

## Relationships

- gui.impl.lobby.account_completion.utils.decorators.IOverlayController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_completion.utils.decorators.IOverlayController - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.decorators.IOverlayController.waitShow (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.decorators.IOverlayController - **DECLARES_METHOD** -> gui.impl.lobby.account_completion.utils.decorators.IOverlayController.setOverlayState (Runtime class dictionary)
- gui.impl.lobby.account_completion.utils.decorators.IOverlayController - **DECLARES_PROPERTY** -> gui.impl.lobby.account_completion.utils.decorators.IOverlayController.isActive (Runtime property descriptor)
- gui.impl.lobby.account_completion.utils.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)