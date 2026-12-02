# gui.prb_control.entities.event.squad.actions_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.event.squad.actions_handler
- **Objects:** 22
- **Updated:** 2026-12-02 11:15:23

## Objects

### gui.prb_control.entities.event.squad.actions_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/event/squad/actions_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EventBattleSquadActionsHandler", 
    "SquadActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.EventBattleSquadActionsHandler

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

**Additional Topics:** Events and Handlers, Battle Logic, Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler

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

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._getTeamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._setCreatorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._showInviteSentMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.processInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.processInvites (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._loadWindow (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.actions_handler.SquadActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.actions_handler.EventBattleSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)