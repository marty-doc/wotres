# gui.clans.users

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.users
- **Objects:** 9
- **Updated:** 2026-12-02 11:04:51

## Objects

### gui.clans.users

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/users.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountClanRatingsCtx", 
    "UserCache", 
    "adisp_async", 
    "adisp_process", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.users.AccountClanRatingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.AccountsInfoBaseCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.users.AccountClanRatingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.users.AccountClanRatingsCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.users.AccountClanRatingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.users.AccountClanRatingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.users.UserCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "requestUsers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.users.UserCache.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.users.UserCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.users.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.users.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.clans.users - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.clans.users.UserCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.users.UserCache - **DECLARES_METHOD** -> gui.clans.users.UserCache.requestUsers (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx - **INHERITS** -> gui.wgcg.base.contexts.AccountsInfoBaseCtx (Runtime class __bases__)
- gui.clans.users.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.users.AccountClanRatingsCtx.getRequestType (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.users.AccountClanRatingsCtx.getDataObj (Runtime class dictionary)
- gui.clans.users.AccountClanRatingsCtx - **DECLARES_METHOD** -> gui.clans.users.AccountClanRatingsCtx.getDefDataObj (Runtime class dictionary)