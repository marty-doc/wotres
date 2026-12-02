# gui.battle_control.requests.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.requests.settings
- **Objects:** 10
- **Updated:** 2026-12-02 11:04:20

## Objects

### gui.battle_control.requests.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/requests/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AVATAR_REQUEST_TYPE", 
    "CONST_CONTAINER", 
    "DEFAULT_COOLDOWN", 
    "absolute_import"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.AVATAR_REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SEND_INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.requests.settings.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.requests.settings.CONST_CONTAINER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.requests.settings.DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.battle_control.requests.settings.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.requests.settings.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.requests.settings.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.requests.settings.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.requests.settings.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.requests.settings.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.requests.settings.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.requests.settings.CONST_CONTAINER - **DECLARES_METHOD** -> gui.battle_control.requests.settings.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.requests.settings.AVATAR_REQUEST_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)