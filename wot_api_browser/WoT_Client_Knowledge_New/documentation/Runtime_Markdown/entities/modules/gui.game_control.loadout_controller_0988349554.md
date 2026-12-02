# gui.game_control.loadout_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.loadout_controller
- **Objects:** 19
- **Updated:** 2026-12-02 11:05:23

## Objects

### gui.game_control.loadout_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/loadout_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Event", 
    "EventManager", 
    "ILoadoutController", 
    "LoadoutController", 
    "absolute_import", 
    "await_callback", 
    "updateInteractor", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.loadout_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.loadout_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.loadout_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.loadout_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.loadout_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.loadout_controller.ILoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.ILoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.ILoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.ILoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.loadout_controller.ILoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.ILoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.ILoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.LoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clearInteractor", 
    "fini", 
    "interactor", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.ILoadoutController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.LoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.LoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.LoadoutController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.LoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.LoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.loadout_controller.LoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.LoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.loadout_controller.LoadoutController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.loadout_controller.updateInteractor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.loadout_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.loadout_controller.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.loadout_controller.ILoadoutController - **DECLARES_PROPERTY** -> gui.game_control.loadout_controller.ILoadoutController.interactor (Runtime property descriptor)
- gui.game_control.loadout_controller.ILoadoutController - **DECLARES_METHOD** -> gui.game_control.loadout_controller.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.ILoadoutController - **DECLARES_METHOD** -> gui.game_control.loadout_controller.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.LoadoutController - **INHERITS** -> skeletons.gui.game_control.ILoadoutController (Runtime class __bases__)
- gui.game_control.loadout_controller.LoadoutController - **DECLARES_METHOD** -> gui.game_control.loadout_controller.LoadoutController.fini (Runtime class dictionary)
- gui.game_control.loadout_controller.LoadoutController - **DECLARES_PROPERTY** -> gui.game_control.loadout_controller.LoadoutController.interactor (Runtime property descriptor)
- gui.game_control.loadout_controller.LoadoutController - **DECLARES_METHOD** -> gui.game_control.loadout_controller.LoadoutController.setInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.LoadoutController - **DECLARES_METHOD** -> gui.game_control.loadout_controller.LoadoutController.clearInteractor (Runtime class dictionary)
- gui.game_control.loadout_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.loadout_controller.EventManager - **DECLARES_PROPERTY** -> gui.game_control.loadout_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.loadout_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.loadout_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.loadout_controller.EventManager - **DECLARES_METHOD** -> gui.game_control.loadout_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.loadout_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.game_control.loadout_controller.Event - **DECLARES_METHOD** -> gui.game_control.loadout_controller.Event.clear (Runtime class dictionary)