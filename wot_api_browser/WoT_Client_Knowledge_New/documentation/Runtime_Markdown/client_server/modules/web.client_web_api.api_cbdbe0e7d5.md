# web.client_web_api.api

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.client_web_api.api
- **Objects:** 13
- **Updated:** 2026-12-02 11:23:39

## Objects

### web.client_web_api.api

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/client_web_api/api.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "C2WHandler", 
    "_DATA", 
    "_TIME", 
    "_TYPE", 
    "absolute_import", 
    "c2w", 
    "json", 
    "time", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.api.C2WHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.api.C2WHandler._C2WHandler__cachePrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.api.C2WHandler._C2WHandler__hashedEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.api.C2WHandler._C2WHandler__isDuplicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eTime, eType, eData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.api.C2WHandler._sendWebEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, webEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.api.C2WHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.api.C2WHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.client_web_api.api.C2WHandler.preventIdentical

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.api.C2WHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### web.client_web_api.api._DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.api._TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

time

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.api._TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

type

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.client_web_api.api.c2w

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.client_web_api.api - **IMPORTS** -> typing (Runtime module namespace reference)
- web.client_web_api.api - **IMPORTS** -> weakref (Runtime module namespace reference)
- web.client_web_api.api - **IMPORTS** -> json (Runtime module namespace reference)
- web.client_web_api.api.C2WHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.client_web_api.api.C2WHandler - **DECLARES_PROPERTY** -> web.client_web_api.api.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.api.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.api.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.api.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.api.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.api.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.api.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.api.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.api.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.api.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.api.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.api.C2WHandler - **DECLARES_METHOD** -> web.client_web_api.api.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.api - **IMPORTS** -> time (Runtime module namespace reference)