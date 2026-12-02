# web.web_client_api.arenas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/web.web_client_api.arenas
- **Objects:** 19
- **Updated:** 2026-12-02 11:23:40

## Objects

### web.web_client_api.arenas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/arenas/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ArenaType", 
    "ArenasWebApi", 
    "Field", 
    "INVALID_DYN_ATTR", 
    "R", 
    "W2CSchema", 
    "_ArenaInfoSchema", 
    "_ArenasInfoSchema", 
    "absolute_import", 
    "backport", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.ArenasWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ArenasWebApi__collectArenaInfo", 
    "_ArenasWebApi__getImage", 
    "_ArenasWebApi__getText", 
    "arenaInfo", 
    "arenasInfo", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__collectArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.arenas.ArenasWebApi.arenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.ArenasWebApi.arenasInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.ArenasWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.ArenasWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.arenas.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.arenas.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.INVALID_DYN_ATTR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Client-Server Communication, Equipment and Consumables, Resources and Configuration

### web.web_client_api.arenas.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas._ArenaInfoSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "arena_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas._ArenasInfoSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "arena_ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.arenas.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.arenas.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.arenas.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.arenas.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.arenas.Field - **DECLARES_METHOD** -> web.web_client_api.arenas.Field.hasType (Runtime class dictionary)
- web.web_client_api.arenas.Field - **DECLARES_METHOD** -> web.web_client_api.arenas.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.arenas._ArenasInfoSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.arenas._ArenaInfoSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.arenas - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.arenas - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- web.web_client_api.arenas.ArenasWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.arenas.ArenasWebApi - **DECLARES_METHOD** -> web.web_client_api.arenas.ArenasWebApi.arenaInfo (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi - **DECLARES_METHOD** -> web.web_client_api.arenas.ArenasWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi - **DECLARES_METHOD** -> web.web_client_api.arenas.ArenasWebApi.arenasInfo (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi - **DECLARES_METHOD** -> web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__collectArenaInfo (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi - **DECLARES_METHOD** -> web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getImage (Runtime class dictionary)
- web.web_client_api.arenas.ArenasWebApi - **DECLARES_METHOD** -> web.web_client_api.arenas.ArenasWebApi._ArenasWebApi__getText (Runtime class dictionary)