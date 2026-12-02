# frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel
- **Objects:** 65
- **Updated:** 2026-12-02 10:59:03

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_missions_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "FrontlineMissionsPanel", 
    "FrontlineMissionsPanelMeta", 
    "IBattleSessionProvider", 
    "PlayerMission", 
    "absolute_import", 
    "dependency", 
    "math", 
    "time_utils"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontlineMissionsPanel__killTimeCallback", 
    "_FrontlineMissionsPanel__onNearestObjectiveChanged", 
    "_FrontlineMissionsPanel__onPlayerMissionReset", 
    "_FrontlineMissionsPanel__onPlayerMissionTimerSet", 
    "_FrontlineMissionsPanel__onPlayerMissionUpdated", 
    "_FrontlineMissionsPanel__startCountdownTimer", 
    "_FrontlineMissionsPanel__tick", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__killTimeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onNearestObjectiveChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objID, objDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionTimerSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeStamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionUpdated

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__startCountdownTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setMissionDescriptionValueS", 
    "as_setNearestHQS", 
    "as_setPrimaryMissionS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setMissionDescriptionValueS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setNearestHQS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setPrimaryMissionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PlayerMissionData", 
    "generateData", 
    "isBaseMission", 
    "isEmptyMission", 
    "isObjectivesMission"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.PlayerMissionData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

PlayerMissionData(objectiveType, objectiveID, missionText, subText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.generateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isBaseMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isEmptyMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isObjectivesMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMissionsPanelMeta.FrontlineMissionsPanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onNearestObjectiveChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__tick (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__killTimeCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__startCountdownTimer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionTimerSet (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanel._FrontlineMissionsPanel__onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.delayCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.destroy (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.CallbackDelayer.stopCallback (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel - **IMPORTS** -> math (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setMissionDescriptionValueS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setPrimaryMissionS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.FrontlineMissionsPanelMeta.as_setNearestHQS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isObjectivesMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.PlayerMissionData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isBaseMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.isEmptyMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_missions_panel.PlayerMission.generateData (Runtime class dictionary)