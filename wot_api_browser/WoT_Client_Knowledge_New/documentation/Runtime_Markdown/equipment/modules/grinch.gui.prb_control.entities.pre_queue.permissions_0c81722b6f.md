# grinch.gui.prb_control.entities.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.pre_queue.permissions
- **Objects:** 18
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GrinchPermissions", 
    "IGrinchController", 
    "PreQueuePermissions", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canCreateSquad", 
    "grinchCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

## Relationships

- grinch.gui.prb_control.entities.pre_queue.permissions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.GrinchPermissions.canCreateSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)