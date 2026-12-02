# grinch.gui.impl.battle.players_panel_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.players_panel_ctrl
- **Objects:** 76
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.players_panel_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "PlayersPanelCtrl", 
    "TYPE_CHECKING", 
    "VehicleTypeEnum", 
    "_VEH_TYPES_SORT_ORDER", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "buildBadge", 
    "dependency", 
    "getScoreComponent", 
    "getTeamColorModelData", 
    "grModel", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_PlayersPanelCtrl__createPlayerModel", 
    "_PlayersPanelCtrl__getTeamPropName", 
    "_PlayersPanelCtrl__init", 
    "_PlayersPanelCtrl__onVehiclePointsUpdated", 
    "_PlayersPanelCtrl__onVehiclesTotalScoreUpdated", 
    "_PlayersPanelCtrl__updateAllTeams", 
    "_PlayersPanelCtrl__updateByDict", 
    "_PlayersPanelCtrl__updateByVoSet", 
    "_PlayersPanelCtrl__updateModelWithPlayers", 
    "_PlayersPanelCtrl__updateTeam", 
    "_PlayersPanelCtrl__updateTeamInfo", 
    "addVehicleInfo", 
    "dispose", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "sessionProvider", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, playerVehicleID, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propName, playerModels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.players_panel_ctrl._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### grinch.gui.impl.battle.players_panel_ctrl.buildBadge

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.players_panel_ctrl.getScoreComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.impl.battle.players_panel_ctrl.getTeamColorModelData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- grinch.gui.impl.battle.players_panel_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl - **IMPORTS** -> grinch.gui.impl.gen.view_models.views.battle.grinch_player_model (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.addVehicleInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__init (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.VehicleTypeEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.players_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)