# gui.impl.lobby.user_missions.hangar_widget.providers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.providers
- **Objects:** 9
- **Updated:** 2026-12-02 11:13:47

## Objects

### gui.impl.lobby.user_missions.hangar_widget.providers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/providers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ConfigKeys", 
    "absolute_import", 
    "quest_providers", 
    "user_mission_item"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.providers.ConfigKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "PREMIUM_DAILY", 
    "REGULAR_DAILY", 
    "WEEKLY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Resources and Configuration

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.providers - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers.ConfigKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)