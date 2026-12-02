# gui.prb_control.entities.stronghold.unit.actions_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.entities.stronghold.unit.actions_handler
- **Objects:** 19
- **Updated:** 2026-12-02 11:15:33

## Objects

### gui.prb_control.entities.stronghold.unit.actions_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/stronghold/unit/actions_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleQueueUnitCtx", 
    "StopPlayersMatchingBaseExternalUnitCtx", 
    "StrongholdActionsHandler", 
    "UnitActionsHandler", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleQueueUnitCtx__isActionStartBattle", 
    "getDemoArenaTypeID", 
    "getGamePlayMask", 
    "getRequestType", 
    "mmData", 
    "selectVehInvID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "_sendBattleQueueRequest", 
    "exitFromPlayersMatchingMode", 
    "exitFromQueue", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._canDoAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._sendBattleQueueRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromPlayersMatchingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_canDoAutoSearch", 
    "execute", 
    "executeFini", 
    "executeInit"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler._canDoAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.actions_handler.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.stronghold.unit.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler._sendBattleQueueRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.StrongholdActionsHandler.exitFromPlayersMatchingMode (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.actions_handler.StopPlayersMatchingBaseExternalUnitCtx.getRequestType (Runtime class dictionary)