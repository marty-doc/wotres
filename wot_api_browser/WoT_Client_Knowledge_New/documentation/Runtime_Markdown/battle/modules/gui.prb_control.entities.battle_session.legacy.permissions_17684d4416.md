# gui.prb_control.entities.battle_session.legacy.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.prb_control.entities.battle_session.legacy.permissions
- **Objects:** 25
- **Updated:** 2026-12-02 11:15:19

## Objects

### gui.prb_control.entities.battle_session.legacy.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/battle_session/legacy/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleSessionPermissions", 
    "LegacyPermissions", 
    "MaxCount", 
    "TeamNoPlayersInBattle", 
    "prb_getters"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_canAddPlayers", 
    "canAssignToTeam", 
    "canExitFromQueue", 
    "canSendInvite", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.LegacyPermissions"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions._canAddPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canExitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions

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

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.MaxCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.MaxCount.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.MaxCount"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TeamNoPlayersInBattle__isPlayerInBattle", 
    "check"
  ], 
  "bases": [
    "gui.prb_control.entities.base.limits.ITeamLimit"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters, team, teamLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

## Relationships

- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.battle_session.legacy.permissions.MaxCount - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.MaxCount - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.MaxCount.check (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions._canAddPlayers (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.BattleSessionPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle - **INHERITS** -> gui.prb_control.entities.base.limits.ITeamLimit (Runtime class __bases__)
- gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle._TeamNoPlayersInBattle__isPlayerInBattle (Runtime class dictionary)
- gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle - **DECLARES_METHOD** -> gui.prb_control.entities.battle_session.legacy.permissions.TeamNoPlayersInBattle.check (Runtime class dictionary)