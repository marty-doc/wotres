# battle_royale.gui.game_control.battle_royale_tournament_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.game_control.battle_royale_tournament_controller
- **Objects:** 112
- **Updated:** 2026-12-02 10:57:37

## Objects

### battle_royale.gui.game_control.battle_royale_tournament_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/game_control/battle_royale_tournament_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountCommands", 
    "BattleRoyaleTourmanentToken", 
    "BattleRoyaleTournamentController", 
    "BigWorld", 
    "Counter", 
    "Event", 
    "IBattleRoyaleTournamentController", 
    "IItemsCache", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "R", 
    "SystemMessages", 
    "_INVITE_START_ID", 
    "_R_BR_TOURNAMENT_TYPE", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "calendar", 
    "dependency", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbLoader", 
    "listitems", 
    "logging", 
    "prb_seqs"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "isCommander", 
    "isObserver", 
    "isSolo", 
    "participantShortDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isCommander

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isSolo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.participantShortDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleRoyaleTournamentController__clear", 
    "_BattleRoyaleTournamentController__clearInternalData", 
    "_BattleRoyaleTournamentController__doSelectRandomPrb", 
    "_BattleRoyaleTournamentController__itemsCache", 
    "_BattleRoyaleTournamentController__joinResult", 
    "_BattleRoyaleTournamentController__leaveResult", 
    "_BattleRoyaleTournamentController__lobbyContext", 
    "_BattleRoyaleTournamentController__notReadyResult", 
    "_BattleRoyaleTournamentController__onClientUpdated", 
    "_BattleRoyaleTournamentController__onCollectPrebattleInvites", 
    "_BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged", 
    "_BattleRoyaleTournamentController__pushErrorSystemMessage", 
    "_BattleRoyaleTournamentController__readyResult", 
    "_BattleRoyaleTournamentController__selectRandom", 
    "_BattleRoyaleTournamentController__tournamentComponent", 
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
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "ready", 
    "resetReady", 
    "selectBattleRoyaleTournament", 
    "updateParticipants"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBattleRoyaleTournamentController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clearInternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__doSelectRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__joinResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__leaveResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__notReadyResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onCollectPrebattleInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, autoInvites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__pushErrorSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stringCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__readyResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, resultID, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__selectRandom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__tournamentComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, User Interface, Clans and Team Play, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Entities and Components, Clans and Team Play, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "copy", 
    "elements", 
    "fromkeys", 
    "most_common", 
    "subtract", 
    "update"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.elements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.most_common

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.subtract

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.Counter"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController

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

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getSelectedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tournamentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.notReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.ready

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.resetReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.updateParticipants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, participants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.PREBATTLE_TYPE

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

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller._INVITE_START_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller._R_BR_TOURNAMENT_TYPE

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Clans and Team Play, Entities and Components, Equipment and Consumables

### battle_royale.gui.game_control.battle_royale_tournament_controller._logger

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

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### battle_royale.gui.game_control.battle_royale_tournament_controller.g_eventDispatcher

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

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_tournament_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Events and Handlers

### battle_royale.gui.game_control.battle_royale_tournament_controller.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.game_control.battle_royale_tournament_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_tournament_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.elements (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.most_common (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.copy (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.subtract (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.Counter - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.Counter.fromkeys (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> calendar (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IBattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **INHERITS** -> skeletons.gui.game_control.IBattleRoyaleTournamentController (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__readyResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__leaveResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__selectRandom (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.notReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onAvatarBecomePlayer (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.ready (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.updateParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__tournamentComponent (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getParticipants (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.selectBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clear (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__notReadyResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isSelected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getSelectedToken (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__clearInternalData (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveCurrentAndJoinToAnotherTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.getTokens (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leaveBattleRoyaleTournament (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__doSelectRandomPrb (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.resetReady (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onPrebattleAutoInvitesChanged (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__pushErrorSystemMessage (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.onLobbyInited (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.join (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.leave (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__joinResult (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onCollectPrebattleInvites (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController._BattleRoyaleTournamentController__onClientUpdated (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTournamentController.isAvailable (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isCommander (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isSolo (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.isObserver (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.BattleRoyaleTourmanentToken.participantShortDescr (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_PROPERTY** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache - **DECLARES_METHOD** -> battle_royale.gui.game_control.battle_royale_tournament_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> gui.prb_control.items.prb_seqs (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battle_royale.gui.game_control.battle_royale_tournament_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)