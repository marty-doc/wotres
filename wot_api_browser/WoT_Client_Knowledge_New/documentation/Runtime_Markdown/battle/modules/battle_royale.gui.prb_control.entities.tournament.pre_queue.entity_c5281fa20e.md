# battle_royale.gui.prb_control.entities.tournament.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.prb_control.entities.tournament.pre_queue.entity
- **Objects:** 107
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/prb_control/entities/tournament/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BattleRoyaleTournamentActionsValidator", 
    "BattleRoyaleTournamentEntity", 
    "BattleRoyaleTournamentEntryPoint", 
    "BattleRoyaleTournamentPermissions", 
    "BattleRoyaleTournamentQueueState", 
    "BattleRoyaleVehiclesWatcher", 
    "FUNCTIONAL_FLAG", 
    "IBattleRoyaleTournamentController", 
    "IGuiLoader", 
    "PREBATTLE_TYPE", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SpecialModeQueueCtx", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "logging", 
    "prequeue_storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createStateValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntity__battleRoyaleTournamentController", 
    "_BattleRoyaleTournamentEntity__findSpectatorPreBattleView", 
    "_BattleRoyaleTournamentEntity__gui", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "canInvite", 
    "fini", 
    "getPermissions", 
    "init", 
    "isPlayerJoined", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._BattleRoyaleTournamentEntity__findSpectatorPreBattleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Clans and Team Play, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleRoyaleTournamentEntryPoint__battleRoyaleTournamentController", 
    "_getFilterStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint._getFilterStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions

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

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.FUNCTIONAL_FLAG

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController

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

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Crew and Skills, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** User Interface, BigWorld Engine, Clans and Team Play, Crew and Skills

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Clans and Team Play, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Client-Server Communication, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Clans and Team Play, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Clans and Team Play, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, BigWorld Engine, Clans and Team Play, Entities and Components

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

## Relationships

- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.isPlayerJoined (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.canInvite (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._BattleRoyaleTournamentEntity__findSpectatorPreBattleView (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.resetPlayerState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity.showGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.SpecialModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState._PARENT_CLS (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentQueueState.getNavigationDescription (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentPermissions.canCreateSquad (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint._getFilterStates (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentEntryPoint.select (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.BattleRoyaleTournamentActionsValidator._createStateValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.entitiesFactory (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.scale (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.resourceManager (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.uiLogger (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.formatters (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.layoutManager (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.windowsManager (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.systemLocale (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.IGuiLoader.tutorial (Runtime property descriptor)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> battle_royale.gui.prb_control.entities.tournament.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)