# gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player
- **Objects:** 83
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/kill_cam_sound_player.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CallbackPauseManager", 
    "DeathCamEvent", 
    "DistanceMarkerData", 
    "IBattleSessionProvider", 
    "IViewComponentsCtrlListener", 
    "KillCamInfoMarkerType", 
    "KillCamSoundPlayer", 
    "WWISE", 
    "_DeathCamSound", 
    "_TRAJECTORY_PROGRESS_DELAY", 
    "absolute_import", 
    "avatar_getter", 
    "decimal_round", 
    "dependency", 
    "division"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.pauseCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.resumeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DistanceMarkerData(projectile, phaseDuration, impactPoint, isAttackerSpotted, mechanicsInfo)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactPoint", 
    "isAttackerSpotted", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DistanceMarkerData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DistanceMarkerData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.impactPoint

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.isAttackerSpotted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.mechanicsInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.phaseDuration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.projectile

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DISTANCE", 
    "GUN", 
    "HIDDEN", 
    "IMPACT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_KillCamSoundPlayer__isSimplifiedDC", 
    "_KillCamSoundPlayer__muteGameAudio", 
    "_KillCamSoundPlayer__onCamMovementStart", 
    "_KillCamSoundPlayer__onFollowTrajectoryEnd", 
    "_KillCamSoundPlayer__onKillCamInterrupted", 
    "_KillCamSoundPlayer__onKillCamModeEffectsPlaced", 
    "_KillCamSoundPlayer__onKillCamStateChange", 
    "_KillCamSoundPlayer__onMarkerDisplayChanged", 
    "_KillCamSoundPlayer__playBlackFadeIn", 
    "_KillCamSoundPlayer__playBlackFadeOut", 
    "_KillCamSoundPlayer__playSoundNotification", 
    "_KillCamSoundPlayer__resetRTPCTrajectoryProgress", 
    "_KillCamSoundPlayer__startTrajectoryProgress", 
    "_KillCamSoundPlayer__stopTrajectoryProgress", 
    "_KillCamSoundPlayer__trajectoryProgress", 
    "detachedFromCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackPauseManager", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__isSimplifiedDC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__muteGameAudio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mute)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onCamMovementStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configMovementDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onFollowTrajectoryEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamInterrupted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamModeEffectsPlaced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, killCamState, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onMarkerDisplayChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaveKillCam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leaveKillCam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playSoundNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__resetRTPCTrajectoryProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__startTrajectoryProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configMovementDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__stopTrajectoryProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__trajectoryProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configMovementDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer.detachedFromCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player._DeathCamSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DC_AMBIENT_START", 
    "DC_AMBIENT_STOP", 
    "DC_MUTE_GAME_AUDIO", 
    "DC_SIMULATED_SCENE_ENTER", 
    "DC_SIMULATED_SCENE_EXIT", 
    "DC_TRAJECTORY_RAY", 
    "DC_TRANSITION_END", 
    "DC_TRANSITION_START", 
    "DC_UI_EXIT", 
    "DC_UI_MARKER", 
    "DC_UI_MARKER_SHOW_ADDITIONAL_INFO", 
    "DC_UI_MARKER_STATES", 
    "DC_UI_PAUSE_ENTER", 
    "DC_UI_PAUSE_EXIT", 
    "DC_WW_RTPC_ext_dc_trajectory_progress", 
    "DC_WW_STATE_GROUP", 
    "DC_WW_STATE_OFF", 
    "DC_WW_STATE_ON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player._TRAJECTORY_PROGRESS_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent.EventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DeathCamEvent.State (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player - **IMPORTS** -> WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player._DeathCamSound - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.isAttackerSpotted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.impactPoint (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.phaseDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.DistanceMarkerData.projectile (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.CallbackPauseManager.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamInfoMarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **INHERITS** -> helpers.CallbackDelayer.CallbackPauseManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **INHERITS** -> gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onMarkerDisplayChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onCamMovementStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamInterrupted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__resetRTPCTrajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playBlackFadeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__stopTrajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__trajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamStateChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__playSoundNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__startTrajectoryProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onFollowTrajectoryEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__muteGameAudio (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__onKillCamModeEffectsPlaced (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer._KillCamSoundPlayer__isSimplifiedDC (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.KillCamSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.kill_cam_sound_player - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)