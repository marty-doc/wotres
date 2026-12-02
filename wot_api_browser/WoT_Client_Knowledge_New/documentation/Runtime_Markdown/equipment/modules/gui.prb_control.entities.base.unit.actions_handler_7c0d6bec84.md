# gui.prb_control.entities.base.unit.actions_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.actions_handler
- **Objects:** 36
- **Updated:** 2026-12-02 11:15:14

## Objects

### gui.prb_control.entities.base.unit.actions_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/actions_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AbstractActionsHandler", 
    "AutoSearchUnitCtx", 
    "BattleQueueUnitCtx", 
    "DialogsInterface", 
    "FUNCTIONAL_FLAG", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "UnitActionsHandler", 
    "await_callback", 
    "checkVehicleAmmoFull", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "rally_dialog_meta", 
    "typing", 
    "weakref", 
    "wg_async"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_sendBattleQueueRequest", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "executeRestore", 
    "exitFromQueue", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "showGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler._sendBattleQueueRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AutoSearchUnitCtx__action", 
    "_AutoSearchUnitCtx__vehTypes", 
    "getAction", 
    "getActionName", 
    "getRequestType", 
    "getVehTypes", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getVehTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.isRequestToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx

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

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.prb_control.entities.base.unit.actions_handler.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler._canDoAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.prb_control.entities.base.unit.actions_handler.checkVehicleAmmoFull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.unit.actions_handler.g_currentVehicle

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

### gui.prb_control.entities.base.unit.actions_handler.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.unit.actions_handler.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.base.unit.actions_handler - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.actions_handler.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeRestore (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler._sendBattleQueueRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.isRequestToStart (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getActionName (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.AutoSearchUnitCtx.getVehTypes (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler._canDoAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.UnitActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.actions_handler.BattleQueueUnitCtx.getDemoArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.actions_handler - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)