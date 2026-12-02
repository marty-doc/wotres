# gui.battle_control.controllers.epic_team_bases_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.epic_team_bases_ctrl
- **Objects:** 85
- **Updated:** 2026-12-02 11:04:05

## Objects

### gui.battle_control.controllers.epic_team_bases_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/epic_team_bases_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleReplay", 
    "BattleTeamsBasesController", 
    "BigWorld", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicBattleTeamsBasesController", 
    "EpicBattleTeamsBasesPlayer", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "absolute_import", 
    "createEpicTeamsBasesCtrl", 
    "dependency", 
    "makeClientTeamBaseID"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_BattleTeamsBasesController__addUpdateCallback", 
    "_BattleTeamsBasesController__arenaVisitor", 
    "_BattleTeamsBasesController__battleCtx", 
    "_BattleTeamsBasesController__callbackIDs", 
    "_BattleTeamsBasesController__captured", 
    "_BattleTeamsBasesController__clearUpdateCallback", 
    "_BattleTeamsBasesController__clearUpdateCallbacks", 
    "_BattleTeamsBasesController__clientIDs", 
    "_BattleTeamsBasesController__hasBaseID", 
    "_BattleTeamsBasesController__onRoundFinished", 
    "_BattleTeamsBasesController__onTeamChanged", 
    "_BattleTeamsBasesController__playCaptureSound", 
    "_BattleTeamsBasesController__points", 
    "_BattleTeamsBasesController__snap", 
    "_BattleTeamsBasesController__sounds", 
    "_BattleTeamsBasesController__stopCaptureSound", 
    "_BattleTeamsBasesController__stopCaptureSounds", 
    "_BattleTeamsBasesController__tickToUpdatePoints", 
    "_addCapturingTeamBase", 
    "_containsClientID", 
    "_getPoints", 
    "_getProgressRate", 
    "_getSnapDictForClientID", 
    "_removeBarEntry", 
    "_setSnapForClientID", 
    "_teamBaseLeft", 
    "_updatePoints", 
    "clearViewComponents", 
    "getControllerID", 
    "getTeamBasePoints", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "isTeamBaseCaptured", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.ITeamsBasesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerTeam, baseTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._containsClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getProgressRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._removeBarEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, baseTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, points, rate, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._updatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicBattleTeamsBasesController__invalidateTeamBaseCaptured", 
    "_EpicBattleTeamsBasesController__invalidateTeamBasePoints", 
    "_EpicBattleTeamsBasesController__isInMyLane", 
    "_EpicBattleTeamsBasesController__onPlayerPhysicalLaneUpdated", 
    "_EpicBattleTeamsBasesController__onSectorBaseCaptured", 
    "_EpicBattleTeamsBasesController__onSectorBasePointsUpdate", 
    "_addCapturingTeamBase", 
    "_teamBaseLeft", 
    "_updatePoints", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBasePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__isInMyLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onPlayerPhysicalLaneUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, laneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBasePointsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._addCapturingTeamBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID, playerTeam, points, timeLeft, invadersCnt, capturingStopped)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._teamBaseLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, invadersCnt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._updatePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getProgressRate"
  ], 
  "bases": [
    "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer._getProgressRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.createEpicTeamsBasesCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.epic_team_bases_ctrl.makeClientTeamBaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team, baseID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.ITeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._containsClientID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._removeBarEntry (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getPoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._updatePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.epic_team_bases_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.epic_team_bases_ctrl.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer - **INHERITS** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **INHERITS** -> gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBasePointsUpdate (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__isInMyLane (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._updatePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onPlayerPhysicalLaneUpdated (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._teamBaseLeft (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)