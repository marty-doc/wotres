# fun_random.gui.prb_control.entities.pre_queue.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.pre_queue.ctx
- **Objects:** 15
- **Updated:** 2026-12-02 10:59:50

## Objects

### fun_random.gui.prb_control.entities.pre_queue.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "FunRandomQueueCtx", 
    "JoinFunPreQueueModeCtx", 
    "JoinPreQueueModeCtx", 
    "QUEUE_TYPE", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.FUNCTIONAL_FLAG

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunRandomQueueCtx__desiredSubModeID", 
    "_FunRandomQueueCtx__vInventoryID", 
    "getDesiredSubModeID", 
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.prb_control.entities.pre_queue.ctx.JoinFunPreQueueModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_JoinFunPreQueueModeCtx__desiredSubModeID", 
    "getDesiredSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.JoinFunPreQueueModeCtx.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.JoinFunPreQueueModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.JoinPreQueueModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.JoinPreQueueModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.JoinPreQueueModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.QueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.QueueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

## Relationships

- fun_random.gui.prb_control.entities.pre_queue.ctx.JoinPreQueueModeCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.ctx.JoinPreQueueModeCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.JoinPreQueueModeCtx.getID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.ctx.JoinFunPreQueueModeCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.ctx.JoinFunPreQueueModeCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.JoinFunPreQueueModeCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.ctx.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.ctx.QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.ctx.QueueCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.ctx.FunRandomQueueCtx.getDesiredSubModeID (Runtime class dictionary)