# gui.prb_control.entities.maps_training.pre_queue.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.maps_training.pre_queue.ctx
- **Objects:** 11
- **Updated:** 2026-12-02 11:15:28

## Objects

### gui.prb_control.entities.maps_training.pre_queue.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/maps_training/pre_queue/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "MapsTrainingQueueCtx", 
    "QUEUE_TYPE", 
    "QueueCtx", 
    "ReprInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSelectedMap", 
    "getSelectedTeam", 
    "getSelectedVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Vehicles

### gui.prb_control.entities.maps_training.pre_queue.ctx.QUEUE_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx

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

### gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector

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

### gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedMap (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedVehicle (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.ctx.MapsTrainingQueueCtx.getSelectedTeam (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.maps_training.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)