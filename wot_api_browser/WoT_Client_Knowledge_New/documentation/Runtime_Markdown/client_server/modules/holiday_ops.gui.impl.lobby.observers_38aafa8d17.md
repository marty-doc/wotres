# holiday_ops.gui.impl.lobby.observers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.observers
- **Objects:** 28
- **Updated:** 2026-12-02 11:19:24

## Objects

### holiday_ops.gui.impl.lobby.observers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/observers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseStateObserver", 
    "Event", 
    "HolidayOpsObjectStateObserver", 
    "HolidayOpsObserver", 
    "HolidayOpsState", 
    "absolute_import", 
    "getMainMenuName", 
    "typing", 
    "visitor"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState._switchCameraToTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.observers.HolidayOpsState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.observers.getMainMenuName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (stateID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.BaseStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers - **IMPORTS** -> frameworks_common.state_machine.visitor (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.observers.HolidayOpsObjectStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.observers - **IMPORTS** -> Event (Runtime module namespace reference)