# frontline.gui.battle_control.controllers.frontline_respawn_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/frontline.gui.battle_control.controllers.frontline_respawn_ctrl
- **Objects:** 103
- **Updated:** 2026-12-02 10:59:07

## Objects

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/battle_control/controllers/frontline_respawn_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseRespawnsController", 
    "BigWorld", 
    "EB_MAX_RESPAWN_LANE_IDX", 
    "EB_MIN_RESPAWN_LANE_IDX", 
    "FrontlineRespawnsController", 
    "IBattleSessionProvider", 
    "IFrontlineRespawnView", 
    "IRespawnView", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "R", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "_BaseRespawnsController__battleCtx", 
    "_BaseRespawnsController__battleSession", 
    "_BaseRespawnsController__clearRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__cooldowns", 
    "_BaseRespawnsController__cooldownsManager", 
    "_BaseRespawnsController__eManager", 
    "_BaseRespawnsController__hide", 
    "_BaseRespawnsController__isShowUiAllowed", 
    "_BaseRespawnsController__isUIInited", 
    "_BaseRespawnsController__isUiShown", 
    "_BaseRespawnsController__limits", 
    "_BaseRespawnsController__onRoundFinished", 
    "_BaseRespawnsController__playerRespawnLives", 
    "_BaseRespawnsController__postProgressionCtrl", 
    "_BaseRespawnsController__refresh", 
    "_BaseRespawnsController__respawnInfo", 
    "_BaseRespawnsController__respawnSoundNotificationCallbackID", 
    "_BaseRespawnsController__respawnSoundNotificationRequest", 
    "_BaseRespawnsController__setRespawnSoundNotificationCallback", 
    "_BaseRespawnsController__setShowUiAllowed", 
    "_BaseRespawnsController__setupsIndexes", 
    "_BaseRespawnsController__startTimer", 
    "_BaseRespawnsController__stopTimer", 
    "_BaseRespawnsController__timerCallback", 
    "_BaseRespawnsController__triggerRespawnSoundNotification", 
    "_BaseRespawnsController__updateRespawnInfoExt", 
    "_BaseRespawnsController__vehicles", 
    "_show", 
    "chooseVehicleForRespawn", 
    "getControllerID", 
    "getLimits", 
    "isRespawnVisible", 
    "movingToRespawn", 
    "onPlayerRespawnLivesUpdated", 
    "onRespawnInfoUpdated", 
    "onRespawnVehiclesUpdated", 
    "onRespawnVisibilityChanged", 
    "onTeamRespawnLivesRestored", 
    "onVehicleDeployed", 
    "playerLives", 
    "respawnInfo", 
    "respawnPlayer", 
    "restoredTeamRespawnLives", 
    "sendSwitchVehSetupsLayout", 
    "setViewComponents", 
    "showUiAllowed", 
    "spawnVehicle", 
    "startControl", 
    "stopControl", 
    "switchVehSetupsLayout", 
    "updatePlayerRespawnLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits", 
    "vehicles"
  ], 
  "bases": [
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.isRespawnVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.movingToRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.playerLives

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.showUiAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.spawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLives)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldowns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateVehicleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.vehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.EB_MAX_RESPAWN_LANE_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.EB_MIN_RESPAWN_LANE_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_FrontlineRespawnsController__onPlayerGroupsChanged", 
    "_FrontlineRespawnsController__onPlayerPhysicalLaneUpdated", 
    "_FrontlineRespawnsController__onPlayerRespawnLaneUpdated", 
    "_FrontlineRespawnsController__onRespawnInfoUpdated", 
    "_show", 
    "chooseVehicleForRespawn", 
    "requestPointForRespawn", 
    "respawnPlayer", 
    "sendSwitchVehSetupsLayout", 
    "sessionProvider", 
    "startControl", 
    "stopControl", 
    "updateRespawnInfo", 
    "updateVehicleLimits"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerGroupsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerPhysicalLaneUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, laneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerRespawnLaneUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, laneID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onRespawnInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.chooseVehicleForRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.requestPointForRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.respawnPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.sendSwitchVehSetupsLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD, groupID, layoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateRespawnInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateVehicleLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider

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

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setLaneState", 
    "setRespawnInfo", 
    "setSelectedLane", 
    "setSelectedPoint"
  ], 
  "bases": [
    "frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setLaneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, laneID, enabled, blockedText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setRespawnInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, laneId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "hide", 
    "setBattleCtx", 
    "setLimits", 
    "setRespawnInfoExt", 
    "show", 
    "start", 
    "updateTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setBattleCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnLimits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setRespawnInfoExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInfo, setupIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehs, isLimited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.updateTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Timers and Scheduling

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### frontline.gui.battle_control.controllers.frontline_respawn_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView - **INHERITS** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.IRespawnView (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setLaneState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedLane (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IFrontlineRespawnView.setSelectedPoint (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setShowUiAllowed (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnInfo (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.sendSwitchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__refresh (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__clearRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.movingToRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__updateRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnCooldowns (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateVehicleLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__setRespawnSoundNotificationCallback (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.playerLives (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.spawnVehicle (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.restoredTeamRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.showUiAllowed (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.switchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__triggerRespawnSoundNotification (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__onRoundFinished (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.respawnPlayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updateRespawnVehicles (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.getControllerID (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__startTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.updatePlayerRespawnLives (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.isRespawnVisible (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.setViewComponents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.chooseVehicleForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._BaseRespawnsController__stopTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController._show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_PROPERTY** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.vehicles (Runtime property descriptor)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.BaseRespawnsController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **INHERITS** -> frontline.gui.battle_control.controllers.base_respawn_ctrl.BaseRespawnsController (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateRespawnInfo (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.chooseVehicleForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.startControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.requestPointForRespawn (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.respawnPlayer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerRespawnLaneUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.stopControl (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.sendSwitchVehSetupsLayout (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onRespawnInfoUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerGroupsChanged (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController.updateVehicleLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.FrontlineRespawnsController._FrontlineRespawnsController__onPlayerPhysicalLaneUpdated (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.updateTimer (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.hide (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.show (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setBattleCtx (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.start (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setLimits (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView - **DECLARES_METHOD** -> frontline.gui.battle_control.controllers.frontline_respawn_ctrl.IRespawnView.setRespawnInfoExt (Runtime class dictionary)
- frontline.gui.battle_control.controllers.frontline_respawn_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)