# gui.prb_control.entities.training.legacy.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.prb_control.entities.training.legacy.permissions
- **Objects:** 37
- **Updated:** 2026-12-02 11:15:37

## Objects

### gui.prb_control.entities.training.legacy.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/training/legacy/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ILegacyPermissions", 
    "LegacyPermissions", 
    "PREBATTLE_ROLE", 
    "TrainingIntroPermissions", 
    "TrainingPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeDivision", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSetTeamState", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSendInvite", 
    "canSetTeamState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.PREBATTLE_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ASSIGNMENT_1", 
    "ASSIGNMENT_1_2", 
    "ASSIGNMENT_2", 
    "CHANGE_ARENA", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_GAMEPLAYSMASK", 
    "INVITE", 
    "KICK_1", 
    "KICK_2", 
    "OPEN_CLOSE", 
    "SEE_1", 
    "SEE_2", 
    "SELF_ASSIGNMENT_1", 
    "SELF_ASSIGNMENT_2", 
    "SQUAD_CREATOR", 
    "SQUAD_DEFAULT", 
    "TEAM_READY_1", 
    "TEAM_READY_2", 
    "TRAINING_CREATOR", 
    "TRAINING_DEFAULT"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.TrainingIntroPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.TrainingIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.TrainingIntroPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.TrainingPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeSetting", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.TrainingPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.TrainingPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.TrainingPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.TrainingPermissions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.training.legacy.permissions.TrainingPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.training.legacy.permissions.TrainingPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.permissions.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.TrainingPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.TrainingPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.ILegacyPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.training.legacy.permissions.TrainingIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.training.legacy.permissions.TrainingIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.training.legacy.permissions.TrainingIntroPermissions.canCreateSquad (Runtime class dictionary)