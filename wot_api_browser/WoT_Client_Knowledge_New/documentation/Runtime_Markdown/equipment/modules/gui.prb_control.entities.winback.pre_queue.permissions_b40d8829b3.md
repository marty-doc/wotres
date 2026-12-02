# gui.prb_control.entities.winback.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.winback.pre_queue.permissions
- **Objects:** 7
- **Updated:** 2026-12-02 11:15:39

## Objects

### gui.prb_control.entities.winback.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/winback/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PreQueuePermissions", 
    "WinbackPermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions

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

### gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canCreateSquad", 
    "hasSquadArrow"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions.hasSquadArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.permissions.WinbackPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)