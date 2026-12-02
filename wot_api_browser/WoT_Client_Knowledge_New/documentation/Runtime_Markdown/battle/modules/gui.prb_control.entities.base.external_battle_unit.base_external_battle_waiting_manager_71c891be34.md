# gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager
- **Objects:** 26
- **Updated:** 2026-12-02 11:15:06

## Objects

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/external_battle_unit/base_external_battle_waiting_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseExternalUnitWaitingManager", 
    "REQUEST_HANDLER", 
    "REQUEST_TYPE", 
    "Waiting", 
    "_logger", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BaseExternalUnitWaitingManager__processResponse", 
    "onResponseError", 
    "onResponseWebReqID", 
    "processRequest", 
    "stopRequest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager._BaseExternalUnitWaitingManager__processResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseWebReqID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webReqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.processRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.stopRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.cancelCallback (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.rollback (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.show (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isResumeLocked (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.snapshort (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.close (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.hide (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.resume (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isSuspended (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.isVisible (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaiting (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting.getWaitingView (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.processRequest (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseError (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.stopRequest (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager.onResponseWebReqID (Runtime class dictionary)
- gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager - **DECLARES_METHOD** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_waiting_manager.BaseExternalUnitWaitingManager._BaseExternalUnitWaitingManager__processResponse (Runtime class dictionary)