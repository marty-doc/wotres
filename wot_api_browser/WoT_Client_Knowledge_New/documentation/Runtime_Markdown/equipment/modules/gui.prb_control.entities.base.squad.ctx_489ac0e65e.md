# gui.prb_control.entities.base.squad.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.ctx
- **Objects:** 12
- **Updated:** 2026-12-02 11:15:12

## Objects

### gui.prb_control.entities.base.squad.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "SquadSettingsCtx", 
    "UnitRequestCtx", 
    "prb_settings"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.ctx.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.entities.base.squad.ctx.ReprInjector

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.prb_control.entities.base.squad.ctx.UnitRequestCtx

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

## Relationships

- gui.prb_control.entities.base.squad.ctx - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.UnitRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.ctx.UnitRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.squad.ctx.UnitRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)