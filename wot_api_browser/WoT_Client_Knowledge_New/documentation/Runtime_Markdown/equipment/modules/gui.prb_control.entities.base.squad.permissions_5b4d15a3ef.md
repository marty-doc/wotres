# gui.prb_control.entities.base.squad.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.permissions
- **Objects:** 27
- **Updated:** 2026-12-02 11:15:13

## Objects

### gui.prb_control.entities.base.squad.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "SquadPermissions", 
    "UnitPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.SquadPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeLeadership", 
    "canExitFromQueue", 
    "canStealLeadership"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.SquadPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.SquadPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.SquadPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.SquadPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.SquadPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.SquadPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canAssignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeClosedSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canLead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canReassignToSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Social Features and Communication

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStealLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.squad.permissions.UnitPermissions.isCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.permissions.UnitPermissions"
}

**Additional Topics:** Crew and Skills, User Interface, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.base.squad.permissions.SquadPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.squad.permissions.SquadPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.SquadPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.SquadPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.SquadPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.SquadPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.SquadPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **INHERITS** -> gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.squad.permissions.UnitPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.permissions.UnitPermissions.canChangeUnitState (Runtime class dictionary)