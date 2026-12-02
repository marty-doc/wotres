# gui.prb_control.entities.base.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.permissions
- **Objects:** 7
- **Updated:** 2026-12-02 11:15:08

## Objects

### gui.prb_control.entities.base.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IPrbPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.permissions.IPrbPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.permissions.IPrbPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.permissions.IPrbPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.permissions.IPrbPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.permissions.IPrbPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Social Features and Communication

### gui.prb_control.entities.base.permissions.IPrbPermissions.hasSquadArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.base.permissions.IPrbPermissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)