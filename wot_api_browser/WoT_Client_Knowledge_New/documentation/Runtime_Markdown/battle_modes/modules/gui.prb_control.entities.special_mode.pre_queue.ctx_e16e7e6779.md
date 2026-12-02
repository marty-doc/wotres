# gui.prb_control.entities.special_mode.pre_queue.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.special_mode.pre_queue.ctx
- **Objects:** 8
- **Updated:** 2026-12-02 11:15:33

## Objects

### gui.prb_control.entities.special_mode.pre_queue.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/special_mode/pre_queue/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "QueueCtx", 
    "ReprInjector", 
    "SpecialModeQueueCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.QueueCtx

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.QueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.special_mode.pre_queue.ctx.QueueCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

## Relationships

- gui.prb_control.entities.special_mode.pre_queue.ctx.QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.special_mode.pre_queue.ctx.QueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.special_mode.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.special_mode.pre_queue.ctx.SpecialModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.special_mode.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)