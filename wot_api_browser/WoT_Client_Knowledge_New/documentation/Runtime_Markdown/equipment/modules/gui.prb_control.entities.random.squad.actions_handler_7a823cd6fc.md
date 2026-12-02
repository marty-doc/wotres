# gui.prb_control.entities.random.squad.actions_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.random.squad.actions_handler
- **Objects:** 33
- **Updated:** 2026-12-02 11:15:29

## Objects

### gui.prb_control.entities.random.squad.actions_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/random/squad/actions_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AsyncReturn", 
    "BalancedSquadActionsHandler", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "R", 
    "RandomSquadActionsHandler", 
    "SquadActionsHandler", 
    "g_currentVehicle", 
    "showPlatoonWarningDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isSquadHavePlayersInBattle", 
    "_validateUnitState"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### gui.prb_control.entities.random.squad.actions_handler.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.random.squad.actions_handler.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.random.squad.actions_handler.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._getTeamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._setCreatorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._showInviteSentMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.processInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.random.squad.actions_handler.showPlatoonWarningDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Logging and Diagnostics

### gui.prb_control.entities.random.squad.actions_handler.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.actions_handler.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.random.squad.actions_handler.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.processInvites (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._loadWindow (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.SquadActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.random.squad.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)