# gui.battle_control.requests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.requests
- **Objects:** 6
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.requests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/requests/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AvatarRequestsController", 
    "absolute_import", 
    "context", 
    "controller", 
    "settings"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.AvatarRequestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getHandlerByRequestType", 
    "_getRequestTimeOut", 
    "fini", 
    "sendInvites"
  ], 
  "bases": [
    "gui.shared.utils.requesters.RequestsController.RequestsController"
  ]
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.AvatarRequestsController._getHandlerByRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.requests.AvatarRequestsController._getRequestTimeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.AvatarRequestsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.requests.AvatarRequestsController.sendInvites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.AvatarRequestsController"
}

**Additional Topics:** Entities and Components, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.requests.AvatarRequestsController - **INHERITS** -> gui.shared.utils.requesters.RequestsController.RequestsController (Runtime class __bases__)
- gui.battle_control.requests.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.AvatarRequestsController.fini (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.AvatarRequestsController._getRequestTimeOut (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.AvatarRequestsController.sendInvites (Runtime class dictionary)
- gui.battle_control.requests.AvatarRequestsController - **DECLARES_METHOD** -> gui.battle_control.requests.AvatarRequestsController._getHandlerByRequestType (Runtime class dictionary)
- gui.battle_control.requests - **IMPORTS** -> gui.battle_control.requests.settings (Runtime module namespace reference)
- gui.battle_control.requests - **IMPORTS** -> gui.battle_control.requests.controller (Runtime module namespace reference)
- gui.battle_control.requests - **IMPORTS** -> gui.battle_control.requests.context (Runtime module namespace reference)