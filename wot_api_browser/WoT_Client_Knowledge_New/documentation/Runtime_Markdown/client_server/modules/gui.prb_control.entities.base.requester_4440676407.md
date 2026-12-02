# gui.prb_control.entities.base.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.prb_control.entities.base.requester
- **Objects:** 11
- **Updated:** 2026-12-02 11:15:11

## Objects

### gui.prb_control.entities.base.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "IPrbListRequester", 
    "IUnitRequestProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.requester.IPrbListRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "request", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.requester.IPrbListRequester.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.requester.IPrbListRequester.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.requester.IPrbListRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IPrbListRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.requester.IUnitRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.requester.IUnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.prb_control.entities.base.requester.IUnitRequestProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IPrbListRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.requester.IPrbListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IPrbListRequester.start (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IPrbListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IPrbListRequester.request (Runtime class dictionary)
- gui.prb_control.entities.base.requester.IPrbListRequester - **DECLARES_METHOD** -> gui.prb_control.entities.base.requester.IPrbListRequester.stop (Runtime class dictionary)