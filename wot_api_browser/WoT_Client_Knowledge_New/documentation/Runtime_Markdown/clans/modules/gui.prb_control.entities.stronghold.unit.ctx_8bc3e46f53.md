# gui.prb_control.entities.stronghold.unit.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.entities.stronghold.unit.ctx
- **Objects:** 26
- **Updated:** 2026-12-02 11:15:34

## Objects

### gui.prb_control.entities.stronghold.unit.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/stronghold/unit/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CreateUnitCtx", 
    "GiveEquipmentCommanderCtx", 
    "ReprInjector", 
    "SetReserveUnitCtx", 
    "TimeoutCtx", 
    "UnitRequestCtx", 
    "UnsetReserveUnitCtx", 
    "_REQUEST_TYPE", 
    "_UNDEFINED", 
    "settings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CreateUnitCtx__rosterID", 
    "getRequestType", 
    "getRosterID"
  ], 
  "bases": [
    "gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiveEquipmentCommanderCtx__databaseID", 
    "_GiveEquipmentCommanderCtx__role", 
    "getPlayerID", 
    "getRequestType", 
    "getRole"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SetReserveUnitCtx__isRemove", 
    "_SetReserveUnitCtx__reserveID", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getIsRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getReserveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TimeoutCtx__onTimeoutCallback", 
    "callTimeoutCallback"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx.callTimeoutCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getCooldown", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_UnsetReserveUnitCtx__isRemove", 
    "_UnsetReserveUnitCtx__reserveID", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getIsRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getReserveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.ctx._REQUEST_TYPE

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

### gui.prb_control.entities.stronghold.unit.ctx._UNDEFINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.prb_control.entities.stronghold.unit.ctx._REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.SetReserveUnitCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.UnsetReserveUnitCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.GiveEquipmentCommanderCtx.getRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx - **INHERITS** -> gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.CreateUnitCtx.getRosterID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.ctx.TimeoutCtx.callTimeoutCallback (Runtime class dictionary)