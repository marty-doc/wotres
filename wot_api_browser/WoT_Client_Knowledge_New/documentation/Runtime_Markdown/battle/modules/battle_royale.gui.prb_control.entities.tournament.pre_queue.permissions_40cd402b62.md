# battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/permissions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleRoyaleTournamentPermissions", 
    "PreQueuePermissions", 
    "absolute_import"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions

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

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.BattleRoyaleTournamentPermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions - **INHERITS** -> gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canChangeVehicle (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.permissions.PreQueuePermissions.canCreateSquad (Runtime class dictionary)