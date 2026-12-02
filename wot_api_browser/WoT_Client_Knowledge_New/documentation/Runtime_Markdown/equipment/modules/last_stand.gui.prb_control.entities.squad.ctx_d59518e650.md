# last_stand.gui.prb_control.entities.squad.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.squad.ctx
- **Objects:** 17
- **Updated:** 2026-12-02 11:21:14

## Objects

### last_stand.gui.prb_control.entities.squad.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "LastStandSquadSettingsCtx", 
    "PREBATTLE_TYPE", 
    "ReprInjector", 
    "SetDifficultyLevelUnitCtx", 
    "SquadSettingsCtx", 
    "UnitRequestCtx", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_arenaUniqueID", 
    "getArenaUniqueID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx.getArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### last_stand.gui.prb_control.entities.squad.ctx.ReprInjector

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

### last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_queueType", 
    "getQueueType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx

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

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx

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

### last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

## Relationships

- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.ReprInjector - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.simple (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.ReprInjector - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.ReprInjector.withParent (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.LastStandSquadSettingsCtx.getArenaUniqueID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.ctx.SetDifficultyLevelUnitCtx.getQueueType (Runtime class dictionary)