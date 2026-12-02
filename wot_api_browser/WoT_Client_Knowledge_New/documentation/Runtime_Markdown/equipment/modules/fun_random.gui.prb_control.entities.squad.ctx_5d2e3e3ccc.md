# fun_random.gui.prb_control.entities.squad.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.squad.ctx
- **Objects:** 20
- **Updated:** 2026-12-02 10:59:51

## Objects

### fun_random.gui.prb_control.entities.squad.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/squad/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "FunSquadChangeSubModeCtx", 
    "FunSquadSettingsCtx", 
    "PREBATTLE_TYPE", 
    "REQUEST_TYPE", 
    "ReprInjector", 
    "SquadSettingsCtx", 
    "UnitRequestCtx", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunSquadChangeSubModeCtx__desiredSubModeID", 
    "getCooldown", 
    "getDesiredSubModeID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Missions and Objectives

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunSquadSettingsCtx__desiredSubModeID", 
    "getDesiredSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.prb_control.entities.squad.ctx.PREBATTLE_TYPE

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

### fun_random.gui.prb_control.entities.squad.ctx.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CHANGE_FUN_SUB_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.REQUEST_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### fun_random.gui.prb_control.entities.squad.ctx.ReprInjector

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

### fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx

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

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx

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

### fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

## Relationships

- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.REQUEST_TYPE - **INHERITS** -> gui.prb_control.settings.REQUEST_TYPE (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.REQUEST_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.squad.ctx.SquadSettingsCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.FunSquadSettingsCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getRequestType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getCooldown (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.FunSquadChangeSubModeCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.squad.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)