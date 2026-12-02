# comp7.gui.prb_control.entities.pre_queue.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.prb_control.entities.pre_queue.ctx
- **Objects:** 8
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.prb_control.entities.pre_queue.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7QueueCtx", 
    "QueueCtx", 
    "ReprInjector", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Vehicles

### comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx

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

### comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector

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

### comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

## Relationships

- comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.ctx.Comp7QueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)