# battle_royale.gui.prb_control.entities.tournament.legacy.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.tournament.legacy.entity
- **Objects:** 23
- **Updated:** 2026-12-02 10:57:47

## Objects

### battle_royale.gui.prb_control.entities.tournament.legacy.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/legacy/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleRoyaleTournamentEntryPoint", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleTournamentController", 
    "LegacyEntryPoint", 
    "absolute_import", 
    "dependency", 
    "prb_getters", 
    "prb_seqs"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntryPoint__battleRoyaleTournamentController", 
    "join"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getParticipants", 
    "getSelectedToken", 
    "getTokens", 
    "isAvailable", 
    "isSelected", 
    "join", 
    "leave", 
    "leaveBattleRoyaleTournament", 
    "leaveCurrentAndJoinToAnotherTournament", 
    "notReady", 
    "onSelectBattleRoyaleTournament", 
    "onUpdatedParticipants", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

## Relationships

- battle_royale.gui.prb_control.entities.tournament.legacy.entity - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity - **IMPORTS** -> gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.legacy.entity.BattleRoyaleTournamentEntryPoint.join (Runtime class dictionary)