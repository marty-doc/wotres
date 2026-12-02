# gui.gift_system.requesters.base_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.gift_system.requesters.base_requester
- **Objects:** 16
- **Updated:** 2026-12-02 11:05:50

## Objects

### gui.gift_system.requesters.base_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/gift_system/requesters/base_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "GiftSystemBaseRequester", 
    "IGiftSystemRequester", 
    "adisp_async", 
    "adisp_process", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GiftSystemBaseRequester__callbackID", 
    "_GiftSystemBaseRequester__invoke", 
    "_GiftSystemBaseRequester__isProcessing", 
    "_GiftSystemBaseRequester__readyCallback", 
    "_GiftSystemBaseRequester__reqEventIds", 
    "_doExternalRequest", 
    "_getInvokeDelay", 
    "destroy", 
    "isProcessing", 
    "request", 
    "stop"
  ], 
  "bases": [
    "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._doExternalRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.GiftSystemBaseRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.IGiftSystemRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "isProcessing", 
    "request", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventIds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.IGiftSystemRequester.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.gift_system.requesters.base_requester.IGiftSystemRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.gift_system.requesters.base_requester.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **INHERITS** -> gui.gift_system.requesters.base_requester.IGiftSystemRequester (Runtime class __bases__)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._GiftSystemBaseRequester__invoke (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.request (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.stop (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.isProcessing (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester.destroy (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._doExternalRequest (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.GiftSystemBaseRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.GiftSystemBaseRequester._getInvokeDelay (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.IGiftSystemRequester.isProcessing (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.IGiftSystemRequester.destroy (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.IGiftSystemRequester.stop (Runtime class dictionary)
- gui.gift_system.requesters.base_requester.IGiftSystemRequester - **DECLARES_METHOD** -> gui.gift_system.requesters.base_requester.IGiftSystemRequester.request (Runtime class dictionary)
- gui.gift_system.requesters.base_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.gift_system.requesters.base_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)