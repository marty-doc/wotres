# frontline.gui.prb_control.entities.epic_battle_training.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic_battle_training.permissions
- **Objects:** 37
- **Updated:** 2026-12-02 10:59:18

## Objects

### frontline.gui.prb_control.entities.epic_battle_training.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic_battle_training/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EpicBattleTrainingIntroPermissions", 
    "EpicBattleTrainingPermissions", 
    "ILegacyPermissions", 
    "LegacyPermissions", 
    "PREBATTLE_ROLE", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.isCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, roles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArenaVOIP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canKick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canMakeOpenedClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSetTeamState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic_battle_training.permissions.PREBATTLE_ROLE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.LegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.isCreator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canStartBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingPermissions.canChangeVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.EpicBattleTrainingIntroPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.isCreator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canKick (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.ILegacyPermissions.canStartBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **INHERITS** -> gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeComment (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canKick (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArena (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic_battle_training.permissions.LegacyPermissions.canSendInvite (Runtime class dictionary)