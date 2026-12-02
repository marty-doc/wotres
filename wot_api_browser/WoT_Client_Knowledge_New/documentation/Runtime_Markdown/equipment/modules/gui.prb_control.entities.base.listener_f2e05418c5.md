# gui.prb_control.entities.base.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.listener
- **Objects:** 8
- **Updated:** 2026-12-02 11:15:08

## Objects

### gui.prb_control.entities.base.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IPrbListener", 
    "prbDispatcherProperty", 
    "prbEntityProperty"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.IPrbListener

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.listener.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.base.listener.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.entities.base.listener.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.entities.base.listener.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.listener.IPrbListener - **DECLARES_PROPERTY** -> gui.prb_control.entities.base.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.listener.IPrbListener - **DECLARES_METHOD** -> gui.prb_control.entities.base.listener.IPrbListener.startPrbListening (Runtime class dictionary)