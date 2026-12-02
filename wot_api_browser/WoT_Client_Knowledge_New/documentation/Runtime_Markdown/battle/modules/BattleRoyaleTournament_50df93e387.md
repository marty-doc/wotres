# BattleRoyaleTournament

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleRoyaleTournament
- **Objects:** 20
- **Updated:** 2026-12-02 10:56:44

## Objects

### BattleRoyaleTournament

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/common/BattleRoyaleTournament.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleRoyaleTourmanentToken", 
    "CMD_BATTLE_ROYALE_TRN_JOIN", 
    "CMD_BATTLE_ROYALE_TRN_LEAVE", 
    "CMD_BATTLE_ROYALE_TRN_NOT_READY", 
    "CMD_BATTLE_ROYALE_TRN_READY", 
    "CMD_BATTLE_ROYALE_TRN_START_BATTLE", 
    "CMD_DEV_BATTLE_ROYALE_TRN_ADD_TOKEN", 
    "CMD_DEV_BATTLE_ROYALE_TRN_REM_TOKEN", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_PLAYERS_IN_SQUAD", 
    "RESULT", 
    "RESULT_NAMES", 
    "ROLE", 
    "TYPE", 
    "absolute_import", 
    "datetime", 
    "participantsHash", 
    "viewitems"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.BattleRoyaleTourmanentToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isCommander", 
    "isObserver", 
    "isSolo", 
    "participantShortDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.isCommander

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Events and Handlers

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.isSolo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.BattleRoyaleTourmanentToken.participantShortDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleRoyaleTournament.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_JOIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_LEAVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_NOT_READY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20003

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_READY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20002

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_BATTLE_ROYALE_TRN_START_BATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20004

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_DEV_BATTLE_ROYALE_TRN_ADD_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20005

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.CMD_DEV_BATTLE_ROYALE_TRN_REM_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20006

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Logging and Diagnostics

### BattleRoyaleTournament.MAX_PLAYERS_IN_SQUAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACCOUNT_LOCKED", 
    "ALWAYS_JOINED", 
    "DIFFERENT_ROSTER", 
    "INVALID_TOKEN", 
    "NEVER_JOINED", 
    "NO_PLACES", 
    "OK", 
    "SOME_ERROR", 
    "WRONG_PERIPHERY", 
    "WRONG_ROLE", 
    "WRONG_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "OBSERVER", 
    "PLAYER", 
    "PLAYER_COMMANDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY", 
    "SOLO", 
    "SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.participantsHash

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dbIds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### BattleRoyaleTournament.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

## Relationships

- BattleRoyaleTournament.BattleRoyaleTourmanentToken - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> BattleRoyaleTournament.BattleRoyaleTourmanentToken.isCommander (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> BattleRoyaleTournament.BattleRoyaleTourmanentToken.isSolo (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> BattleRoyaleTournament.BattleRoyaleTourmanentToken.isObserver (Runtime property descriptor)
- BattleRoyaleTournament.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> BattleRoyaleTournament.BattleRoyaleTourmanentToken.participantShortDescr (Runtime property descriptor)
- BattleRoyaleTournament.TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament.ROLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament.RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleRoyaleTournament - **IMPORTS** -> datetime (Runtime module namespace reference)