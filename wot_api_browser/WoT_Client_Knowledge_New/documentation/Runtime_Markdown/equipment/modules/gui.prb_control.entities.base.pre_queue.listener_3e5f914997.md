# gui.prb_control.entities.base.pre_queue.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.pre_queue.listener
- **Objects:** 14
- **Updated:** 2026-12-02 11:15:10

## Objects

### gui.prb_control.entities.base.pre_queue.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/pre_queue/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "IPrbListener", 
    "IPreQueueListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "onPreQueueSettingsChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onPreQueueSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Resources and Configuration

## Relationships

- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onPreQueueSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.pre_queue.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.listener.IPrbListener.startPrbListening (Runtime class dictionary)