# gui.prb_control.entities.base.legacy.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.legacy.permissions
- **Objects:** 47
- **Updated:** 2026-12-02 11:15:08

## Objects

### gui.prb_control.entities.base.legacy.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/legacy/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ILegacyPermissions", 
    "IPrbPermissions", 
    "LegacyIntroPermissions", 
    "LegacyPermissions", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_ROLE", 
    "PREBATTLE_TEAM_STATE", 
    "ReprInjector", 
    "TeamStateInfo"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions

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

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions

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

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Social Features and Communication

### gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.hasSquadArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.IPrbPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions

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

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions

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

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Vehicles

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation, Social Features and Communication

### gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.PREBATTLE_ACCOUNT_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.PREBATTLE_ROLE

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

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.PREBATTLE_TEAM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LOCKED", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ReprInjector"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.ReprInjector"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isInQueue", 
    "isLocked", 
    "isNotReady", 
    "isReady", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isNotReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.legacy.permissions.TeamStateInfo"
}

**Additional Topics:** User Interface, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.IPrbPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isLocked (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.TeamStateInfo - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.TeamStateInfo.isNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions.canStartBattle (Runtime class dictionary)